#!/usr/bin/env python3
"""Genera las páginas de lectura del capítulo 1 a partir del Markdown literal."""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FUENTES = ROOT / "scripts" / "fuentes"

BOOK_ICON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M4 4.6A2.6 2.6 0 0 1 6.6 2H20v17.2H6.6A2.6 2.6 0 0 0 4 21.8V4.6z'
    'm2.6-.8c-.7 0-1.3.6-1.3 1.3V18.7c.4-.3.8-.5 1.3-.5H18.2V3.8H6.6zM8 7h8v1.5H8V7zm0 3.2h8V12H8v-1.8z"/>'
    "</svg>"
)

def footer(lang):
    src = (
        ROOT / "libros/el-precio-del-silencio/index.html"
        if lang == "es"
        else ROOT / "en/books/the-silicon-war/index.html"
    )
    text = src.read_text(encoding="utf-8")
    match = re.search(r"<footer>.*?</footer>", text, re.S)
    if not match:
        raise SystemExit(f"sin footer en {src}")
    return match.group(0)


def social_nav(lang):
    block = footer(lang)
    match = re.search(r'<nav class="social".*?</nav>', block, re.S)
    if not match:
        raise SystemExit("sin redes en el footer")
    return match.group(0)


def inline(text):
    parts = re.split(r"\*([^*\n]+)\*", text)
    out = []
    for i, part in enumerate(parts):
        escaped = html.escape(part, quote=False)
        out.append(f"<em>{escaped}</em>" if i % 2 else escaped)
    return "".join(out)


def blocks(markdown):
    lines = markdown.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise SystemExit("el Markdown no abre con un título de capítulo")
    title = lines[0][2:].strip()
    body = []
    for line in lines[1:]:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped in ("* * *", "***"):
            body.append('<div class="scene-break" aria-hidden="true">* * *</div>')
            continue
        body.append(f"<p>{inline(stripped)}</p>")
    return title, "\n".join(body)


def minutes(words):
    return max(1, round(words / 200))


def buy(href, label, primary=True):
    kind = "buy" if primary else "buy alt"
    return f'<a class="{kind}" href="{href}" rel="noopener">{label}</a>'


