"""Validação estrutural do HTML final, links e âncoras locais."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
import sys

# A identidade comum não deve voltar a incorporar as instituições de origem.
# Fragmentos mantêm os próprios identificadores fora do material corrente.
INSTITUTION_MARKERS = re.compile(
    r"fa(?:tec)|se(?:nai)|ceet(?:eps)|centro\s+paula\s+souza|\b(?:c[p]s|cge[s]g|ces[u])\b",
    re.IGNORECASE,
)


def assert_neutral(text, path):
    assert not INSTITUTION_MARKERS.search(text), f"Identidade institucional específica: {path}"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.main = self.nav = self.h1 = 0
        self.lang = None
        self.alt_missing = 0
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "main":
            self.main += 1
        if tag == "nav" and a.get("aria-label"):
            self.nav += 1
        if tag == "h1":
            self.h1 += 1
        if tag == "script":
            self.scripts += 1
        if tag == "img" and "alt" not in a:
            self.alt_missing += 1
        for name in ("href", "src"):
            if name in a:
                self.links.append(a[name])


def check(root):
    root = root.resolve()
    pages = {}
    total = 0
    for file in root.rglob("*.html"):
        parsed = Page()
        content = file.read_text(encoding="utf-8")
        assert_neutral(content, file)
        parsed.feed(content)
        assert parsed.lang == "pt-BR" and parsed.main == 1 and parsed.nav >= 1, file
        assert parsed.h1 >= 1 and "conteudo" in parsed.ids and not parsed.alt_missing and not parsed.scripts, file
        assert len(parsed.ids) == len(set(parsed.ids)), f"IDs duplicados {file}"
        pages[file] = parsed
    assert root / "index.html" in pages and len(pages) > 15
    for file, p in pages.items():
        for link in p.links:
            u = urlsplit(link)
            if u.scheme in ("http", "https", "mailto"):
                continue
            assert not u.scheme and not u.netloc, (file, link)
            dest = (file.parent / unquote(u.path)).resolve() if u.path else file
            assert dest.is_relative_to(root) and dest.is_file(), (file, link)
            if u.fragment:
                assert dest in pages and unquote(u.fragment) in pages[dest].ids, (file, link)
            total += 1
    for n in range(1,16):
        matched = [p for p in pages if p.parent.name.startswith(f"{n:02d}-") and p.name == "material.html"]
        assert len(matched) == 1, n
    print(f"OK: {len(pages)} páginas HTML, {total} links/âncoras locais, 15 materiais; sem scripts externos, estrutura semântica conferida.")
    return len(pages), total


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 tools/check_portal.py DIRETORIO")
    try:
        check(Path(sys.argv[1]))
    except (OSError, AssertionError, ValueError) as exc:
        sys.exit(f"FALHA: {exc}")
