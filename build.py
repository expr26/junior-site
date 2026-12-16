"""
Static site generator for the junior Maths and Science site (ages 9 to 14).

    python3 build.py        -> dist/   (Cloudflare Pages runs this on every push)

Same approach as examinerprep-generator, kept small on purpose:
  pages/*.html       one file per page; the first line is a JSON header comment, the rest is the page body
  topics/*.json      one file per topic: explanations and practice questions (rendered by topics.py)
  partials/*.html    shared head, header and footer, with {{placeholders}}
  static/            CSS, fonts and JS, copied to /static/
The build stops with an error if a page is missing its title or description, or if two pages share a URL.
Standard library only: no pip install needed.
"""
import hashlib
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import config

HERE = Path(__file__).resolve().parent
PAGES = HERE / "pages"
PARTIALS = HERE / "partials"
STATIC = HERE / "static"
DIST = HERE / "dist"

HEADER_RE = re.compile(r"\A\s*<!--\s*(\{.*?\})\s*-->\s*", re.S)


def fail(msg):
    print(f"BUILD FAILED: {msg}", file=sys.stderr)
    sys.exit(1)


def partial(name):
    return (PARTIALS / name).read_text(encoding="utf-8")


def fill(template, values):
    def sub(m):
        key = m.group(1)
        if key not in values:
            fail(f"unknown placeholder {{{{{key}}}}}")
        return values[key]
    return re.sub(r"\{\{(\w+)\}\}", sub, template)


def url_for(src):
    """pages/index.html -> /, pages/404.html -> /404.html, pages/a/b.html -> /a/b/"""
    rel = src.relative_to(PAGES).with_suffix("")
    if rel.as_posix() == "index":
        return "/"
    if rel.as_posix() == "404":
        return "/404.html"
    if rel.name == "index":
        rel = rel.parent
    return f"/{rel.as_posix()}/"


def out_path(url):
    if url.endswith(".html"):
        return DIST / url.lstrip("/")
    return DIST / url.lstrip("/") / "index.html"


def read_page(src):
    text = src.read_text(encoding="utf-8")
    m = HEADER_RE.match(text)
    if not m:
        fail(f"{src.relative_to(HERE)}: first line must be a JSON header comment, e.g. <!-- {{\"title\": \"...\", \"description\": \"...\"}} -->")
    try:
        meta = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        fail(f"{src.relative_to(HERE)}: bad JSON header ({e})")
    for key in ("title", "description"):
        if not meta.get(key):
            fail(f"{src.relative_to(HERE)}: header needs a non-empty \"{key}\"")
    return meta, text[m.end():]


def beacon():
    if not config.CF_BEACON_TOKEN:
        return ""
    data = html.escape(json.dumps({"token": config.CF_BEACON_TOKEN}), quote=True)
    return (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
            f'data-cf-beacon="{data}"></script>')


def render(meta, body, url):
    full_title = meta["title"] if meta.get("title_exact") else f'{meta["title"]} | {config.SITE_NAME}'
    if len(full_title) > 65:   # 3 Dec 2026: Google cuts titles near 60 characters; keep the page's own words, drop the site name
        full_title = meta["title"]
    canonical = config.SITE_URL.rstrip("/") + ("/" if url == "/" else url)
    values = {
        "lang": config.LANG,
        "title": html.escape(full_title),
        "description": html.escape(meta["description"], quote=True),
        "canonical": html.escape(canonical, quote=True),
        "robots": "noindex" if meta.get("noindex") else "index,follow",
        "site_name": html.escape(config.SITE_NAME),
        "tagline": html.escape(config.TAGLINE),
        "sister_name": html.escape(config.SISTER_NAME),
        "sister_url": config.SISTER_URL,
        "year": str(date.today().year),
        "beacon": beacon(),
        "contact_email": html.escape(config.CONTACT_EMAIL),
        "mascot": partial("mascot.svg"),
    }
    page = fill(partial("layout.html"), {
        "head": fill(partial("head.html"), values),
        "header": fill(partial("header.html"), values),
        "footer": fill(partial("footer.html"), values),
        "body": fill(body, values),
        "lang": values["lang"],
        "body_class": html.escape(meta.get("body_class", ""), quote=True),
    })
    return page


def write_sitemap(urls):
    base = config.SITE_URL.rstrip("/")
    today = date.today().isoformat()
    rows = "".join(f"  <url><loc>{html.escape(base + u)}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + "</urlset>\n", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /static/audio/\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")   # 7 Dec 2026: narration folders were crawled as pages (GSC 404s)


