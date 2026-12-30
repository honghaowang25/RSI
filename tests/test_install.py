"""Install into a temporary home. Never call a real Codex or training job."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1]
FAKE_CLI = """\
import json, os, sys
if sys.argv[1:] == ["--doctor"]:
    print("Checked dependencies")
    sys.exit(int(os.environ.get("CHECK_EXIT", "0")))
print(json.dumps([sys.executable, os.getcwd(), sys.argv[1:]]))
"""


@unittest.skipUnless(sys.platform == "linux", "Installer targets Linux")
class Install(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.source = self.home / "source checkout"
        self.target = self.home / "user's install"
        self.command = self.target / "bin/rsi"
        self.env = dict(os.environ, HOME=str(self.home), PYTHON=sys.executable, CHECK_EXIT="0")
        self.source.mkdir()
        for pattern in ("*.py", "*.example.json", "install.sh"):
            for src in SOURCE.glob(pattern):
                shutil.copyfile(src, self.source / src.name)
        shutil.copytree(SOURCE / ".agents", self.source / ".agents")
        (self.source / "rsi.py").write_text(FAKE_CLI)

    def install(self, *, default=False, check=True):
        args = [] if default else ["--prefix", self.target]
        return subprocess.run(["bash", self.source / "install.sh", *args], cwd=self.home,
                              env=self.env, text=True, capture_output=True, timeout=20, check=check)

    def test_standalone_install_preserves_skills_cwd_and_arguments(self):
        for name in (".git/config", ".codex/auth.json", "runs/secret", "examples/task.json",
                     "config.json", "task.json", "misc.py"):
            path = self.source / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("private")
        self.assertIn("Checked dependencies", self.install().stdout)
        tree = self.command.resolve().parent
        for src in (self.source / ".agents/skills").rglob("*"):
            if src.is_file() and "__pycache__" not in src.parts:
                self.assertEqual((tree / src.relative_to(self.source)).read_bytes(), src.read_bytes())
        for name in (".git", ".codex", "runs", "examples", "config.json", "task.json", "misc.py"):
            self.assertFalse((tree / name).exists())
        self.source.rename(self.home / "moved")
        args = ["task name.json", "--repo", "$PWD", "--runs", "runs; false"]
        data = subprocess.check_output([self.command, *args], cwd=self.home, env=self.env, text=True)
        self.assertEqual(json.loads(data), [sys.executable, str(self.home), args])

    def test_default_prefix_and_failed_doctor_are_explicit(self):
        self.env["CHECK_EXIT"] = "2"
        result = self.install(default=True)
        cmd = self.home / ".local/bin/rsi"
        self.assertIn("environment check failed (exit 2)", result.stderr)
        self.assertIn("--doctor", result.stderr)
        self.assertEqual(subprocess.run([cmd, "--doctor"], env=self.env, capture_output=True).returncode, 2)

    def test_reinstall_switches_only_on_complete_update(self):
        self.install()
        current = self.command.resolve()
        config = self.target / "config.json"
        config.write_text("mine")
        self.install()
        self.assertEqual(self.command.resolve(), current)
        entry = self.source / "rsi.py"
        entry.write_text("broken (")
        self.assertNotEqual(self.install(check=False).returncode, 0)
        self.assertEqual(self.command.resolve(), current)
        entry.write_text(FAKE_CLI + "# updated\n")
        self.install()
        self.assertNotEqual(self.command.resolve(), current)
        self.assertTrue(current.is_file())
        self.assertEqual(config.read_text(), "mine")

    def test_unmanaged_executable_and_link_are_preserved(self):
        self.command.parent.mkdir(parents=True)
        self.command.write_text("unrelated")
        self.assertNotEqual(self.install(check=False).returncode, 0)
        self.assertEqual(self.command.read_text(), "unrelated")
        other = self.command.with_name("other")
        self.command.rename(other)
        self.command.symlink_to(other)
        self.assertNotEqual(self.install(check=False).returncode, 0)
        self.assertEqual(self.command.resolve(), other)

    def test_skill_symlink_is_rejected(self):
        path = self.source / ".agents/skills/rsi-developer/unexpected.md"
        path.symlink_to(self.source / "rsi.py")
        self.assertNotEqual(self.install(check=False).returncode, 0)
        self.assertFalse(self.command.exists())

    def test_partial_reviewer_bundle_does_not_replace_a_good_install(self):
        self.install()
        current = self.command.resolve()
        entry = self.source / ".agents/skills/rsi-reviewer/independent-code-review/references/domains/compiler.md"
        entry.rename(entry.with_name("missing"))
        result = self.install(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing skill", result.stderr)
        self.assertEqual(self.command.resolve(), current)
