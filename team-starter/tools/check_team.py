"""Check estrutural somente leitura, não aprova tarefa, produto ou PR."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("README.md", "AGENTS.md", "docs/README.md", "src/README.md",
            "tests/README.md", ".github/PULL_REQUEST_TEMPLATE.md", "SOURCE.json")


def verify(root):
    for name in REQUIRED:
        path = root / name
        if path.is_symlink() or not path.is_file() or not path.read_bytes().strip():
            raise ValueError(f"arquivo ausente, vazio ou simbólico: {name}")
    source = json.loads((root / "SOURCE.json").read_text(encoding="utf-8"))
    if not source["files"] or not source["revision"]:
        raise ValueError("manifesto inválido")
    ref = root / "reference"
    if ref.is_symlink() or not ref.is_dir():
        raise ValueError("referência inexistente ou simbólica")
    actual = set()
    for p in ref.rglob("*"):
        if p.is_symlink():
            raise ValueError("referência simbólica")
        if p.is_file():
            actual.add(p.relative_to(root).as_posix())
    if actual != set(source["files"]):
        raise ValueError("inventário de referência divergente")
    for name, expected in source["files"].items():
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"referência alterada: {name}")
    return len(actual)


if __name__ == "__main__":
    try:
        count = verify(ROOT)
        print(f"OK: {count} arquivos de referência; estrutura inicial. NÃO valida produto, revisão ou segurança.")
    except (ValueError, KeyError, OSError) as exc:
        print(f"FALHA: {exc}", file=sys.stderr)
        sys.exit(1)
