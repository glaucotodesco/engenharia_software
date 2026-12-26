"""Testes do gerador com snapshot Git sintético independente da rede."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from init_team import materialize


class InitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "source"
        self.root.mkdir()
        self.files = ("README.md", "AGENTS.md", "skills/specify/SKILL.md",
                      "team-starter/README.md", "team-starter/AGENTS.md",
                      "team-starter/tools/check_team.py")
        for f in self.files:
            p = self.root / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f + "\n")
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("add", ".")
        self.git("commit", "-qm", "test snapshot")
        self.sha = self.git("rev-parse", "HEAD").strip()

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True)

    def test_exact_and_no_overwrite(self):
        dest = self.root.parent / "out"
        (self.root / "README.md").write_text("uncommitted")
        materialize(self.root, self.sha, dest)
        self.assertEqual((dest / "reference/README.md").read_text(), "README.md\n")
        self.assertEqual((dest / "README.md").read_text(), "team-starter/README.md\n")
        with self.assertRaises(ValueError):
            materialize(self.root, self.sha, dest)

    def test_disallow_short_revision(self):
        with self.assertRaises(ValueError):
            materialize(self.root, self.sha[:7], self.root.parent / "out")
