"""/times-tables-check/: practice for the Year 4 Multiplication Tables Check (MTC) in England.

25 multiplication questions from the 2 to 12 times tables, typed on a number pad (static/js/mtc.js).
By default there is NO timer: the child sees right or wrong after each answer and the fact if it was wrong.
A parent can switch on "real check timing" (6 seconds a question, 3 seconds between, no feedback until the end,
like the real check). The setting is kept in localStorage "js-mtc" on this device only. Owner decision 29 Nov 2026:
the timed mode is an exception to the site's no-timers rule, and only a parent turns it on.
Facts about the check (25 questions, 6 seconds, tables 2 to 12, June of Year 4, no pass mark) are from GOV.UK."""
import html
import json

from topics import mascot

E = html.escape

FAQ = [
    ("What is the multiplication tables check?",
     "It is a short online check that every Year 4 child in state-funded schools in England takes in June. "
     "It has 25 multiplication questions from the 2 to 12 times tables, typed on a screen."),
    ("How long does each question get?",
     "In the real check each question has 6 seconds, with a 3-second pause between questions. "
     "The whole check takes less than 5 minutes."),
    ("Is there a pass mark?",
     "No. There is no pass mark. Schools get each child's score so they can see who needs more help with times tables."),
    ("Are division facts in the check?",
     "No. The check only asks multiplication questions, such as 7 × 8. Knowing the division facts still helps, because they come from the same tables."),
    ("Why is there no timer here by default?",
     "Children learn times tables best when they have time to think and fix mistakes. Speed comes from knowing the facts well. "
     "When your child is confident, you can switch on the real check timing in the box for parents."),
    ("Does this send my child's score anywhere?",
     "No. Scores are saved only in this browser on this device. There is no account and nothing is sent to us."),
]


def pages():
    faq = "".join(f'<details class="card faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        ensure_ascii=False).replace("</", "<\\/")
    body = f"""
<section class="hero">
  <div class="wrap narrow">
    <p class="crumbs"><a href="/">Home</a> › <a href="/ks2/">Ages 9 to 11</a> › Times tables check</p>
    <p class="eyebrow">Year 4 · ages 8 to 9 · free</p>
    <h1>Year 4 times tables check practice</h1>
    <p class="lede">25 times tables questions, just like the Year 4 multiplication tables check. Type each answer on the number pad. There's no timer: take your time, and see the right answer whenever you slip.</p>
  </div>
</section>
<section class="section tight">
  <div class="wrap narrow">
    <div class="runner mtc" id="mtc" aria-live="polite">
      <div class="runner-mascot">{mascot()}<p class="bubble">25 times tables questions. No rush! Type the answer and press ✔.</p></div>
      <noscript><p class="note">The practice needs JavaScript switched on. You can also print a <a href="/printables/times-tables-chart/">times tables chart</a>.</p></noscript>
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap narrow">
    <details class="card parents-note mtc-parent" id="mtc-parent">
      <summary><b>For parents: real check timing</b></summary>
      <p>The real check gives 6 seconds for each question, with a 3-second pause in between, and shows no right or wrong until the end. Switch this on only when your child already knows most facts without counting: a timer too early can make children anxious.</p>
      <p><label class="mtc-switch"><input type="checkbox" id="mtc-timed"> Use real check timing (6 seconds a question) on this device</label></p>
      <p class="small">This setting stays in this browser only. Switch it off at any time.</p>
    </details>
  </div>
</section>
<section class="section tight">
  <div class="wrap narrow two-col">
    <div class="card"><h3>Practise the tricky ones</h3>
      <p>At the end you'll see the facts you missed. Practise them with the <a href="/games/times-table-trainer/">Times Table Trainer</a>, the <a href="/maths/times-tables/">Times tables topic</a> or a printable sheet for <a href="/printables/7-times-table/">each table</a>.</p></div>
    <div class="card parents-note"><h3>About the check</h3>
      <p>The multiplication tables check is taken in June of Year 4 in England. There is no pass mark. Read more on <a href="https://www.gov.uk/government/collections/multiplication-tables-check" rel="noopener">GOV.UK</a> and in our guide <a href="/parents/help-with-times-tables/">how to help your child learn their times tables</a>.</p></div>
  </div>
</section>
<section class="section tight"><div class="wrap narrow"><h2>Questions parents ask</h2><div class="faqs">{faq}</div></div></section>
<script type="application/ld+json">{ld}</script>
<script src="/static/js/mtc.js" defer></script>"""
    meta = {"title": "Year 4 times tables check practice (MTC): free, 25 questions",
            "description": "Free practice for the Year 4 multiplication tables check: 25 questions from the 2 to 12 times tables on a number pad, like the real MTC. No timer by default, with optional 6-second timing for parents to switch on.",
            "body_class": "mtc-page"}
    return [("/times-tables-check/", meta, body, "mtc.py")]
