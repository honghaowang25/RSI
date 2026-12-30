"""Bounded retries for Codex transport failures, never for role decisions or tests."""
import json
from pathlib import Path
import re
import sys
import time


class TransportError(RuntimeError):
    """The remote service was temporarily unreachable. No answer or job was accepted."""


def _tail(path):
    with path.open("rb") as f:
        f.seek(max(0, f.seek(0, 2) - 16384))
        return f.read().decode(errors="replace").strip()


def transient(log: Path):
    """Look only at the final error, never at commands, model prose or earlier reconnects."""
    call = log / "call"
    answer = call / "answer.json"
    if answer.is_symlink() or answer.exists() or any((call / "channel").iterdir()):
        return False
    # Repeating a turn after it used tools might launch work twice.
    with (log / "events.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            if json.loads(line).get("type") not in {"thread.started", "turn.started", "error", "turn.failed"}:
                return False
    events = _tail(log / "events.jsonl").splitlines()
    if events:
        try:
            last = json.loads(events[-1])
        except ValueError:
            return False
        if not isinstance(last, dict) or last.get("type") not in {"error", "turn.failed"}:
            return False
        error = last.get("error", last)
        message = error.get("message", "") if isinstance(error, dict) else error
    else:
        lines = _tail(log / "stderr.log").splitlines()
        message = lines[-1] if lines else ""
    if not isinstance(message, str) or re.search(
            r"auth|unauthorized|quota|billing|permission|unsupported|invalid|not supported|"
            r"not found|access denied|context length|usage limit|\b(400|401|403|404)\b", message, re.I):
        return False
    return bool(re.search(
        r"(?:status(?: code)?|http(?:/\d(?:\.\d)?)?)[: =]+(?:429|500|502|503|504)\b|"
        r"connection (?:reset|refused|timed out)|temporary failure in name resolution|"
        r"stream disconnected before completion|service temporarily unavailable", message, re.I))


def invoke(run, *, stage, private, retries, delay):
    for attempt in range(retries + 1):
        try:
            return run()
        except TransportError:
            if attempt == retries:
                raise
            seconds = min(300, delay * 2 ** attempt)
            entry = dict(time=int(time.time()), stage=stage, retry=attempt + 1,
                         limit=retries, wait_seconds=seconds, reason="transport")
            with (private / "retries.jsonl").open("a", encoding="utf-8") as f:
                print(json.dumps(entry), file=f)
            print(f"RSI: transient Codex failure in {stage}, retry {attempt + 1}/{retries}"
                  f" in {seconds}s", file=sys.stderr, flush=True)
            time.sleep(seconds)
