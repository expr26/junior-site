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


# ---------- tests made from the KS3 question bank (already checked by hand) ----------
QB = None


def _qb():
    global QB
    if QB is None:
        from pathlib import Path
        here = Path(__file__).resolve().parent
        subjects = json.loads((here / "qbank" / "subjects.json").read_text(encoding="utf-8"))["subjects"]
        QB = {}
        for sub in subjects:
            for t in sub["topics"]:
                f = here / "qbank" / sub["slug"] / f"{t['slug']}.json"
                if f.exists():
                    QB[(sub["slug"], t["slug"])] = (sub, t, json.loads(f.read_text(encoding="utf-8")))
    return QB


def compose(slug, url, title, crumbs, crumb, plan, levels, per, seed, **extra):
    """plan: [(subject, topic)], `per` questions from each at the given levels. Same picks on every build."""
    import random
    rng = random.Random(seed)
    qs, areas = [], {}
    for sub, top in plan:
        s, t, data = _qb()[(sub, top)]
        pool = [q for q in data["questions"] if q["level"] in levels]
        for q in rng.sample(pool, min(per, len(pool))):
            item = {k: q[k] for k in ("type", "q", "answer", "explain", "options", "unit", "fig") if k in q}
            item["area"] = top
            qs.append(item)
        links = [[t["title"] + " questions", f"/question-bank/{sub}/{top}/"]]
        if sub in ("maths", "physics"):
            links.append(["Watch the video", f"/videos/{sub}/{top}/"])
        areas[top] = {"name": t["title"] if sub == "maths" else f'{s["title"]}: {t["title"]}', "icon": t.get("icon", "📘"), "links": links}
    d = {"slug": slug, "url": url, "title": title, "crumbs": crumbs, "crumb": crumb, "areas": areas, "questions": qs}
    d.update(extra)
    return d


MATHS_Y = {
    7: ["place-value-and-rounding", "negative-numbers", "fractions-decimals-percentages", "factors-primes-and-powers",
        "expressions-and-substitution", "angles-and-shapes", "perimeter-area-and-volume", "statistics"],
    8: ["fractions-decimals-percentages", "expressions-and-substitution", "equations", "sequences",
        "coordinates-and-graphs", "ratio-and-proportion", "perimeter-area-and-volume", "probability"],
    9: ["equations", "sequences", "coordinates-and-graphs", "ratio-and-proportion",
        "angles-and-shapes", "transformations", "probability", "statistics"],
}
SCI_Y = {
    7: [("physics", "forces"), ("physics", "particles-and-density"), ("physics", "energy-stores-and-transfers"), ("chemistry", "atoms-elements-compounds"),
        ("chemistry", "mixtures-and-separating"), ("biology", "cells"), ("biology", "body-systems"), ("physics", "sound")],
    8: [("physics", "speed-and-motion"), ("physics", "light"), ("physics", "circuits"), ("chemistry", "acids-and-alkalis"),
        ("chemistry", "chemical-reactions"), ("biology", "nutrition-and-digestion"), ("biology", "ecosystems"), ("physics", "space")],
    9: [("physics", "pressure-and-moments"), ("physics", "energy-bills-and-power"), ("physics", "magnets-and-electromagnets"), ("physics", "static-electricity"),
        ("chemistry", "chemical-reactions"), ("chemistry", "atoms-elements-compounds"), ("biology", "ecosystems"), ("biology", "body-systems")],
}
KS3_ABOUT = ["For parents", "Key Stage 3 is one programme for Years 7 to 9 and each school chooses the order, so your child may not have met every topic yet: the “I haven't learned this yet” button is there for that.",
             "The questions come from our KS3 question bank. At the end, each topic shows Ready, Nearly there or Practise this first, with a link to its questions and video."]


