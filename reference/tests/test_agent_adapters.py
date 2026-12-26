"""Testes locais do contrato textual dos adaptadores (sem dependências externas)."""
import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "agent_adapters.py"
SPEC = importlib.util.spec_from_file_location("agent_adapters", MODULE_PATH)
adapters = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(adapters)


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.canonical = self.root / "AGENTS.md"
        self.canonical.write_text("# Política canônica de teste\n", encoding="utf-8")
        self.other = self.root / "unrelated.md"
        self.other.write_bytes(b"preserve")
        self.assertEqual(self.run_mode(write=True), 0)

    def run_mode(self, *, write=False):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return adapters.run(self.root, write=write)

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def test_valid_and_check_is_read_only(self):
        before = self.snapshot()
        self.assertEqual(self.run_mode(), 0)
        self.assertEqual(self.snapshot(), before)

    def test_detects_drift_and_check_does_not_repair(self):
        path = self.root / "CLAUDE.md"
        path.write_bytes(b"unexpected rule")
        self.assertEqual(self.run_mode(), 1)
        self.assertEqual(path.read_bytes(), b"unexpected rule")

    def test_missing_adapter_fails_and_write_restores(self):
        path = self.root / "GEMINI.md"
        path.unlink()
        self.assertEqual(self.run_mode(), 1)
        self.assertEqual(self.run_mode(write=True), 0)
        self.assertEqual(self.run_mode(), 0)

    def test_write_only_changes_inventory(self):
        before = self.snapshot()
        (self.root / "CLAUDE.md").write_bytes(b"drift")
        self.assertEqual(self.run_mode(write=True), 0)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.other.read_bytes(), b"preserve")

    def test_missing_canonical_blocks_write(self):
        self.canonical.unlink()
        before = self.snapshot()
        self.assertEqual(self.run_mode(), 1)
        self.assertEqual(self.run_mode(write=True), 1)
        self.assertEqual(self.snapshot(), before)

    def test_empty_canonical_blocks_validation(self):
        self.canonical.write_bytes(b" \n")
        self.assertEqual(self.run_mode(), 1)
        self.assertEqual(self.run_mode(write=True), 1)

    def test_symlink_blocks_write(self):
        path = self.root / "CLAUDE.md"
        path.unlink()
        path.symlink_to(self.other)
        self.assertEqual(self.run_mode(), 1)
        self.assertEqual(self.run_mode(write=True), 1)
        self.assertEqual(self.other.read_bytes(), b"preserve")

    def test_inventory_matches_course_conventions(self):
        self.assertEqual(
            set(adapters.expected_adapters()),
            {"CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
             ".cursor/rules/course-governance.mdc"},
        )
        for content in adapters.expected_adapters().values():
            self.assertIn(b"AGENTS.md", content)


if __name__ == "__main__":
    unittest.main()
