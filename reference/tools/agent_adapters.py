#!/usr/bin/env python3
"""Verifica ou sincroniza adaptadores que encaminham para AGENTS.md."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = "AGENTS.md"
FORWARD = (
    "Leia integralmente o arquivo AGENTS.md na raiz do repositório antes de iniciar qualquer tarefa "
    "e consulte as políticas e os procedimentos nele referenciados. "
    "Se a ferramenta não carregar essas referências automaticamente, abra-as explicitamente. "
    "Este adaptador apenas encaminha para a entrada canônica; não define políticas próprias.\n"
)
HEADERS = {
    "CLAUDE.md": "# Adaptador — Claude Code\n\n",
    "GEMINI.md": "# Adaptador — Gemini CLI\n\n",
    ".github/copilot-instructions.md": "# Adaptador — GitHub Copilot\n\n",
    ".cursor/rules/course-governance.mdc": (
        "---\ndescription: Orientação canônica da disciplina\nalwaysApply: true\n---\n"
    ),
}


def expected_adapters() -> dict[str, bytes]:
    return {path: (header + FORWARD).encode("utf-8") for path, header in HEADERS.items()}


def path_within(root: Path, name: str) -> Path:
    path = root / name
    # Never read/write through symlinks or outside the repository.
    for part in (path, *path.parents):
        if part == root:
            break
        if part.is_symlink():
            raise ValueError(f"{name}: link simbólico não permitido")
    if not path.resolve().is_relative_to(root):
        raise ValueError(f"{name}: destino fora do repositório")
    return path


def run(root: Path, *, write: bool) -> int:
    root = root.resolve()
    try:
        canonical = path_within(root, CANONICAL)
        if not canonical.read_text(encoding="utf-8").strip():
            raise ValueError("AGENTS.md vazio")
        targets = {name: path_within(root, name) for name in HEADERS}
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FALHA: {exc}", file=sys.stderr)
        return 1

    failures = 0
    for name, expected in expected_adapters().items():
        path = targets[name]
        try:
            if write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(expected)
            if path.read_bytes() != expected:
                raise ValueError("conteúdo divergente")
            print(f"OK: {name}")
        except (OSError, ValueError) as exc:
            failures += 1
            print(f"FALHA: {name}: {exc}", file=sys.stderr)
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="somente leitura")
    mode.add_argument("--write", action="store_true", help="regrava apenas os adaptadores cadastrados")
    args = parser.parse_args()
    return run(ROOT, write=args.write)


if __name__ == "__main__":
    raise SystemExit(main())
