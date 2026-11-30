"""/problem-of-the-week/: a new puzzle every Monday in two levels (ages 9 to 11 and ages 11 to 14).

Problems live in potw/problems.json: {"start": Monday of week 1, "weeks": [{"junior": P, "senior": P}, ...]}
P = {"slug", "title", "q", "a": [accepted answers], "unit"?: shown after the box, "hint", "solution"}.
All problems are our own, written in the style of maths challenges (never copied from past papers).
The hub picks this week's pair in the browser (static/js/potw.js) from the date, so it changes on Monday
without a rebuild; after the last week it starts again from week 1. Every answer is checked by hand."""
import html
import json
from datetime import date, timedelta
from pathlib import Path

import topics
from topics import mascot

HERE = Path(__file__).resolve().parent
E = html.escape
LEVELS = {"junior": ("Ages 9 to 11", "🦉"), "senior": ("Ages 11 to 14", "🧠")}


def load():
    d = json.loads((HERE / "potw" / "problems.json").read_text(encoding="utf-8"))
    start = date.fromisoformat(d["start"])
    if start.weekday() != 0:
        raise topics.ContentError("potw/problems.json: \"start\" must be a Monday")
    out, seen = [], set()
    for w, pair in enumerate(d["weeks"]):
        for lv in LEVELS:
            p = pair.get(lv)
            for k in ("slug", "title", "q", "a", "hint", "solution"):
                if not p or not p.get(k):
                    raise topics.ContentError(f"potw/problems.json week {w + 1} {lv}: missing \"{k}\"")
            if p["slug"] in seen:
                raise topics.ContentError(f"potw/problems.json: slug \"{p['slug']}\" used twice")
            seen.add(p["slug"])
            out.append(dict(p, level=lv, week=w + 1, monday=start + timedelta(weeks=w)))
    return start, len(d["weeks"]), out


def _url(p):
    return f"/problem-of-the-week/{p['slug']}/"


def _card(p, cls=""):
    name, ic = LEVELS[p["level"]]
    return (f'<a class="card topic potw-card{cls}" href="{_url(p)}" data-week="{p["week"]}" data-level="{p["level"]}">'
            f'<span class="ks2-ic" aria-hidden="true">{ic}</span><span class="tag">{name}</span>'
            f'<h3>{E(p["title"])}</h3><p>Week {p["week"]}</p><span class="go">Try it →</span></a>')


def hub(start, n, probs):
    data = json.dumps({"start": start.isoformat(), "n": n,
                       "p": {f'{p["week"]}-{p["level"]}': [p["title"], _url(p)] for p in probs}}).replace("</", "<\\/")
    first = "".join(_card(p) for p in probs if p["week"] == 1)
    archive = "".join(f'<li data-week="{p["week"]}"><a href="{_url(p)}">Week {p["week"]}: {E(p["title"])}</a> '
                      f'<span class="small">({LEVELS[p["level"]][0]})</span></li>' for p in probs)
    body = f"""
<section class="hero"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › Problem of the week</p>
  <p class="eyebrow">Free · new every Monday</p>
  <h1>Maths problem of the week</h1>
  <p class="lede">A new puzzle every Monday, in two levels: one for ages 9 to 11 and one for ages 11 to 14. Think it through, ask for a hint if you're stuck, and read the full solution when you're done. Take as long as you like!</p>
</div></section>
<section class="section tight"><div class="wrap narrow">
  <h2 id="potw-now">This week's problems</h2>
  <div class="cards potw-two" id="potw-week">{first}</div>
  <script type="application/json" id="potw-data">{data}</script>
</div></section>
<section class="section tight"><div class="wrap narrow two-col">
  <div class="card"><h3>How it works</h3><p>Type your answer and press Check. If it's not right yet, have another go: every try teaches you something. You earn stars for solving it, and a badge for your first problem of the week.</p></div>
  <div class="card parents-note"><h3>For parents and teachers</h3><p>These problems are in the style of maths challenges: short to read, but they need thinking, not just a method. They are great for talking through together, or as a weekly starter in class. All problems are written by us.</p></div>
</div></section>
<section class="section tight"><div class="wrap narrow">
  <h2>Earlier problems</h2>
  <ul class="qb-ws-all potw-archive" id="potw-archive">{archive}</ul>
</div></section>
<script src="/static/js/potw.js" defer></script>"""
    meta = {"title": "Maths problem of the week for ages 9 to 14 (free, with solutions)",
            "description": "A free maths puzzle every Monday in two levels, for ages 9 to 11 and 11 to 14. Hints, full worked solutions and stars for solving it. Great for curious children and as a weekly class starter.",
            "body_class": "potw-page"}
    return ("/problem-of-the-week/", meta, body, "potw.py")


