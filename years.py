"""One page per school year, /year-4/ to /year-9/: what children learn that year (from parents/curriculum.json for
Years 4 to 6, and the KS3 question bank topics for Years 7 to 9), the best places on this site to start, printables,
and a short FAQ for parents. Parents search by year ("Year 5 maths"), so these pages are the front door for them.
KS3 is one programme for Years 7 to 9 and schools choose the order, so the KS3 pages say so and list every topic."""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = html.escape

# Featured "start here" cards per year: (icon, title, text, href)
START = {
    4: [("🧮", "Times tables check practice", "25 questions like the June check, on a number pad. No timer unless a parent switches it on.", "/times-tables-check/"),
        ("✖️", "Times tables", "Every table to 12 × 12, with pictures, patterns and hints.", "/maths/times-tables/"),
        ("🏛️", "Roman numerals", "Read and write Roman numerals to 100.", "/maths/roman-numerals/"),
        ("🔊", "Sound", "Vibrations, pitch and volume: Year 4 Science.", "/science/sound-and-hearing/")],
    5: [("🔢", "Place value", "Numbers to a million, rounding and negative numbers.", "/maths/place-value/"),
        ("🍕", "Fractions", "Equivalent fractions, mixed numbers, adding and subtracting.", "/maths/fractions/"),
        ("💯", "Decimals and percentages", "Three decimal places and first percentages.", "/maths/decimals-and-percentages/"),
        ("🪐", "Earth and space", "Planets, day and night, and the Moon: Year 5 Science.", "/science/earth-and-space/")],
    6: [("📝", "KS2 SATs Maths practice", "Arithmetic and reasoning tests like the real papers, marked as you go.", "/sats/"),
        ("🧭", "Ready for Year 7?", "A 24-question check of the Maths secondary schools build on.", "/ready-for-year-7/"),
        ("✏️", "Written methods", "Long multiplication, long division and the order of operations.", "/maths/written-methods/"),
        ("🦒", "Evolution and inheritance", "Adaptation, fossils and Darwin: Year 6 Science.", "/science/evolution-and-inheritance/")],
    7: [("🧭", "Ready for Year 7?", "Check the Year 6 Maths that Year 7 builds on.", "/ready-for-year-7/"),
        ("❓", "KS3 Maths questions", "Practice by topic with hints and worked answers.", "/question-bank/maths/"),
        ("🎬", "Theory videos", "Short animated lessons for every KS3 Maths and Physics topic.", "/videos/"),
        ("📝", "Year 7 end-of-year tests", "Maths and Science practice tests with worked answers.", "/ks3-tests/")],
    8: [("❓", "KS3 Maths questions", "Equations, ratio, probability and more, by topic.", "/question-bank/maths/"),
        ("⚡", "KS3 Physics questions", "Forces, energy, electricity, waves and space.", "/question-bank/physics/"),
        ("⚗️", "KS3 Chemistry questions", "Atoms, reactions, acids and alkalis.", "/question-bank/chemistry/"),
        ("📝", "Year 8 end-of-year tests", "Maths and Science practice tests with worked answers.", "/ks3-tests/")],
    9: [("❓", "KS3 Maths questions", "Level 3 Challenge questions stretch towards GCSE and IGCSE.", "/question-bank/maths/"),
        ("📝", "Year 9 tests and Checkpoint", "End-of-year tests, and Cambridge Checkpoint practice for international schools.", "/checkpoint/"),
        ("🛠️", "Worksheet maker", "Mix topics and levels into a printable revision sheet.", "/worksheets/"),
        ("🎓", "Next: IGCSE and IB", "Starting GCSE, IGCSE or IB next year? See ExaminerPrep for ages 15 and up.", "https://examinerprep.com/")],
}
AGE = {4: "ages 8 to 9", 5: "ages 9 to 10", 6: "ages 10 to 11", 7: "ages 11 to 12", 8: "ages 12 to 13", 9: "ages 13 to 14"}
INTRO = {
    4: "Year 4 is the times tables year: by June children are expected to know every table up to 12 × 12. They also meet decimals, more fractions and the first column methods.",
    5: "In Year 5 numbers get big (up to a million) and fractions, decimals and percentages start to link up. In Science children study materials, Earth and space, and forces.",
    6: "Year 6 brings the KS2 SATs in May and the move to secondary school. The Maths covers long multiplication and division, all four operations with fractions, ratio and early algebra.",
    7: "Year 7 is the first year of Key Stage 3. Most schools start by making number skills secure (fractions, negative numbers, powers) and then begin algebra.",
    8: "Year 8 builds on Year 7: more algebra and equations, ratio and proportion, area and volume, probability, and a lot more Science content in Physics, Chemistry and Biology.",
    9: "Year 9 is the last year of Key Stage 3. Many schools start GCSE or IGCSE content during the year, so secure KS3 Maths and Science make the next step much easier.",
}
FAQ = {
    4: [("What Maths should a Year 4 child know?", "By the end of Year 4 children should know all multiplication facts to 12 × 12, add and subtract 4-digit numbers, find equivalent fractions, use tenths and hundredths, and tell the time on 12-hour and 24-hour clocks."),
        ("What is the Year 4 multiplication tables check?", "A short online check in June with 25 multiplication questions from the 2 to 12 times tables. There is no pass mark. You can practise with our free times tables check.")],
    5: [("What Maths should a Year 5 child know?", "Year 5 covers numbers up to 1,000,000, multiplying up to 4 digits by 2 digits, short division, fractions and mixed numbers, decimals to three places, first percentages, converting units and angles in degrees."),
        ("Are there tests in Year 5?", "There are no national tests in Year 5 in England, but schools use their own assessments. Some families start 11+ preparation in Year 5.")],
    6: [("When are the Year 6 SATs?", "The KS2 SATs are taken in May of Year 6. In Maths there is an arithmetic paper and two reasoning papers."),
        ("How can I help my child get ready for secondary school Maths?", "Secure times tables, fractions and the written methods help most. Our free Ready for Year 7? check shows where your child is confident and where to practise.")],
    7: [("What Maths is taught in Year 7?", "Key Stage 3 is one programme for Years 7 to 9, and each school chooses the order. Year 7 usually includes place value, negative numbers, fractions, decimals and percentages, factors and primes, and first algebra."),
        ("What Science is taught in Year 7?", "Schools choose their own order, but Year 7 often starts with particles, cells, forces, energy and simple chemical reactions.")],
    8: [("What Maths is taught in Year 8?", "Year 8 usually builds algebra (expressions, equations, sequences), ratio and proportion, area and volume, angles, probability and statistics. Schools choose the exact order."),
        ("How can my child catch up in Year 8?", "Find the gaps first: try a quick quiz in each question bank topic, then use the hints and worked answers on the topics marked as tricky.")],
    9: [("What happens in Year 9?", "Year 9 finishes Key Stage 3. Many schools start GCSE or IGCSE courses in Year 9 or Year 10, and students choose their options for Year 10."),
        ("Where can my child go after KS3?", "For GCSE, IGCSE, IAL and IB Physics and Maths, our sister site ExaminerPrep has past-paper practice and one-to-one lessons for ages 15 and up.")],
}