BOOKS = [
    {
        "source": "la-guerra-del-silicio.md",
        "out": ROOT / "libros/la-guerra-del-silicio/capitulo-1/index.html",
        "lang": "es",
        "book": "La guerra del silicio",
        "author": "Jaxen Kross",
        "author_href": "/autores/jaxen-kross/",
        "canonical": "https://doshelenas.com/libros/la-guerra-del-silicio/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/la-guerra-del-silicio/",
        "image": "https://doshelenas.com/guerra-del-silicio.jpg",
        "image_alt": "Portada de La guerra del silicio, de Jaxen Kross",
        "words": 2677,
        "en_href": "/en/books/the-silicon-war/chapter-1/",
        "alternates": [
            ("es", "https://doshelenas.com/libros/la-guerra-del-silicio/capitulo-1/"),
            ("en", "https://doshelenas.com/en/books/the-silicon-war/chapter-1/"),
            ("x-default", "https://doshelenas.com/libros/la-guerra-del-silicio/capitulo-1/"),
        ],
        "cbuys": [
            buy("https://www.amazon.es/dp/B0HJ2WDL73", "Comprar en Kindle"),
            buy("https://www.amazon.es/dp/B0HT92RZKM", "Tapa blanda", primary=False),
        ],
        "edition_note": 'Edición en inglés: <a href="/en/books/the-silicon-war/chapter-1/" hreflang="en" lang="en">The Silicon War: The Awakening of ARES</a>.',
        "edition": {
            "href": "/en/books/the-silicon-war/chapter-1/",
            "hreflang": "en",
            "lang": "en",
            "label": "Leer en inglés",
        },
    },
    {
        "source": "the-silicon-war-en.md",
        "out": ROOT / "en/books/the-silicon-war/chapter-1/index.html",
        "lang": "en",
        "book": "The Silicon War: The Awakening of ARES",
        "author": "Jaxen Kross",
        "author_href": "/en/authors/jaxen-kross/",
        "canonical": "https://doshelenas.com/en/books/the-silicon-war/chapter-1/",
        "book_url": "https://doshelenas.com/en/books/the-silicon-war/",
        "image": "https://doshelenas.com/guerra-del-silicio.jpg",
        "image_alt": "Cover of The Silicon War, by Jaxen Kross",
        "words": 2471,
        "es_href": "/libros/la-guerra-del-silicio/capitulo-1/",
        "alternates": [
            ("es", "https://doshelenas.com/libros/la-guerra-del-silicio/capitulo-1/"),
            ("en", "https://doshelenas.com/en/books/the-silicon-war/chapter-1/"),
            ("x-default", "https://doshelenas.com/libros/la-guerra-del-silicio/capitulo-1/"),
        ],
        "cbuys": [
            buy("https://www.amazon.com/dp/B0HV1X31J3", "Kindle on Amazon"),
            buy("https://www.amazon.com/dp/B0HV8CLWG7", "Paperback on Amazon", primary=False),
        ],
        "edition": {
            "href": "/libros/la-guerra-del-silicio/capitulo-1/",
            "hreflang": "es",
            "lang": "es",
            "label": "Spanish edition",
        },
    },
    {
        "source": "el-quijote-en-el-tiempo-i.md",
        "out": ROOT / "libros/el-quijote-en-el-tiempo-i/capitulo-1/index.html",
        "lang": "es",
        "book": "El Quijote en el tiempo I",
        "author": "Don Álvaro de Mendoza",
        "author_href": "/autores/don-alvaro-de-mendoza/",
        "canonical": "https://doshelenas.com/libros/el-quijote-en-el-tiempo-i/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/el-quijote-en-el-tiempo-i/",
        "image": "https://doshelenas.com/quijote-en-el-tiempo.jpg",
        "image_alt": "Portada de El Quijote en el tiempo I, de Don Álvaro de Mendoza",
        "words": 2748,
        "en_href": "/en/books/el-quijote-en-el-tiempo-i/",
        "cbuys": [
            buy("https://www.amazon.com/dp/B0HTRCFZVB", "Comprar en Kindle"),
            buy("https://www.amazon.es/dp/B0HTRBVSYM", "Tapa blanda", primary=False),
        ],
    },
    {
        "source": "el-alfa-que-me-condeno.md",
        "out": ROOT / "libros/el-alfa-que-me-condeno/capitulo-1/index.html",
        "lang": "es",
        "book": "El Alfa que me condenó",
        "author": "Valeria Nox",
        "author_href": "/autores/valeria-nox/",
        "canonical": "https://doshelenas.com/libros/el-alfa-que-me-condeno/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/el-alfa-que-me-condeno/",
        "image": "https://doshelenas.com/el-alfa-que-me-condeno.jpg",
        "image_alt": "Portada de El Alfa que me condenó, de Valeria Nox",
        "words": 2419,
        "en_href": "/en/books/el-alfa-que-me-condeno/",
        "cbuys": [
            buy("https://www.amazon.es/dp/B0HTX6PVXS", "Comprar en Kindle"),
            buy("https://www.amazon.es/dp/B0HTXSB644", "Tapa blanda", primary=False),
        ],
    },
    {
        "source": "el-eco-de-los-abismos.md",
        "out": ROOT / "libros/el-eco-de-los-abismos/capitulo-1/index.html",
        "lang": "es",
        "book": "El eco de los abismos",
        "author": "Edmund Hargreaves",
        "author_href": "/autores/edmund-hargreaves/",
        "canonical": "https://doshelenas.com/libros/el-eco-de-los-abismos/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/el-eco-de-los-abismos/",
        "image": "https://doshelenas.com/el-eco-de-los-abismos.jpg",
        "image_alt": "Portada de El eco de los abismos, de Edmund Hargreaves",
        "words": 4051,
        "en_href": "/en/books/el-eco-de-los-abismos/",
        "cbuys": [
            buy("https://www.amazon.es/dp/B0HTKH4MNM", "Comprar en Kindle"),
            buy("https://www.amazon.es/dp/B0HVTSR78F", "Tapa blanda", primary=False),
        ],
    },
    {
        "source": "el-precio-del-silencio.md",
        "out": ROOT / "libros/el-precio-del-silencio/capitulo-1/index.html",
        "lang": "es",
        "book": "El Precio del Silencio",
        "author": "Rocío Quirós",
        "author_href": "/autores/rocio-quiros/",
        "canonical": "https://doshelenas.com/libros/el-precio-del-silencio/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/el-precio-del-silencio/",
        "image": "https://doshelenas.com/og.jpg",
        "image_alt": "Sello de Dos Helenas",
        "words": 2751,
        "en_href": "/en/books/el-precio-del-silencio/",
        "author_x": "https://x.com/RQuirosAutora",
        "coming": True,
    },
    {
        "source": "el-camino-del-silencio-estrategico.md",
        "out": ROOT / "libros/el-camino-del-silencio-estrategico/capitulo-1/index.html",
        "lang": "es",
        "book": "El Camino del Silencio Estratégico",
        "author": "Zaleos Draken",
        "author_href": "/autores/zaleos-draken/",
        "canonical": "https://doshelenas.com/libros/el-camino-del-silencio-estrategico/capitulo-1/",
        "book_url": "https://doshelenas.com/libros/el-camino-del-silencio-estrategico/",
        "image": "https://doshelenas.com/el-camino-del-silencio-estrategico.jpg",
        "image_alt": "Portada de El Camino del Silencio Estratégico, de Zaleos Draken",
        "words": 449,
        "en_href": "/en/books/el-camino-del-silencio-estrategico/",
        "coming": True,
    },
]


