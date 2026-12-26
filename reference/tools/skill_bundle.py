#!/usr/bin/env python3
"""Valida e copia Skills canônicas, sem instalar conectores nem configurar agentes."""
import argparse
from pathlib import Path
import re
import sys
from agent_adapters import path_within

ROOT = Path(__file__).resolve().parents[1]
TEAM = ("specify", "plan", "implement", "test", "review", "audit")
SECTIONS = ("Entrada", "Procedimento", "Saída", "Verificação", "Limites")


def bundle(root):
    result = {}
    for name in TEAM:
        relative = f"{name}/SKILL.md"
        path = path_within(root.resolve(), "skills/" + relative)
        data = path.read_bytes()
        text = data.decode("utf-8")
        if not re.match(r"\A---\nname: " + name + r"\ndescription: [^\n]+\n---\n", text):
            raise ValueError(f"{name}: metadados inválidos")
        if any(not re.search(r"^## " + section + r"$", text, re.M) for section in SECTIONS):
            raise ValueError(f"{name}: seção ausente")
        result[relative] = data
    return result


def verify(root, dest):
    for relative, data in bundle(root).items():
        if path_within(dest.resolve(), relative).read_bytes() != data:
            raise ValueError(f"{relative}: cópia divergente")


def install(root, dest):
    files = bundle(root)
    if dest.exists() or dest.is_symlink() or not dest.parent.is_dir():
        raise ValueError("destino deve ser novo, com pai existente")
    if any(p.is_symlink() for p in (dest, *dest.parents)):
        raise ValueError("destino simbólico não permitido")
    dest.mkdir(exist_ok=False)
    for relative, data in files.items():
        out = dest / relative
        out.parent.mkdir()
        out.write_bytes(data)
    verify(root, dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--install", type=Path)
    modes.add_argument("--verify", type=Path)
    args = parser.parse_args()
    try:
        if args.install:
            install(ROOT, args.install)
        elif args.verify:
            if args.verify.is_symlink():
                raise ValueError("destino simbólico não permitido")
            verify(ROOT, args.verify)
        else:
            bundle(ROOT)
    except (OSError, ValueError) as exc:
        print(f"FALHA: {exc}", file=sys.stderr)
        return 1
    print("OK: seis Skills canônicas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