def ks3_tests():
    out = []
    crumbs = [["KS3 end-of-year tests", "/ks3-tests/"]]
    for y in (7, 8, 9):
        lv = {7: (1, 2), 8: (2,), 9: (2, 3)}[y]
        out.append(compose(f"ks3-maths-year-{y}", f"/ks3-tests/year-{y}-maths/", f"Year {y} Maths end-of-year practice test", crumbs, f"Year {y} Maths",
                           [("maths", t) for t in MATHS_Y[y]], lv, 3, f"m{y}", icon="📐", tag=f"Year {y} · 24 questions",
                           seo_title=f"Year {y} Maths end-of-year test: free online practice with answers (KS3)",
                           description=f"Free Year {y} Maths end-of-year practice test (KS3): 24 questions across 8 topics, marked on screen with worked answers. No timer, no sign-up.",
                           card=f"24 questions on {len(MATHS_Y[y])} topics that Year {y} usually covers.",
                           intro=f"24 questions on the Maths most schools cover by the end of Year {y}. Use paper for working out. A calculator is fine where you'd normally use one.",
                           bubble="24 questions, 3 from each topic. No timer, and it's fine to skip what you haven't learned yet.", done=f"You're ready for Year {y + 1}!" if y < 9 else "You're ready for GCSE and IGCSE Maths!",
                           about=KS3_ABOUT))
        out.append(compose(f"ks3-science-year-{y}", f"/ks3-tests/year-{y}-science/", f"Year {y} Science end-of-year practice test", crumbs, f"Year {y} Science",
                           SCI_Y[y], lv, 3, f"s{y}", icon="🔬", tag=f"Year {y} · 24 questions",
                           seo_title=f"Year {y} Science end-of-year test: free online practice with answers (KS3)",
                           description=f"Free Year {y} Science end-of-year practice test (KS3): 24 Physics, Chemistry and Biology questions, marked on screen with worked answers. No timer, no sign-up.",
                           card="Physics, Chemistry and Biology: 3 questions from each of 8 topics.",
                           intro=f"24 Physics, Chemistry and Biology questions on topics many schools cover in Year {y}.",
                           bubble="24 Science questions, 3 from each topic. No timer!", done="Brilliant Science!", about=KS3_ABOUT))
    return out


CP_ABOUT = ["For parents", "Cambridge Lower Secondary Checkpoint tests are taken at the end of Lower Secondary (Stage 9, around age 14) in many international schools. The Cambridge Lower Secondary curriculum covers very similar Maths and Science to KS3 in England.",
            "This is our own practice built from the KS3 question bank, not an official Cambridge paper. Use it to find gaps; past papers come from your child's school."]


def checkpoint_tests():
    crumbs = [["Checkpoint practice", "/checkpoint/"]]
    allm = [t for t in MATHS_Y[7] + MATHS_Y[8] + MATHS_Y[9]]
    allm = list(dict.fromkeys(allm))
    sci = list(dict.fromkeys(SCI_Y[7] + SCI_Y[8] + SCI_Y[9]))
    out = []
    for k in (1, 2):
        out.append(compose(f"checkpoint-maths-{k}", f"/checkpoint/maths-practice-{k}/", f"Checkpoint Maths practice {k}", crumbs, f"Maths practice {k}",
                           [("maths", t) for t in allm], (2, 3), 2, f"cpm{k}", icon="📐", tag="Stage 9 · 28 questions",
                           seo_title=f"Cambridge Lower Secondary Checkpoint Maths practice {k} (Stage 9): free online",
                           description=f"Free Cambridge Lower Secondary Checkpoint style Maths practice {k} for Stage 9: 28 questions across number, algebra, geometry, ratio, probability and statistics, with worked answers.",
                           card="Number, algebra, geometry, ratio, probability and statistics.",
                           intro="28 questions across the whole Lower Secondary Maths curriculum, at Stage 8 and 9 level.",
                           bubble="28 questions from every part of Lower Secondary Maths. No timer!", done="You're ready for Checkpoint Maths!", about=CP_ABOUT))
        out.append(compose(f"checkpoint-science-{k}", f"/checkpoint/science-practice-{k}/", f"Checkpoint Science practice {k}", crumbs, f"Science practice {k}",
                           sci, (2, 3), 1, f"cps{k}", icon="🔬", tag="Stage 9 · 20 questions",
                           seo_title=f"Cambridge Lower Secondary Checkpoint Science practice {k} (Stage 9): free online",
                           description=f"Free Cambridge Lower Secondary Checkpoint style Science practice {k} for Stage 9: Physics, Chemistry and Biology questions with worked answers.",
                           card="Physics, Chemistry and Biology across Lower Secondary.",
                           intro="Physics, Chemistry and Biology questions across Lower Secondary Science, at Stage 8 and 9 level.",
                           bubble="Science questions from every part of Lower Secondary. No timer!", done="You're ready for Checkpoint Science!", about=CP_ABOUT))
    return out


