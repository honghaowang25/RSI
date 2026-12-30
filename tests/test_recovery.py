"""Failure boundaries for Codex calls and offline controller recovery."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import agents
import flow
import recovery


class Transport(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.run = Path(tmp.name)
        self.root = self.run / "agents/intake"
        (self.root / "outbox").mkdir(parents=True)
        self.session = str(uuid4())
        self.attempts = []
        self.logs = []

    def simulate(self, *steps):
        def mount(root, call, *_):
            self.logs.append(call)
            return ["codex"]

        with patch("agents._mounts", side_effect=mount), patch("agents.subprocess.Popen") as popen, \
                patch("recovery.time.sleep") as sleep:
            def respond(*args, **kwargs):
                self.attempts.append(popen.call_args.args[0])
                failure = steps[len(self.attempts) - 1]
                call = self.logs[-1]
                events = [dict(type="thread.started", thread_id=self.session)]
                if failure:
                    if failure == "duplicate":
                        events *= 2
                    if failure == "tool":
                        events.append(dict(type="item.started"))
                    if failure == "job":
                        (call / "channel/submitted.json").write_text("{}")
                    if failure == "answer":
                        (call / "answer.json").write_text("{}")
                    message = "HTTP 403 unauthorized" if failure == "auth" else "HTTP 503"
                    events.append(dict(type="turn.failed", error=dict(message=message)))
                else:
                    (call / "answer.json").write_text('{"report":"ok"}')
                popen.return_value.returncode = int(bool(failure))
                stream = popen.call_args.kwargs["stdout"]
                for row in events:
                    stream.write((json.dumps(row) + "\n").encode())

            popen.return_value.communicate.side_effect = respond
            result = agents.Codex(30, retries=2)("analyze", self.root, {}, {})
            self.assertEqual(result, {"report": "ok"})
            return [c.args[0] for c in sleep.call_args_list]

    def test_two_retries_keep_session_and_distinct_logs(self):
        self.assertEqual(self.simulate("network", "network", None), [5, 10])
        self.assertEqual(len(set(self.logs)), 3)
        for cmd in self.attempts[1:]:
            self.assertEqual(cmd[-3:], ["resume", self.session, "-"])
        self.assertEqual(flow.load(self.run / "controller/sessions.json"), {"intake": self.session})
        self.assertEqual(len((self.run / "controller/retries.jsonl").read_text().splitlines()), 2)

    def test_budget_is_finite(self):
        with self.assertRaises(recovery.TransportError):
            self.simulate(*(["network"] * 3))
        self.assertEqual(len(self.attempts), 3)

    def test_ambiguous_session_stops(self):
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.simulate("duplicate")
        self.assertEqual(len(self.attempts), 1)

    def test_no_automatic_retry_of_auth_side_effects_or_stale_answer(self):
        for event in ("job", "tool", "answer", "auth"):
            with self.subTest(event=event):
                self.attempts.clear()
                with self.assertRaises(RuntimeError):
                    self.simulate(event)
                self.assertEqual(len(self.attempts), 1)

    def test_stderr_fallback_checks_the_last_error_only(self):
        log = self.run
        (log / "call/channel").mkdir(parents=True)
        (log / "events.jsonl").touch()
        for message, retry in [("HTTP 429", True), ("HTTP 429 quota exceeded", False),
                               ("HTTP 502\ninvalid model", False), ("connection reset by peer", True),
                               ("Out of memory", False), ("unrecognized failure", False)]:
            (log / "stderr.log").write_text(message)
            self.assertEqual(recovery.transient(log), retry)
