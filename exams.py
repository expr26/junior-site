"""Exam-prep hubs: /sats/ (KS2 SATs Maths) and later /11-plus/, /checkpoint/, /ks3-tests/.
Each hub lists its on-screen practice tests (diag/<group>/*.json, run by static/js/diag.js), its printable sheets
(sheets/*.json with the same group) and a short guide for parents with an FAQ.
Facts about the tests are from GOV.UK and the exam boards; anything we are not sure of is not stated."""
import html
import json

import diag
import sheets

E = html.escape


def _faq(items):
    qs = "".join(f'<details class="card faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]},
        ensure_ascii=False).replace("</", "<\\/")
    return (f'<section class="section tight"><div class="wrap narrow"><h2>Questions parents ask</h2><div class="faqs">{qs}</div></div></section>'
            f'<script type="application/ld+json">{ld}</script>')


def hub(url, crumbs, eyebrow, h1, lede, groups, guide, faq, extra=""):
    """groups: [(heading, intro, cards_html)]"""
    cr = "".join(f'<a href="{h}">{E(t)}</a> › ' for t, h in crumbs)
    secs = "".join(f'<h2>{E(h)}</h2><p>{i}</p><div class="cards three">{c}</div>' for h, i, c in groups if c)
    guide_html = "".join(f"<h3>{E(h)}</h3>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in guide)
    return f"""
<section class="hero">
  <div class="wrap narrow">
    <p class="crumbs"><a href="/">Home</a> › {cr}{E(h1)}</p>
    <p class="eyebrow">{E(eyebrow)}</p>
    <h1>{E(h1)}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
<section class="section tight"><div class="wrap">{secs}{extra}</div></section>
<section class="section tight"><div class="wrap narrow"><div class="card parents-note exam-guide">{guide_html}</div></div></section>
{_faq(faq)}"""


def sats():
    body = hub("/sats/", [["Ages 9 to 11", "/ks2/"]], "Year 6 · ages 10 to 11 · free", "KS2 SATs Maths practice",
        "Free practice for the Year 6 Maths SATs: arithmetic tests like Paper 1, reasoning tests like Papers 2 and 3, and a printable arithmetic paper with answers. Marked on screen, every answer explained, and no timer.",
        [("Practice tests on screen", "Arithmetic tests like Paper 1 and reasoning tests like Papers 2 and 3. One question at a time, marked as you go.", diag.cards("sats")),
         ("Print a paper", "36 calculations from easy to hard, with an answer page that shows each method.", sheets.cards("SATs"))],
        [("What are the KS2 SATs?", [
            "The KS2 SATs (national curriculum tests) are taken in May of Year 6 by children in state-funded schools in England. In Maths there are three papers:",
            "<b>Paper 1: arithmetic</b>, 30 minutes, 36 calculations worth 40 marks.<br><b>Papers 2 and 3: reasoning</b>, 40 minutes each, word problems from every part of the Year 6 curriculum.",
            "Results are given as a scaled score from 80 to 120. A score of 100 or more means your child has met the expected standard. There is no pass or fail for the child."]),
         ("How to use this page", [
            "Start with arithmetic test 1. At the end, each area shows Ready, Nearly there or Practise this first, with links to the right practice. Come back a week later and try test 2.",
            "The tests here have no timer. Children do best in timed papers when the methods are secure first; speed follows. Past papers to try nearer the time are published on <a href=\"https://www.gov.uk/government/collections/national-curriculum-assessments-practice-materials\" rel=\"noopener\">GOV.UK</a>."])],
        [("When are the KS2 SATs?", "They are taken in May of Year 6. The exact dates for each year are published by the Standards and Testing Agency on GOV.UK."),
         ("Can my child use a calculator?", "No. Calculators are not allowed in any KS2 Maths paper, so all practice here is without a calculator."),
         ("What is a good scaled score?", "100 or more means your child has met the expected standard. 110 or more is often described as working at greater depth, but schools see the full picture from teacher assessment too."),
         ("Are these the real SATs questions?", "No. They are our own questions in the same style, written to the Year 6 curriculum and checked by hand."),
         ("Does this save my child's results?", "Results stay in this browser only, with no account. You can print them at the end of each test or see them in the report for parents.")])
    meta = {"title": "KS2 SATs Maths practice (Year 6): free tests online with answers",
            "description": "Free KS2 SATs Maths practice for Year 6: arithmetic tests like Paper 1, reasoning tests like Papers 2 and 3, and a printable arithmetic paper. Marked on screen with every answer explained. No timer, no sign-up.",
            "body_class": "exam-hub"}
    return ("/sats/", meta, body, "exams.py")


def pages():
    return [sats()]
