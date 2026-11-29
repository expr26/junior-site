"""/parents/maths-methods/: the written methods children are taught at school in England (Years 3 to 6), explained for parents
with one worked example each. Every example is checked by hand. The children's practice is the KS2 "written-methods" topic."""
import html
import json

E = html.escape

# (id, name, years, what it is, worked example as monospace lines, steps, tip)
METHODS = [
    ("column-addition", "Column addition", "Years 3 to 5",
     "Numbers are written one under the other with the ones lined up. Add the ones first, then the tens, and so on. If a column adds to 10 or more, the ten is 'carried' into the next column.",
     ["   2 4 5 6", " + 1 3 7 8", "     ¹ ¹", " ---------", "   3 8 3 4"],
     ["Ones: 6 + 8 = 14. Write 4, carry 1 ten.", "Tens: 5 + 7 + 1 = 13. Write 3, carry 1 hundred.", "Hundreds: 4 + 3 + 1 = 8.", "Thousands: 2 + 1 = 3. The answer is 3,834."],
     "Children write the carried digit small, under the line or under the next column. Either is fine, as long as they remember to add it."),
    ("column-subtraction", "Column subtraction (exchanging)", "Years 3 to 5",
     "Start with the ones. If the top digit is too small, 'exchange' 1 from the next column to the left: 1 ten becomes 10 ones. Children may call this borrowing, but schools now say exchanging.",
     ["   4 12  9 12", "   5  3  0  2", " − 1  8  4  7", " ------------", "   3  4  5  5"],
     ["Ones: 2 − 7 won't go. There are no tens to exchange, so exchange 1 hundred for 10 tens (3 hundreds become 2), then 1 ten for 10 ones (10 tens become 9). Now 12 − 7 = 5.",
      "Tens: 9 − 4 = 5.", "Hundreds: 2 − 8 won't go, so exchange 1 thousand for 10 hundreds (5 thousands become 4). 12 − 8 = 4.",
      "Thousands: 4 − 1 = 3. The answer is 3,455. Check by adding: 3,455 + 1,847 = 5,302."],
     "Zeros in the top number are the hardest part. Practise with money: changing a £1 coin for ten 10p coins is exchanging."),
    ("number-line", "Counting on with a number line", "Years 2 to 4",
     "For subtracting numbers that are close together, children often count up from the smaller number in friendly jumps. The answer is the total of the jumps.",
     ["203 − 87:", "  87 → 90    (+3)", "  90 → 100   (+10)", " 100 → 203   (+103)", " 3 + 10 + 103 = 116"],
     ["Jump from 87 to the next ten: +3 gets to 90.", "Jump to the next hundred: +10 gets to 100.", "Jump to 203: +103.", "Add the jumps: 3 + 10 + 103 = 116."],
     "This is great for change from shopping: from £3.65 to £5 is 35p and then £1, so £1.35."),
    ("grid-method", "The grid method", "Years 3 to 5",
     "A number is split into tens and ones, each part is multiplied in a grid, and the answers are added. It shows why multiplication works, and leads to the shorter methods later.",
     ["23 × 15:", "   ×  │  20   │  3", "  ────┼───────┼────", "   10 │  200  │  30", "    5 │  100  │  15", "", " 200 + 30 + 100 + 15 = 345"],
     ["Split 23 into 20 and 3, and 15 into 10 and 5.", "Multiply each pair: 20 × 10 = 200, 3 × 10 = 30, 20 × 5 = 100, 3 × 5 = 15.", "Add all four answers: 345."],
     "Check the answer is sensible: 23 × 15 is a bit more than 20 × 15 = 300."),
    ("short-multiplication", "Short multiplication", "Years 4 and 5",
     "Multiplying by a one-digit number in columns. Start with the ones and carry any tens into the next column.",
     ["     2 4 3", "  ×      7", "     ³ ²", "  -------", "   1 7 0 1"],
     ["3 × 7 = 21. Write 1, carry 2.", "4 × 7 = 28, plus 2 = 30. Write 0, carry 3.", "2 × 7 = 14, plus 3 = 17. Write 17. The answer is 1,701."],
     "The most common slip is adding the carried digit before multiplying. Multiply first, then add."),
    ("long-multiplication", "Long multiplication", "Years 5 and 6",
     "Multiplying by a two-digit number. Multiply by the ones digit, then by the tens digit (with a 0 placeholder), then add the two rows.",
     ["       4 6", "   ×   2 3", "   -------", "     1 3 8   (46 × 3)", "   + 9 2 0   (46 × 20)", "   -------", "   1 0 5 8"],
     ["46 × 3 = 138.", "46 × 20: write a 0 in the ones column first, then 46 × 2 = 92, giving 920.", "Add: 138 + 920 = 1,058."],
     "Forgetting the 0 placeholder in the second row is the classic mistake. Ask: are we multiplying by 2 or by 20?"),
    ("chunking", "Chunking", "Years 4 and 5",
     "Dividing by taking away easy 'chunks' (like 10 lots of the divisor) until nothing is left, then adding up how many lots were taken.",
     ["156 ÷ 12:", "   156", " − 120   (10 × 12)", "    36", " −  36   ( 3 × 12)", "     0", " 10 + 3 = 13"],
     ["Take away 10 lots of 12 (120): 36 is left.", "Take away 3 lots of 12 (36): nothing is left.", "Add the lots: 10 + 3 = 13."],
     "Writing a short list first (1 × 12, 2 × 12, 5 × 12, 10 × 12) makes chunking much easier."),
    ("short-division", "Short division (the 'bus stop')", "Years 5 and 6",
     "Dividing by a one-digit number. Work from the left: divide each digit, and carry any remainder into the next digit.",
     ["     1  2  3", "   ┌─────────", " 6 │ 7 ¹3 ¹8"],
     ["7 ÷ 6 = 1 remainder 1. Write 1 on top, carry the 1 to make 13.", "13 ÷ 6 = 2 remainder 1. Write 2, carry the 1 to make 18.", "18 ÷ 6 = 3. The answer is 123. Check: 123 × 6 = 738."],
     "Knowing the times tables well makes short division much quicker. It always starts from the left, unlike the other methods."),
    ("long-division", "Long division", "Year 6",
     "Dividing by a two-digit number. Each step is divide, multiply, subtract, bring down, until all the digits are used.",
     ["          1  5  4", "     ┌────────────", "  32 │ 4  9  2  8", "     − 3  2", "     ───────", "       1  7  2", "     − 1  6  0", "     ──────────", "          1  2  8", "        − 1  2  8", "        ─────────", "                0"],
     ["49 ÷ 32 = 1. 1 × 32 = 32, and 49 − 32 = 17. Bring down the 2: 172.", "172 ÷ 32 = 5. 5 × 32 = 160, and 172 − 160 = 12. Bring down the 8: 128.",
      "128 ÷ 32 = 4. 4 × 32 = 128, nothing left. The answer is 154."],
     "Writing the first few multiples of 32 at the side (32, 64, 96, 128, 160...) takes the guesswork out of each step."),
]


