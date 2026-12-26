"""Regressão estrutural da baseline acadêmica EDU-015 (não prova aprendizagem)."""
from pathlib import Path
import re
import subprocess
import unittest

from tools.check_portal import assert_neutral

ROOT = Path(__file__).resolve().parents[1]
MEETINGS = [f"{i:02}" for i in range(1, 16)]
MILESTONES = {"03": "M1", "06": "M2", "10": "M3", "13": "M4", "15": "M5"}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class CurriculumTest(unittest.TestCase):
    def test_schedule_and_materials(self):
        rows = re.findall(r"^\| (\d{2}) \| \[.+?\]\(\.\./(lessons/[^)]+)\) \|.*?\| (\d+) \| (\d+) \| (\d+) \|$", read("course/schedule.md"), re.M)
        self.assertEqual([r[0] for r in rows], MEETINGS)
        self.assertEqual([sum(int(r[i]) for r in rows) for i in (2, 3, 4)], [40, 40, 80])
        folders = sorted(p for p in (ROOT / "lessons").iterdir() if p.is_dir())
        self.assertEqual([p.name[:2] for p in folders], MEETINGS)
        for number, path, room, lab, total in rows:
            self.assertEqual(int(room) + int(lab), int(total))
            lesson = read(path)
            material = read(Path(path).with_name("material.md"))
            self.assertTrue(lesson.startswith(f"# Encontro {number}"))
            self.assertTrue(material.startswith(f"# Encontro {number}"))
            self.assertIn(f"{room} aulas de sala + {lab} de laboratório = {total} aulas", lesson)
            for phrase in ("Demonstração", "Laboratório do mesmo projeto", "Atividade de aprendizagem", "Entrega e critérios observáveis"):
                self.assertIn(phrase, material)

    def test_curricular_coverage(self):
        rows = re.findall(r"^\| (\d{2}) \|.*?\| ([^|]+) \| ([^|]+) \|", read("course/curriculum-mapping.md"), re.M)
        self.assertEqual([r[0] for r in rows], MEETINGS)
        self.assertEqual(set(re.findall(r"B-\d{2}", " ".join(r[1] for r in rows))), {f"B-{i:02}" for i in range(1, 10)})
        self.assertEqual(set(re.findall(r"OA-\d{2}", " ".join(r[2] for r in rows))), {f"OA-{i:02}" for i in range(1, 8)})
        for number, content, objectives in rows:
            lesson = next((ROOT / "lessons").glob(f"{number}-*/README.md")).read_text(encoding="utf-8")
            link_line = next(line for line in lesson.splitlines() if line.startswith("**Vínculo curricular:**"))
            for pattern, expected in ((r"B-\d{2}", content), (r"OA-\d{2}", objectives)):
                self.assertEqual(set(re.findall(pattern, link_line)), set(re.findall(pattern, expected)), number)

    def test_milestones_and_rubrics(self):
        project = read("project/milestones.md")
        rubric = read("assessment/milestone-rubric.md")
        criteria = re.findall(r"^\| (M[1-5]-\d{2}) —", project, re.M)
        self.assertEqual(len(criteria), len(set(criteria)))
        self.assertEqual(len(criteria), 24)
        self.assertEqual(criteria, re.findall(r"^\| (M[1-5]-\d{2}) \|", rubric, re.M))
        self.assertEqual(re.findall(r"^\| (M[1-5]) — .*? \| (\d+) \|", project, re.M),
                         [(m, str(int(n))) for n, m in MILESTONES.items()])
        individual = read("assessment/individual-rubric.md")
        self.assertEqual(re.findall(r"^\| (M[1-5]) \|", individual, re.M), list(MILESTONES.values()))
        rows = re.findall(r"^\| (M[1-5]) \| (\d{2}) \| (\d+)% \| (\d+)% \| (\d+)% \|", read("assessment/README.md"), re.M)
        self.assertEqual([(n, m) for m, n, *_ in rows], list(MILESTONES.items()))
        self.assertEqual([sum(int(x[i]) for x in rows) for i in (2, 3, 4)], [100, 60, 40])
        self.assertEqual(re.findall(r"^\| (CAP-\d{2}) \|", read("project/brief.md"), re.M), [f"CAP-{i:02}" for i in range(1, 5)])

    def test_common_material_has_neutral_identity(self):
        paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
        for path in filter(None, paths):
            with self.subTest(path=path):
                assert_neutral(path, path)
                assert_neutral(read(path), path)
        for marker in ("FA" + "TEC", "SE" + "NAI", "CEE" + "TEPS"):
            with self.assertRaises(AssertionError):
                assert_neutral(marker.lower(), "exemplo")
        self.assertEqual(read("README.md").splitlines()[0], "# Engenharia de Software II")

    def test_catalogs(self):
        self.assertEqual(len(list((ROOT / "templates").glob("*.md"))) - 1, 21)
        self.assertEqual(len(list((ROOT / "skills").glob("*/SKILL.md"))), 7)
        self.assertEqual(len(list((ROOT / "theory").glob("[0-9]*.md"))), 10)