STATIC_REF = re.compile(r'((?:src|href)="/static/[^"?#]+\.(?:css|js))"')


def bust(html, cache={}):
    """/static/x.css -> /static/x.css?v=<hash>, so a changed file is not served from the one-week browser cache."""
    def sub(m):
        path = m.group(1).split('"', 1)[1]
        if path not in cache:
            f = DIST / path.lstrip("/")
            cache[path] = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
        return m.group(1) + (f"?v={cache[path]}" if cache[path] else "") + '"'
    return STATIC_REF.sub(sub, html)


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(STATIC, DIST / "static")
    for name in ("_headers", "_redirects"):
        if (HERE / name).exists():
            shutil.copy(HERE / name, DIST / name)

    jobs = []   # (url, meta, body, where it came from)
    for src in sorted(PAGES.rglob("*.html")):
        meta, body = read_page(src)
        jobs.append((url_for(src), meta, body, src.relative_to(HERE)))
    import topics   # topic hubs and unit pages from topics/*.json
    import games    # the /games/ page and one page per live game, from games/games.json
    import qbank    # the KS3 question bank, from qbank/
    import videos   # theory videos, from videos/
    import glossary   # /glossary/, from glossary/terms.json
    import ks2        # /ks2/, the corner for ages 9 to 11
    import diag       # level checks such as /ready-for-year-7/, from diag/
    import parents    # /parents/ guides and the curriculum map, from parents/
    import teachers   # /teachers/ and a teaching pack per question-bank topic
    import experiments  # /experiments/, science to do at home
    import worksheets   # /worksheets/, the worksheet maker
    import printables   # /printables/, times tables sheets and KS2 worksheets
    import whatis       # /what-is/, explainer pages for big ideas
    import exams        # exam-prep hubs: /sats/, /11-plus/, /checkpoint/...
    import years        # /year-4/ to /year-9/
    import mtc          # /times-tables-check/, Year 4 multiplication tables check practice
    import methods      # /parents/maths-methods/, school written methods for parents
    import mathtools    # /tools/, free maths tools (protractor, fraction wall...)
    import potw         # /problem-of-the-week/, from potw/problems.json
    import sheets       # hand-written printable sheets from sheets/ (seasonal maths, SATs-style papers...)
    try:
        jobs += topics.pages()
        jobs += games.pages()
        jobs += qbank.pages()
        jobs += videos.pages()
        jobs += glossary.pages()
        jobs += ks2.pages()
        jobs += diag.pages()
        jobs += parents.pages()
        jobs += teachers.pages()
        jobs += experiments.pages()
        jobs += worksheets.pages()
        jobs += printables.pages()
        jobs += whatis.pages()
        jobs += sheets.pages()
        jobs += potw.pages()
        jobs += mathtools.pages()
        jobs += methods.pages()
        jobs += mtc.pages()
        jobs += years.pages()
        jobs += exams.pages()
        (DIST / "static" / "topics.json").write_text(json.dumps(topics.index()), encoding="utf-8")
        (DIST / "static" / "diag.json").write_text(json.dumps(diag.index()), encoding="utf-8")
    except topics.ContentError as e:
        fail(str(e))

    seen, sitemap = {}, []
    for url, meta, body, origin in jobs:
        if url in seen:
            fail(f"{origin} and {seen[url]} both make {url}")
        seen[url] = origin
        dest = out_path(url)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(bust(render(meta, body, url)), encoding="utf-8")
        if not meta.get("noindex") and url != "/404.html":
            sitemap.append(url)

    write_sitemap(sitemap)
    no_email_signup()
    print(f"built {len(seen)} pages into dist/ ({len(sitemap)} in sitemap)")


# 16 Dec 2026 (GDPR brief §5): ages 9 to 14, so no email sign-up of any kind may reach the built site.
SIGNUP_MARKERS = re.compile(r"/api/subscribe|EPSUB|sender\.net|mailerlite|formspree|type=[\"']?email", re.I)


def no_email_signup():
    bad = []
    for f in DIST.rglob("*"):
        if f.suffix in (".html", ".js") and f.is_file():
            m = SIGNUP_MARKERS.search(f.read_text(encoding="utf-8", errors="ignore"))
            if m:
                bad.append(f"{f.relative_to(DIST)} ({m.group(0)})")
    if bad:
        fail("email sign-up found in the Junior build (not allowed, GDPR brief 16 Dec 2026): " + ", ".join(bad[:10]))


if __name__ == "__main__":
    main()