def pages():
    toc = "".join(f'<li><a href="#{m[0]}">{E(m[1])}</a> <span class="small">({E(m[2])})</span></li>' for m in METHODS)
    blocks = []
    for mid, name, years, what, ex, steps, tip in METHODS:
        blocks.append(f"""<section class="card mth" id="{mid}">
  <h2>{E(name)} <small class="tag">{E(years)}</small></h2>
  <p>{E(what)}</p>
  <pre class="mth-ex" aria-label="Worked example">{E(chr(10).join(ex))}</pre>
  <ol>{"".join(f"<li>{E(s)}</li>" for s in steps)}</ol>
  <p class="small"><b>Tip:</b> {E(tip)}</p>
</section>""")
    faq = [("Why doesn't my child do maths the way I learned it?",
            "Schools in England teach the same written methods most parents know (column addition, column subtraction, short and long multiplication and division), but children meet them later, after methods such as the grid method and number lines that show why they work. Your way is not wrong, but using the school's words and layout avoids confusion."),
           ("Which method should my child use?",
            "By the end of Year 6 children are expected to use the formal written methods: column addition and subtraction, short and long multiplication, and short and long division. Before that, let them use the method their teacher is using. Mental methods are still best for easy calculations."),
           ("What is 'exchanging'?", "It is what many parents call borrowing or carrying: swapping 1 ten for 10 ones, or 1 hundred for 10 tens, so that a column can be subtracted.")]
    faq_html = "".join(f'<details class="card faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq)
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False).replace("</", "<\\/")
    body = f"""
<section class="hero"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › <a href="/parents/">For parents</a> › School maths methods</p>
  <p class="eyebrow">For parents · Years 3 to 6</p>
  <h1>School maths methods explained for parents</h1>
  <p class="lede">Column addition, exchanging, the grid method, chunking, the bus stop and long division: what each method is, a worked example, and the mistakes to look out for. Helping with homework is easier when you use the same steps as your child's teacher.</p>
</div></section>
<section class="section tight"><div class="wrap narrow">
  <div class="card"><h2>Jump to a method</h2><ul class="mth-toc">{toc}</ul></div>
  {"".join(blocks)}
  <div class="card parents-note"><h2>Practise together</h2><p>Your child can practise every one of these with hints and worked answers in our <a href="/maths/written-methods/">written methods topic</a>, or on paper with a <a href="/printables/">printable worksheet</a>. For times tables, try the <a href="/tools/multiplication-grid/">multiplication grid</a>.</p></div>
  <h2>Questions parents ask</h2><div class="faqs">{faq_html}</div>
</div></section>
<script type="application/ld+json">{ld}</script>"""
    meta = {"title": "School maths methods explained for parents: column, grid, chunking, bus stop",
            "description": "How children are taught to add, subtract, multiply and divide in UK primary schools, explained for parents: column methods and exchanging, the grid method, short and long multiplication, chunking, short division (bus stop) and long division, with worked examples.",
            "body_class": "parents"}
    return [("/parents/maths-methods/", meta, body, "methods.py")]
