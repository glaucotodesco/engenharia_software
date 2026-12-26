"""Gera repositório-base de equipe a partir da revisão Git exata aprovada."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = ("assessment/", "course/", "examples/", "governance/", "lessons/",
           "methodology/", "project/", "references/", "skills/", "templates/", "theory/",
           "tools/", "tests/", "team-starter/", ".github/", ".cursor/")
ROOT_DOCS = ("README.md", "AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md",
             "CLAUDE.md", "GEMINI.md", ".gitattributes")


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def materialize(root, revision, dest):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("informe SHA completo de commit aprovado")
    if git(root, "rev-parse", revision + "^{commit}").decode().strip() != revision:
        raise ValueError("revisão não é commit exato")
    if dest.exists() or dest.is_symlink() or not dest.parent.is_dir():
        raise ValueError("destino novo com pai existente obrigatório")
    if any(p.is_symlink() for p in (dest, *dest.parents)):
        raise ValueError("destino simbólico")
    paths = git(root, "ls-tree", "-r", "-z", revision).decode().split("\0")
    files, refs = {}, {}
    for row in paths:
        if not row:
            continue
        meta, path = row.split("\t", 1)
        mode, typ, oid = meta.split()
        if not (path in ROOT_DOCS or path.startswith(FOLDERS)):
            continue
        target = "reference/" + path
        if mode not in ("100644", "100755") or typ != "blob":
            raise ValueError("apenas arquivos regulares permitidos")
        parts = PurePosixPath(target).parts
        if not parts or parts[0] == "/" or ".." in parts or ".git" in parts:
            raise ValueError("caminho inválido")
        data = git(root, "cat-file", "blob", oid)
        if not data.strip() or target in files:
            raise ValueError("arquivo vazio ou duplicado")
        files[target] = data
        refs[target] = hashlib.sha256(data).hexdigest()
        if path.startswith("team-starter/"):
            files[path.removeprefix("team-starter/")] = data
    for vital in ("AGENTS.md", "README.md", "tools/check_team.py", "reference/AGENTS.md",
                  "reference/skills/specify/SKILL.md"):
        if vital not in files:
            raise ValueError(f"revisão não contém template inicial: {vital}")
    files["SOURCE.json"] = (json.dumps({"source": "glaucotodesco/engenharia_software",
        "revision": revision, "format": 1, "files": refs}, indent=2, sort_keys=True) + "\n").encode()
    dest.mkdir()
    for target, content in sorted(files.items()):
        path = dest / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--dest", required=True, type=Path)
    args = parser.parse_args()
    try:
        count = materialize(ROOT, args.revision, args.dest)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"FALHA: {exc}", file=sys.stderr)
        return 1
    print(f"OK: {count} arquivos, revisão {args.revision}. Nenhum repo remoto criado, nenhuma política alterada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