def lang_nav(book):
    if book["lang"] == "es":
        en = book["en_href"]
        return f'''<nav class="lang" aria-label="Idioma">
        <span lang="es" aria-current="page">ES</span>
        <span class="langsep" aria-hidden="true">|</span>
        <a href="{en}" hreflang="en" lang="en" aria-label="English">EN</a>
      </nav>'''
    es = book["es_href"]
    return f'''<nav class="lang" aria-label="Language">
        <a href="{es}" hreflang="es" lang="es" aria-label="Español">ES</a>
        <span class="langsep" aria-hidden="true">|</span>
        <span lang="en" aria-current="page">EN</span>
      </nav>'''


def header(book):
    if book["lang"] == "es":
        brand = "/"
        nav_label = "Secciones"
        links = '''<a href="/#novedades">Novedades</a>
        <a href="/#catalogo">Próximamente</a>
        <a href="/#autores">Autores</a>
        <a href="/guias/">Guías</a>
        <a href="/club-lectores/">Club de Lectores</a>
        <a href="/#sello">El sello</a>'''
    else:
        brand = "/en/"
        nav_label = "Sections"
        links = '''<a href="/en/#novedades">New titles</a>
        <a href="/en/#catalogo">Forthcoming</a>
        <a href="/en/#autores">Authors</a>
        <a href="/guias/" hreflang="es" lang="es">Guías</a>
        <a href="/club-lectores/" hreflang="es" lang="es">Club de Lectores</a>
        <a href="/en/#sello">The imprint</a>'''
    return f'''<header class="top">
  <div class="wrap">
    <a class="brand" href="{brand}"><span class="ci mini" aria-hidden="true"></span><span>Dos Helenas</span></a>
    <div class="bar">
      <nav class="nav" aria-label="{nav_label}">
        {links}
      </nav>
      {lang_nav(book)}
    </div>
  </div>
</header>'''


def edition_bits(book):
    note = f'<p>{book["edition_note"]}</p>' if book.get("edition_note") else ""
    ed = book.get("edition")
    link = ""
    if ed:
        link = (
            f'<a class="buy alt" href="{ed["href"]}" hreflang="{ed["hreflang"]}" '
            f'lang="{ed["lang"]}">{ed["label"]}</a>'
        )
    return note, link


