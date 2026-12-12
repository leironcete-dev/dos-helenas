#!/usr/bin/env python3
"""Comprueba el texto literal, el HTML y que el diff no borre el catálogo."""

import html
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUENTES = ROOT / "scripts" / "fuentes"

PAIRS = [
    ("la-guerra-del-silicio.md", "libros/la-guerra-del-silicio/capitulo-1/index.html", 2677),
    ("the-silicon-war-en.md", "en/books/the-silicon-war/chapter-1/index.html", 2471),
    ("el-quijote-en-el-tiempo-i.md", "libros/el-quijote-en-el-tiempo-i/capitulo-1/index.html", 2748),
    ("el-alfa-que-me-condeno.md", "libros/el-alfa-que-me-condeno/capitulo-1/index.html", 2419),
    ("el-eco-de-los-abismos.md", "libros/el-eco-de-los-abismos/capitulo-1/index.html", 4051),
    ("el-precio-del-silencio.md", "libros/el-precio-del-silencio/capitulo-1/index.html", 2751),
    ("el-camino-del-silencio-estrategico.md", "libros/el-camino-del-silencio-estrategico/capitulo-1/index.html", 449),
]

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "source", "track", "wbr",
}
MARKERS = [
    "Jaxen Kross", "Valeria Nox", "Don Álvaro de Mendoza", "Rocío Quirós",
    "Edmund Hargreaves", "Elara Voss", "Zaleos Draken",
    "La guerra del silicio", "The Silicon War", "El Quijote en el tiempo I",
    "El Alfa que me condenó", "El eco de los abismos", "El Precio del Silencio",
    "La Sombra del Círculo Dorado", "El Camino del Silencio Estratégico",
    'id="novedades"', 'id="catalogo"', 'id="autores"', 'id="sello"',
]
FILES = [
    "index.html", "en/index.html",
    "libros/la-guerra-del-silicio/index.html",
    "libros/el-quijote-en-el-tiempo-i/index.html",
    "libros/el-alfa-que-me-condeno/index.html",
    "libros/el-eco-de-los-abismos/index.html",
    "libros/el-precio-del-silencio/index.html",
    "libros/el-camino-del-silencio-estrategico/index.html",
    "en/books/the-silicon-war/index.html",
    "en/books/la-guerra-del-silicio/index.html",
    "en/books/el-quijote-en-el-tiempo-i/index.html",
    "en/books/el-alfa-que-me-condeno/index.html",
    "en/books/el-eco-de-los-abismos/index.html",
    "en/books/el-precio-del-silencio/index.html",
    "en/books/el-camino-del-silencio-estrategico/index.html",
    "sitemap.xml",
]


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"cierre de más: {tag}")
            return
        if self.stack[-1] != tag:
            self.errors.append(f"se esperaba </{self.stack[-1]}> y llegó </{tag}>")
            return
        self.stack.pop()


def md_paragraphs(text):
    out = []
    for line in text.splitlines()[1:]:
        stripped = line.strip()
        if not stripped or stripped in ("* * *", "***"):
            continue
        out.append(re.sub(r"\*([^*\n]+)\*", r"\1", stripped))
    return out


def html_paragraphs(page):
    raw = page.read_text(encoding="utf-8")
    match = re.search(r'<div class="prosa">(.*?)</div>\s*<aside', raw, re.S)
    if not match:
        raise SystemExit(f"sin prosa en {page}")
    paras = re.findall(r"<p>(.*?)</p>", match.group(1), re.S)
    return [re.sub(r"</?em>", "", html.unescape(p)) for p in paras]


def resolve(page, href):
    if not href or href.startswith(("http://", "https://", "mailto:", "#", "data:")):
        return None
    if href.startswith("/"):
        target = ROOT / href.lstrip("/")
    else:
        target = (page.parent / href).resolve()
    if href.endswith("/"):
        target = target / "index.html"
    return target


def check_links(page):
    raw = page.read_text(encoding="utf-8")
    broken = []
    for href in re.findall(r'''(?:href|src)="([^"]+)"''', raw):
        if "ref=" in href.split("?", 1)[-1] or "tag=" in href:
            broken.append(f"tracking en {href}")
        target = resolve(page, href.split("#", 1)[0].split("?", 1)[0])
        if target is not None and not target.is_file():
            broken.append(f"{href} -> {target}")
    return broken


def main():
    failed = False

    def bad(msg):
        nonlocal failed
        failed = True
        print("FALLO", msg)

    for source, rel, expect in PAIRS:
        src = md_paragraphs((FUENTES / source).read_text(encoding="utf-8"))
        page = ROOT / rel
        got = html_paragraphs(page)
        words = sum(len(p.split()) for p in got)
        if got != src or words != expect:
            bad(f"{rel}: palabras {words}/{expect}, párrafos iguales={got == src}")
        else:
            print(f"OK texto {rel} ({words} palabras)")
        parser = Balance()
        parser.feed(page.read_text(encoding="utf-8"))
        if parser.errors or parser.stack:
            bad(f"{rel}: HTML {parser.errors} pila={parser.stack[-5:]}")
        else:
            print(f"OK html {rel}")
        for item in check_links(page):
            bad(f"{rel}: {item}")
        raw = page.read_text(encoding="utf-8")
        chrome = re.sub(r'<div class="prosa">.*?</div>\s*<aside', "<aside", raw, count=1, flags=re.S)
        for banned in ("ChatGPT", "inteligencia artificial", "generado por", "OpenAI"):
            if banned.lower() in chrome.lower():
                bad(f"{rel}: mención fuera del capítulo: {banned}")
        block = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        json.loads(block.group(1))
        if re.search(r"amazon\.[^\"']+\?(?:.*&)?(?:ref|tag)=", raw):
            bad(f"{rel}: enlace de Amazon con seguimiento")

    for rel in FILES:
        page = ROOT / rel
        if rel.endswith(".html"):
            parser = Balance()
            parser.feed(page.read_text(encoding="utf-8"))
            if parser.errors or parser.stack:
                bad(f"{rel}: HTML {parser.errors} pila={parser.stack[-5:]}")
            for item in check_links(page):
                bad(f"{rel}: {item}")
        try:
            old = subprocess.check_output(
                ["git", "show", f"main:{rel}"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
            )
        except subprocess.CalledProcessError:
            print(f"OK nuevo {rel}")
            continue
        new = page.read_text(encoding="utf-8")
        for marker in MARKERS:
            if marker in old and marker not in new:
                bad(f"{rel}: desapareció {marker}")
        if rel == "sitemap.xml":
            old_locs = set(re.findall(r"<loc>(.*?)</loc>", old))
            new_locs = set(re.findall(r"<loc>(.*?)</loc>", new))
            missing = old_locs - new_locs
            if missing:
                bad(f"sitemap perdió {missing}")
            else:
                print(f"OK sitemap conserva {len(old_locs)} URLs y añade {len(new_locs - old_locs)}")

    deleted = subprocess.check_output(
        ["git", "diff", "--diff-filter=D", "--name-only", "main"], cwd=ROOT, text=True
    ).strip()
    if deleted:
        bad(f"archivos borrados:\n{deleted}")

    if failed:
        sys.exit(1)
    print("Verificación completa.")


if __name__ == "__main__":
    main()
