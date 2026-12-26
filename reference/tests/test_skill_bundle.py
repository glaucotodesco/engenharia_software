"""Testes de contrato de distribuição das Skills."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from skill_bundle import ROOT, TEAM, bundle, install, verify


class SkillsTest(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(len(bundle(ROOT)), len(TEAM))

    def test_copy_and_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            install(ROOT, dest)
            verify(ROOT, dest)
            with self.assertRaises(ValueError):
                install(ROOT, dest)
            (dest / "specify/SKILL.md").write_text("divergente")
            with self.assertRaises(ValueError):
                verify(ROOT, dest)

    def test_invalid_metadata_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp)
            shutil.copytree(ROOT / "skills", copy / "skills")
            skill = copy / "skills/plan/SKILL.md"
            skill.write_text(skill.read_text().replace("name: plan", "name: wrong"))
            with self.assertRaises(ValueError):
                bundle(copy)
            skill.unlink()
            with self.assertRaises(OSError):
                bundle(copy)

    def test_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            dest.symlink_to(ROOT / "skills", target_is_directory=True)
            with self.assertRaises(ValueError):
                install(ROOT, dest)