def cta(book):
    if book.get("coming"):
        redes = social_nav("es")
        author = html.escape(book["author"])
        title = html.escape(book["book"])
        links = (
            f'<a class="buy" href="../">Ver la ficha del libro</a>'
            f'<a class="buy alt" href="{book["author_href"]}">{author}</a>'
        )
        if book.get("author_x"):
            links += (
                f'<a class="buy alt" href="{book["author_x"]}" rel="noopener" '
                f'target="_blank">{author} en X</a>'
            )
        return f'''<aside class="cta-lectura" id="seguir">
        <h2>Próximamente en Amazon</h2>
        <p>Este capítulo es una muestra. <em>{title}</em> se publicará en Amazon. La ficha del libro, la página de {author} y las redes del sello anunciarán el lanzamiento.</p>
        <p class="compras">{links}</p>
        <p class="cta-nota">Dos Helenas en redes</p>
        {redes}
      </aside>'''
    note, edition = edition_bits(book)
    status = f'<span class="status">{book["status"]}</span>' if book.get("status") else ""
    buys = "".join(book["cbuys"])
    if book["lang"] == "en":
        return f'''<aside class="cta-lectura" id="seguir">
        <h2>Keep reading</h2>
        <p>This chapter is a free preview. The novel is on sale at Amazon.</p>
        {note}
        <p class="compras">{buys}{edition}{status}<a class="mas" href="../">Back to the book page</a></p>
      </aside>'''
    return f'''<aside class="cta-lectura" id="seguir">
        <h2>Sigue leyendo</h2>
        <p>Este capítulo es una muestra gratuita. La novela completa está a la venta en Amazon.</p>
        {note}
        <p class="compras">{buys}{edition}{status}<a class="mas" href="../">Ver la ficha del libro</a></p>
      </aside>'''


def club_cta(book):
    if book["lang"] != "es":
        return ""
    return '''<aside class="club-cta">
        <p class="kicker">Club de Lectores</p>
        <h2>¿Quieres más capítulos como este?</h2>
        <p>Únete al Club de Lectores: avisos de lanzamiento filtrados por género, relatos exclusivos más adelante y el resto de primeros capítulos, sin spam.</p>
        <p class="compras"><a class="buy" href="/club-lectores/">Unirme al club</a></p>
      </aside>'''


def description(book):
    if book["lang"] == "en":
        return (
            f"Read chapter 1 of {book['book']}, by {book['author']}, free. "
            "A preview from Dos Helenas. Kindle and paperback are on sale."
        )
    if book.get("coming"):
        return (
            f"Lectura gratuita del capítulo 1 de {book['book']}, de {book['author']}. "
            "Próximamente en Amazon. Dos Helenas."
        )
    return (
        f"Lectura gratuita del capítulo 1 de {book['book']}, de {book['author']}. "
        "Dos Helenas."
    )


def page(book, title, prose):
    lang = book["lang"]
    desc = description(book)
    mins = minutes(book["words"])
    locale = "es_ES" if lang == "es" else "en_US"
    alt_locale = "en_US" if lang == "es" else "es_ES"
    back = "← Volver a la ficha del libro" if lang == "es" else "← Back to book page"
    eyebrow = "Capítulo 1 · Lectura gratuita" if lang == "es" else "Chapter 1 · Free preview"
    tiempo = f"~{mins} min de lectura" if lang == "es" else f"~{mins} min read"
    home = "Inicio" if lang == "es" else "Home"
    home_href = "/" if lang == "es" else "/en/"
    chapter_name = "Capítulo 1" if lang == "es" else "Chapter 1"
    alts = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{url}">'
        for code, url in book.get("alternates", [])
    )
    crumb_home = "Inicio" if lang == "es" else "Home"
    position_book = html.escape(book["book"], quote=True)
    safe_title = html.escape(title, quote=True)
    safe_desc = html.escape(desc, quote=True)
    safe_author = html.escape(book["author"], quote=True)
    doc_title = f"{title} · {book['book']} · Dos Helenas"
    safe_doc = html.escape(doc_title, quote=True)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{safe_doc}</title>