def page(p, probs):
    rich = topics.rich
    name, _ = LEVELS[p["level"]]
    other = [q for q in probs if q["week"] == p["week"] and q["level"] != p["level"]][0]
    unit = p.get("unit", "")
    pre = f'<span class="potw-unit">{E(unit)}</span>' if unit == "£" else ""
    post = f'<span class="potw-unit">{E(unit)}</span>' if unit and unit != "£" else ""
    ans = E(json.dumps(p["a"]), quote=True)
    body = f"""
<section class="hero"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › <a href="/problem-of-the-week/">Problem of the week</a> › {E(p["title"])}</p>
  <p class="eyebrow">Problem of the week {p["week"]} · {name}</p>
  <h1>{E(p["title"])}</h1>
</div></section>
<section class="section tight"><div class="wrap narrow">
  <div class="card potw" id="potw" data-slug="{E(p["slug"])}" data-a="{ans}" data-u="{E(unit, quote=True)}">
    <div class="runner-mascot">{mascot()}<p class="bubble">No rush! Have a think, and draw a picture if it helps.</p></div>
    <p class="potw-q">{rich(p["q"])}</p>
    <form class="form potw-form" autocomplete="off">
      <label for="potw-in"><b>Your answer</b></label>
      <p class="potw-row">{pre}<input id="potw-in" inputmode="text" maxlength="20">{post}<button class="btn" type="submit">Check</button></p>
    </form>
    <p class="q-feedback" id="potw-fb" aria-live="polite" hidden></p>
    <details class="card potw-hint"><summary class="hint">💡 I'd like a hint</summary><p>{rich(p["hint"])}</p></details>
    <details class="card potw-sol" id="potw-sol"><summary><b>Show the full solution</b></summary><p>{rich(p["solution"])}</p></details>
    <noscript><p class="note">Checking answers needs JavaScript, but you can still open the hint and the solution.</p></noscript>
  </div>
</div></section>
<section class="section tight no-print"><div class="wrap narrow">
  <h2>Keep going</h2>
  <ul class="qb-ws-all">
    <li><a href="{_url(other)}">The other problem this week: {E(other["title"])} ({LEVELS[other["level"]][0]})</a></li>
    <li><a href="/problem-of-the-week/">This week's problems and all earlier ones</a></li>
    <li><a href="{'/maths/bar-models/' if p['level'] == 'junior' else '/question-bank/'}">{'Word problems and bar models' if p['level'] == 'junior' else 'KS3 Maths question bank'}</a></li>
  </ul>
</div></section>
<script src="/static/js/potw.js" defer></script>"""
    meta = {"title": f"{p['title']}: maths problem of the week ({name.lower()})",
            "description": f"Problem of the week: {p['title']}. A free maths puzzle for {name.lower()}, with a hint, answer check and full worked solution.",
            "body_class": "potw-page"}
    return (_url(p), meta, body, "potw/problems.json")


def pages():
    start, n, probs = load()
    return [hub(start, n, probs)] + [page(p, probs) for p in probs]