def _cards(tests, words):
    return "".join(
        f'<a class="card topic" href="{d["url"]}"><span class="ks2-ic" aria-hidden="true">{d["icon"]}</span><span class="tag">{E(d["tag"])}</span>'
        f'<h3>{E(d["title"])}</h3><p>{E(d["card"])}</p><span class="go">Start →</span></a>' for d in tests if words in d["slug"])


def ks3_hub(tests):
    body = hub("/ks3-tests/", [], "KS3 · Years 7 to 9 · free", "KS3 end-of-year practice tests",
        "Free end-of-year practice tests in Maths and Science for Years 7, 8 and 9. 24 questions each, marked on screen with worked answers, and a clear list of what to practise next.",
        [("Maths", "3 questions from each of 8 topics.", _cards(tests, "maths")), ("Science", "Physics, Chemistry and Biology.", _cards(tests, "science"))],
        [("About these tests", ["Most secondary schools set end-of-year exams in Years 7, 8 and 9. KS3 is one programme and each school chooses the order of topics, so our tests use the topics many schools cover in each year.",
                                "Every question comes from our KS3 question bank, so after the test your child can practise any topic with hints and worked answers."])],
        [("When are end-of-year exams in KS3?", "Most schools hold them in May, June or early July. Your child's school will say which topics are in each exam."),
         ("Can my child use a calculator?", "Some school papers allow one and some don't. Our tests are written so most questions can be done without one."),
         ("What comes after Year 9?", "GCSE or IGCSE courses. For IGCSE, IAL and IB Physics and Maths, see our sister site ExaminerPrep.")])
    meta = {"title": "KS3 end-of-year tests: free Year 7, 8 and 9 Maths and Science practice",
            "description": "Free KS3 end-of-year practice tests for Year 7, Year 8 and Year 9 in Maths and Science: 24 questions each, marked on screen with worked answers. No timer, no sign-up.", "body_class": "exam-hub"}
    return ("/ks3-tests/", meta, body, "exams.py")


def cp_hub(tests):
    body = hub("/checkpoint/", [], "Cambridge Lower Secondary · Stage 9 · free", "Checkpoint Maths and Science practice",
        "Free practice for Cambridge Lower Secondary Checkpoint Maths and Science: questions across the whole Lower Secondary curriculum, marked on screen with worked answers.",
        [("Maths", "Number, algebra, geometry and measures, statistics and probability.", _cards(tests, "maths")), ("Science", "Biology, Chemistry and Physics.", _cards(tests, "science"))],
        [("What is Checkpoint?", ["Cambridge Lower Secondary Checkpoint tests are taken by many international schools at the end of Stage 9 (around age 14), in English, Maths and Science. Schools receive a report on each learner's strengths and weaknesses.",
                                  "This is our own practice built from our KS3 question bank, which covers very similar content. It is not an official Cambridge paper."]),
         ("After Checkpoint", ["Most learners go on to IGCSE. Our sister site <a href=\"https://examinerprep.com/\">ExaminerPrep</a> has IGCSE, IAL and IB Physics and Maths practice and one-to-one lessons."])],
        [("When are Checkpoint tests taken?", "Schools enter learners in April/May or October, depending on the school. Ask your child's school for the dates."),
         ("Are these official Cambridge questions?", "No. They are our own questions, in the style of Lower Secondary Maths and Science."),
         ("Can my child use a calculator?", "Checkpoint Maths has one paper without a calculator and one with. Most of our questions can be done without one.")])
    meta = {"title": "Cambridge Checkpoint Maths and Science practice (Stage 9): free online",
            "description": "Free Cambridge Lower Secondary Checkpoint style practice for Stage 9 Maths and Science: questions across the whole curriculum, marked on screen with worked answers. No sign-up.", "body_class": "exam-hub"}
    return ("/checkpoint/", meta, body, "exams.py")


def pages():
    k3, cp = ks3_tests(), checkpoint_tests()
    return [sats(), eleven(), ks3_hub(k3), cp_hub(cp)] + [diag.render(d, "exams.py") for d in k3 + cp]