<meta name="description" content="{safe_desc}">
<link rel="canonical" href="{book["canonical"]}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0E1830">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Dos Helenas">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{alt_locale}">
<meta property="og:url" content="{book["canonical"]}">
<meta property="og:title" content="{safe_doc}">
<meta property="og:description" content="{safe_desc}">
<meta property="og:image" content="{book["image"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{safe_doc}">
<meta name="twitter:description" content="{safe_desc}">
<meta name="twitter:image" content="{book["image"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Libre+Franklin:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/estilo.css">
<link rel="stylesheet" href="/paginas.css">
<script type="application/ld+json">
{{
 "@context": "https://schema.org",
 "@graph": [
  {{
   "@type": "Chapter",
   "@id": "{book["canonical"]}#capitulo",
   "name": "{safe_title}",
   "url": "{book["canonical"]}",
   "position": 1,
   "isAccessibleForFree": true,
   "inLanguage": "{lang}",
   "author": {{
    "@type": "Person",
    "name": "{safe_author}",
    "url": "https://doshelenas.com{book["author_href"]}"
   }},
   "isPartOf": {{
    "@type": "Book",
    "@id": "{book["book_url"]}#libro",
    "name": "{position_book}",
    "url": "{book["book_url"]}"
   }},
   "publisher": {{
    "@type": "Organization",
    "name": "Dos Helenas",
    "url": "https://doshelenas.com/"
   }}
  }},
  {{
   "@type": "BreadcrumbList",
   "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "{crumb_home}", "item": "https://doshelenas.com{home_href}"}},
    {{"@type": "ListItem", "position": 2, "name": "{position_book}", "item": "{book["book_url"]}"}},
    {{"@type": "ListItem", "position": 3, "name": "{chapter_name}", "item": "{book["canonical"]}"}}
   ]
  }}
 ]
}}
</script>
</head>
<body>
<div class="read-progress" aria-hidden="true"><span id="read-bar"></span></div>
{header(book)}
<main>
<section class="band">
  <div class="wrap">
    <article class="lectura">
      <p class="miga"><a href="{home_href}">{home}</a> › <a href="../">{html.escape(book["book"])}</a> › {chapter_name}</p>
      <header class="lectura-head">
        <p class="volver"><a href="../">{back}</a></p>
        <p class="leyenda">{eyebrow}</p>
        <p class="obra"><a href="../">{html.escape(book["book"])}</a></p>
        <p class="by"><a href="{book["author_href"]}">{html.escape(book["author"])}</a></p>
        <h1>{html.escape(title)}</h1>
        <p class="tiempo">{tiempo}</p>
      </header>
      <div class="prosa">
{prose}
      </div>
      {cta(book)}
      {club_cta(book)}
    </article>
  </div>
</section>
</main>
{footer(lang)}
<script>
(function () {{
  var bar = document.getElementById("read-bar");
  var prose = document.querySelector(".prosa");
  if (!bar || !prose) return;
  function tick() {{
    var start = prose.getBoundingClientRect().top + window.scrollY;
    var span = prose.offsetHeight - window.innerHeight;
    var p = span <= 0 ? 1 : (window.scrollY - start) / span;
    if (p < 0) p = 0;
    if (p > 1) p = 1;
    bar.style.width = (p * 100) + "%";
  }}
  document.addEventListener("scroll", tick, {{passive: true}});
  window.addEventListener("resize", tick);
  tick();
}})();
</script>
<script data-goatcounter="https://doshelenas.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
'''


def main():
    for book in BOOKS:
        title, prose = blocks((FUENTES / book["source"]).read_text(encoding="utf-8"))
        book["out"].parent.mkdir(parents=True, exist_ok=True)
        book["out"].write_text(page(book, title, prose), encoding="utf-8")
        print(book["out"].relative_to(ROOT))


if __name__ == "__main__":
    main()