def _cards(items):
    return "".join(
        f'<a class="card topic" href="{E(h, quote=True)}"><span class="ks2-ic" aria-hidden="true">{i}</span><h3>{E(t)}</h3><p>{E(x)}</p><span class="go">Open →</span></a>'
        for i, t, x, h in items)


def _list(rows):
    return "<ul class='cm-list'>" + "".join(
        f'<li>{E(t)}' + (f' <a href="{E(u, quote=True)}" class="cm-go">Practise →</a>' if u else "") + "</li>" for t, u in rows) + "</ul>"


def _faq(items):
    qs = "".join(f'<details class="card faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]},
        ensure_ascii=False).replace("</", "<\\/")
    return (f'<section class="section tight"><div class="wrap narrow"><h2>Questions parents ask</h2><div class="faqs">{qs}</div></div></section>'
            f'<script type="application/ld+json">{ld}</script>')


def nav(current=None):
    return '<p class="yr-nav">' + " ".join(
        f'<a href="/year-{y}/"{" aria-current=\"page\" class=\"on\"" if y == current else ""}>Year {y}</a>' for y in range(4, 10)) + "</p>"


def pages():
    cur = json.loads((HERE / "parents" / "curriculum.json").read_text(encoding="utf-8"))
    stage = {s["id"]: s for s in cur["stages"]}
    subjects = json.loads((HERE / "qbank" / "subjects.json").read_text(encoding="utf-8"))["subjects"]
    out = []
    for y in range(4, 10):
        if y <= 6:
            st = stage[f"y{y}"]
            maths, science = st["maths"], st["science"]
            note = "This follows the National Curriculum for England. It also fits the IB Primary Years Programme in the same age group."
            key = "KS2"
        else:
            maths = [[f'{t["title"]} ({t.get("ks3", "")})', f'/question-bank/maths/{t["slug"]}/'] for s in subjects if s["slug"] == "maths" for t in s["topics"]]
            science = [[f'{s["title"]}: {t["title"]}', f'/question-bank/{s["slug"]}/{t["slug"]}/'] for s in subjects if s["slug"] != "maths" for t in s["topics"]]
            note = "Key Stage 3 is one programme for Years 7 to 9, and each school chooses the order, so this list is the same for all three years. Every topic has practice questions, and Maths and Physics topics have a short video."
            key = "KS3"
        groups = []
        if y <= 6:
            groups.append(('<a href="/printables/">Printable worksheets with answers</a>, a <a href="/printables/times-tables-chart/">times tables chart</a> and <a href="/printables/christmas-maths-worksheet-year-' + ("3-4" if y == 4 else "5-6") + '/">Christmas maths</a>.'))
        else:
            groups.append('Make a printable revision sheet in the <a href="/worksheets/">worksheet maker</a>, or see the <a href="/printables/christmas-maths-worksheet-ks3/">KS3 Christmas maths worksheet</a>.')
        body = f"""
<section class="hero">
  <div class="wrap narrow">
    <p class="crumbs"><a href="/">Home</a> › <a href="/parents/curriculum/">What they learn</a> › Year {y}</p>
    <p class="eyebrow">{key} · {AGE[y]} · free</p>
    <h1>Year {y} Maths and Science</h1>
    <p class="lede">{E(INTRO[y])}</p>
    {nav(y)}
  </div>
</section>
<section class="section tight"><div class="wrap">
  <h2>Start here</h2>
  <div class="cards three">{_cards(START[y])}</div>
</div></section>
<section class="section tight"><div class="wrap">
  <section class="card cm-stage">
    <h2>What Year {y} learn <small>{AGE[y]}</small></h2>
    <div class="cm-cols"><div><h3><span class="tag">Maths</span></h3>{_list(maths)}</div>
    <div><h3><span class="tag sci">Science</span></h3>{_list(science)}</div></div>
  </section>
  <p class="small">{E(note)}</p>
  <p>{groups[0]}</p>
</div></section>
{_faq(FAQ[y])}"""
        meta = {"title": f"Year {y} Maths and Science: free practice and what they learn ({AGE[y]})",
                "description": f"Free Year {y} Maths and Science practice ({AGE[y]}, {key}): what children learn this year in plain English, with games, questions, hints and printables for every topic. No sign-up.",
                "body_class": "parents year-page"}
        out.append((f"/year-{y}/", meta, body, "years.py"))
    return out
