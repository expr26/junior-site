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


def eleven():
    body = hub("/11-plus/", [["Ages 9 to 11", "/ks2/"]], "Years 5 and 6 · ages 9 to 11 · free", "11+ Maths and non-verbal reasoning practice",
        "Free practice for the 11+: Maths tests with harder problem solving, and non-verbal reasoning picture puzzles (series, odd one out, reflections, rotations and analogies). Marked on screen, every answer explained, and no timer.",
        [("Maths", "20 questions per test across the whole KS2 curriculum, with more problem solving than the SATs.", "".join('<a class="card topic"' + c for c in diag.cards("11-plus").split('<a class="card topic"')[1:] if "maths-test" in c)),
         ("Non-verbal reasoning", "Picture puzzles: look for one rule at a time (shape, shading, dots, turning, mirror images).", "".join('<a class="card topic"' + c for c in diag.cards("11-plus").split('<a class="card topic"')[1:] if "non-verbal" in c))],
        [("What is the 11+?", [
            "The 11+ is an entrance test for grammar schools in some parts of England, and for many independent schools. Most grammar school tests are taken in September of Year 6, and families usually register in the spring or summer of Year 5.",
            "The subjects depend on the school or area. They can include <b>Maths</b>, <b>English</b>, <b>verbal reasoning</b> (puzzles with words) and <b>non-verbal reasoning</b> (puzzles with shapes). Check the format with your local authority or the schools you are applying to."]),
         ("How to use this page", [
            "Start with Maths test 1 and NVR test 1. The results show which areas are ready and link to practice for the rest. A little practice often, over months, works far better than cramming.",
            "Real 11+ papers are timed. We leave the timer out so children can learn the methods and the puzzle types first; speed follows."])],
        [("When is the 11+ taken?", "Most grammar school tests are in September of Year 6, with registration in Year 5. Independent school tests are often later in Year 6. Dates vary by area and school."),
         ("What is non-verbal reasoning?", "Puzzles with shapes and patterns instead of words or numbers: what comes next, odd one out, reflections, rotations, analogies and codes. It tests spotting rules, not school knowledge."),
         ("Is 11+ Maths harder than the SATs?", "It covers the same KS2 topics, but often with harder multi-step problems, and it is taken earlier, at the start of Year 6."),
         ("Do you have English or verbal reasoning practice?", "Not yet. This site covers Maths and Science, so the 11+ practice here is Maths and non-verbal reasoning."),
         ("Are these real 11+ questions?", "No. They are our own questions in the style of common 11+ tests, checked by hand.")])
    meta = {"title": "11+ Maths and non-verbal reasoning practice: free tests with answers",
            "description": "Free 11+ practice for Years 5 and 6: Maths tests with problem solving, and non-verbal reasoning picture puzzles (series, odd one out, reflections, rotations, analogies). Marked on screen with explanations. No timer, no sign-up.",
            "body_class": "exam-hub"}
    return ("/11-plus/", meta, body, "exams.py")


def pages():
    return [sats(), eleven()]
