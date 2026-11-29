"""Hand-written printable sheets from sheets/*.json, one page each at /printables/<slug>/ (seasonal maths, SATs-style
arithmetic, bar model problems...). Plain HTML made at build time: open, print or save as a PDF.

A sheet file:
  {"slug", "title", "seo_title", "description", "level", "group", "icon", "intro",
   "note": optional tip shown above the questions,
   "label": optional word before each number ("Day" gives Day 1, Day 2... for an advent calendar),
   "links": [[text, href], ...] shown under the sheet,
   "faq": [[question, answer], ...] optional,
   "questions": [{"q", "a", "explain", "options"?: [...], "fig"?: {...}}]}
"a" is the answer exactly as printed on the answer page. With "options", "a" must be one of them.
Every answer is checked by hand (the build only checks the structure)."""
import html
import json
from pathlib import Path

import topics

HERE = Path(__file__).resolve().parent
E = html.escape
CSS = '<link rel="stylesheet" href="/static/css/qbank.css">'
GROUPS = ["Christmas", "SATs", "Word problems", "11+"]


def _faq(items):
    qs = "".join(f'<details class="card faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]},
        ensure_ascii=False).replace("</", "<\\/")
    return (f'<section class="section tight no-print"><div class="wrap narrow"><h2>Questions parents ask</h2><div class="faqs">{qs}</div></div></section>'
            f'<script type="application/ld+json">{ld}</script>')


def load():
    out = []
    for p in sorted((HERE / "sheets").glob("*.json")):
        s = json.loads(p.read_text(encoding="utf-8"))
        where = p.relative_to(HERE)
        for k in ("slug", "title", "description", "level", "group", "intro", "questions"):
            if not s.get(k):
                raise topics.ContentError(f"{where}: missing \"{k}\"")
        if s["group"] not in GROUPS:
            raise topics.ContentError(f"{where}: group must be one of {GROUPS}")
        for i, q in enumerate(s["questions"], 1):
            for k in ("q", "a", "explain"):
                if not q.get(k):
                    raise topics.ContentError(f"{where} question {i}: missing \"{k}\"")
            if q.get("options") and q["a"] not in q["options"]:
                raise topics.ContentError(f"{where} question {i}: \"a\" must be one of the options")
        s["_where"] = str(where)
        out.append(s)
    return out


def page(s):
    rich = topics.rich
    label = s.get("label")
    items, answers = [], []
    for i, q in enumerate(s["questions"], 1):
        fig = topics.figure(q.get("fig"), f"{s['_where']} question {i}")
        head = f'<b class="sh-day">{E(label)} {i}</b> ' if label else ""
        if q.get("options"):
            body = '<ol class="qb-ws-opts" type="A">' + "".join(f"<li>{rich(o)}</li>" for o in q["options"]) + "</ol>"
            a = "ABCDEF"[q["options"].index(q["a"])] + ": " + rich(q["a"])
        else:
            body = '<p class="qb-ws-line">Answer: <span></span></p>'
            a = rich(q["a"])
        items.append(f'<li class="qb-ws-q"><div class="q-text">{head}{rich(q["q"])}</div>{fig}{body}</li>')
        answers.append(f'<li><b>{a}</b><br><span class="small">{rich(q["explain"])}</span></li>')
    links = "".join(f'<li><a href="{E(h, quote=True)}">{E(t)}</a></li>' for t, h in s.get("links", []))
    note = f'<p class="small">{rich(s["note"])}</p>' if s.get("note") else '<p class="small">Show your working. You may draw on the pictures.</p>'
    body = CSS + f"""
<section class="hero no-print"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › <a href="/printables/">Printables</a> › {E(s["title"])}</p>
  <p class="eyebrow">Free printable · {E(s["level"])}</p>
  <h1>{E(s["title"])}</h1>
  <p class="lede">{rich(s["intro"])}</p>
</div></section>
<section class="section tight"><div class="wrap narrow qb-ws">
  <p class="qb-ws-tools no-print"><button type="button" class="btn" data-print>🖨️ Print or save as PDF</button></p>
  <p class="pt-print-title">{E(s["title"])}</p>
  <p class="qb-ws-name">Name: <span></span> Date: <span></span></p>
  {note}
  <ol class="qb-ws-list{' sh-plain' if label else ''}">{"".join(items)}</ol>
  <div class="qb-ws-answers"><h2>Answers: {E(s["title"])}</h2><ol>{"".join(answers)}</ol></div>
  <p class="small">Free from junior.examinerprep.com</p>
</div></section>
{f'<section class="section tight no-print"><div class="wrap narrow"><h2>Keep going</h2><ul class="qb-ws-all">{links}</ul></div></section>' if links else ''}
{_faq(s["faq"]) if s.get("faq") else ''}
<script src="/static/js/printables.js" defer></script>"""
    meta = {"title": s.get("seo_title", s["title"]), "description": s["description"], "body_class": "qbank qb-ws-page printables"}
    return (f"/printables/{s['slug']}/", meta, body, s["_where"])


def cards(group):
    """Cards for the /printables/ list."""
    return "".join(
        f'<a class="card topic" href="/printables/{s["slug"]}/"><span class="ks2-ic" aria-hidden="true">{s.get("icon", "📝")}</span>'
        f'<span class="tag">{E(s["level"])}</span><h3>{E(s["title"])}</h3><p>{len(s["questions"])} questions with answers</p>'
        f'<span class="go">Open and print →</span></a>' for s in load() if s["group"] == group)


def pages():
    return [page(s) for s in load()]
