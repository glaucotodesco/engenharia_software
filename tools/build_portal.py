"""Gerador estático acadêmico: Pandoc GFM, lista explícita, sem JS externo."""
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, unquote, quote
import argparse
import html
import json
import os
import posixpath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/glaucotodesco/engenharia_software"
SECTIONS = ("assessment", "course", "examples", "governance", "lessons", "methodology",
            "project", "references", "skills", "templates", "theory")
ROOTS = ("README.md", "AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md", "portal/README.md")
NAV = (("Início", "README.md"), ("Encontros", "lessons/README.md"), ("Teoria", "theory/README.md"),
       ("Projeto", "project/README.md"), ("Metodologia", "methodology/README.md"),
       ("Avaliação", "assessment/README.md"), ("Templates", "templates/README.md"),
       ("Skills", "skills/README.md"), ("Referências", "references/README.md"))
ESC = html.escape


def pandoc(*args, content):
    return subprocess.run(["pandoc", *args], input=content, text=True,
                          encoding="utf-8", check=True, capture_output=True).stdout


def page_path(path):
    p = PurePosixPath(path)
    return str(p.with_name("index.html") if p.name == "README.md" else p.with_suffix(".html"))


def relpath(from_page, to_page):
    return posixpath.relpath(to_page, posixpath.dirname(from_page) or ".")


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def gather(root):
    files = set(ROOTS)
    for section in SECTIONS:
        for f in (root / section).rglob("*.md"):
            if f.is_symlink() or any(p.is_symlink() for p in f.parents if p != root):
                raise ValueError(f"link simbólico: {f}")
            files.add(f.relative_to(root).as_posix())
    return sorted(files)


def build(root, dest, revision):
    paths = gather(root)
    if dest.exists() or dest.is_symlink() or not dest.parent.is_dir():
        raise ValueError("destino novo com pai existente")
    docs, anchors, errors = {}, {}, []
    for path in paths:
        f = root / path
        if f.is_symlink() or not f.read_bytes().strip():
            raise ValueError(f"arquivo inválido {path}")
        docs[path] = json.loads(pandoc("-f", "gfm-raw_html", "-t", "json", content=f.read_text(encoding="utf-8")))
        anchors[path] = {n["c"][1][0] for n in walk(docs[path]) if n.get("t") == "Header"}
    count = 0
    for path, ast in docs.items():
        for n in walk(ast):
            if n.get("t") not in ("Link", "Image"):
                continue
            target = n["c"][-1]
            url = target[0]
            x = urlsplit(url)
            if x.scheme in ("http", "https", "mailto"):
                continue
            if x.scheme or x.netloc or url.startswith("/"):
                errors.append(f"{path}: destino não permitido {url}")
                continue
            p = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(x.path))) if x.path else path
            if p.startswith("../") or p == "..":
                errors.append(f"{path}: caminho fora da raiz {url}")
                continue
            if p not in docs and (root / p).is_dir() and p + "/README.md" in docs:
                p += "/README.md"
            count += 1
            if p in docs:
                if x.fragment and unquote(x.fragment) not in anchors[p]:
                    errors.append(f"{path}: âncora ausente {url}")
                target[0] = relpath(page_path(path), page_path(p)) + ("#" + x.fragment if x.fragment else "")
            elif (root / p).is_file() or (root / p).is_dir():
                # Fora do portal: referência explícita ao GitHub no SHA do build.
                kind = "tree" if (root / p).is_dir() else "blob"
                target[0] = f"{REPO}/{kind}/{revision}/{quote(p, safe='/')}" + ("#" + x.fragment if x.fragment else "")
            else:
                errors.append(f"{path}: arquivo ausente {url}")
    if errors:
        raise ValueError("\n".join(errors))
    dest.mkdir()
    (dest / "style.css").write_bytes((root / "portal/style.css").read_bytes())
    for path, ast in docs.items():
        page = page_path(path)
        raw = pandoc("-f", "json", "-t", "html5", "--wrap=none", content=json.dumps(ast, ensure_ascii=False))
        raw = raw.replace("<table", '<div class="table-container" tabindex="0" role="region" aria-label="Tabela com rolagem"><table').replace("</table>", "</table></div>")
        heading = next((x for x in (root/path).read_text(encoding="utf-8").splitlines() if x.startswith("# ")), path)
        title = heading.removeprefix("# ")
        nav = "".join(f'<li><a href="{ESC(relpath(page,page_path(p)))}"'+
                      (' aria-current="page"' if p == path else "") + f'>{ESC(label)}</a></li>' for label,p in NAV)
        result = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ESC(title)} | Engenharia de Software II</title><link rel="stylesheet" href="{ESC(relpath(page,'style.css'))}"></head>
<body><a class="skip" href="#conteudo">Ir para conteúdo</a><header><p class="site-title"><a href="{ESC(relpath(page,'index.html'))}">Engenharia de Software II — Fatec</a></p>
<nav aria-label="Navegação principal"><ul>{nav}</ul></nav></header><div class="layout"><main id="conteudo">{raw}</main>
<footer>Material derivado da revisão <a href="{REPO}/commit/{revision}">{revision[:12]}</a>. <a href="{REPO}/blob/{revision}/{quote(path,safe='/')}">Markdown canônico no GitHub</a>. Planejamento de referência; confirmar oferta local.</footer></div></body></html>
"""
        out = dest / page
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(result, encoding="utf-8")
    (dest / ".nojekyll").write_text("Portal estático; sem processamento Jekyll.\n",encoding="utf-8")
    print(f"OK: {len(paths)} páginas, {count} links internos de origem conferidos, revisão {revision}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, required=True)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.revision):
        parser.error("SHA completo obrigatório")
    try:
        build(ROOT, args.dest, args.revision)
    except (ValueError, OSError, subprocess.CalledProcessError) as e:
        print(f"FALHA: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
