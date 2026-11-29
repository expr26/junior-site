"""/tools/: free maths tools that work on a phone, a tablet or a classroom board (static/js/tools.js).

Protractor, fraction wall, number line, multiplication grid and unit converter. Each has its own page for search,
plus a /tools/ hub. Nothing is saved or sent anywhere. Conversion factors (unit converter) are the exact legal
definitions: 1 inch = 2.54 cm, 1 yard = 0.9144 m, 1 mile = 1760 yards = 1.609344 km, 1 pound = 453.59237 g,
1 ounce = 1/16 pound, 1 stone = 14 pounds, 1 UK pint = 568.26125 ml, 1 UK gallon = 8 pints = 4.54609 litres."""
import html
import json

E = html.escape

TOOLS = [
    {"slug": "protractor", "icon": "📐", "title": "Online protractor",
     "seo": "Free online protractor: measure and draw angles",
     "desc": "A free interactive protractor for children: drag the arm to make any angle from 0° to 180°, see if it is acute, right, obtuse or straight, and practise reading angles.",
     "lede": "Drag the purple arm (or use the slider) to make an angle. Then try the practice: read the angle and type it in.",
     "how": ["Put the centre of the protractor on the point of the angle.",
             "Line up one arm of the angle with the 0 line.",
             "Count up from <b>that</b> 0 to where the other arm crosses. Use the outer numbers if your angle opens from the right, and the inner numbers if it opens from the left.",
             "Check: an acute angle is less than 90°, an obtuse angle is between 90° and 180°."],
     "links": [["Angles and shapes questions", "/question-bank/maths/angles-and-shapes/"], ["Angle Cannon game", "/games/angle-cannon/"]]},
    {"slug": "fraction-wall", "icon": "🧱", "title": "Fraction wall",
     "seo": "Interactive fraction wall: find equivalent fractions",
     "desc": "A free interactive fraction wall from halves to twelfths. Tap a piece to shade a fraction and see every equivalent fraction line up underneath.",
     "lede": "Tap a piece on any row to shade that many pieces. A line drops down the wall and shows every fraction that is the same size.",
     "how": ["Each row is one whole cut into equal pieces.",
             "Tap the 3rd piece on the quarters row to show {3/4}.",
             "Follow the line down: every row where a piece ends exactly on the line gives an equivalent fraction.",
             "Bigger bottom number, smaller pieces: {1/8} is smaller than {1/5}."],
     "links": [["Fractions topic (KS2)", "/maths/fractions/"], ["Pizza Fractions game", "/games/pizza-fractions/"]]},
    {"slug": "number-line", "icon": "📏", "title": "Number line",
     "seo": "Interactive number line: whole numbers, decimals and negatives",
     "desc": "A free interactive number line for children. Choose 0 to 10, 0 to 100, 0 to 1000, decimals or negative numbers, tap to place two points and see the jump between them.",
     "lede": "Pick a number line, then tap it to place a point. Tap again to place a second point and see the jump between them.",
     "how": ["Look at the numbers at each end first. What does each small mark stand for?",
             "Tap once to place a point, and again for a second point.",
             "The jump between two points is the difference: bigger take away smaller.",
             "On the negative line, numbers get <b>smaller</b> as you go left: −7 is less than −2."],
     "links": [["Negative numbers questions", "/question-bank/maths/negative-numbers/"], ["Rounding Rollercoaster game", "/games/rounding-rollercoaster/"]]},
    {"slug": "multiplication-grid", "icon": "✖️", "title": "Multiplication grid",
     "seo": "Interactive multiplication grid 12×12 (times tables square)",
     "desc": "A free interactive 12 × 12 multiplication grid. Tap any square to see the times table fact and its division facts. Hide the answers to test yourself, or show the square numbers.",
     "lede": "Tap any square to light up its row and column and see the fact. Hide the answers to test yourself.",
     "how": ["Find one number along the top and the other down the side. The answer is where the row and column meet.",
             "7 × 8 and 8 × 7 are in mirror places: the grid is symmetrical along the diagonal.",
             "Every times fact gives two division facts: 7 × 8 = 56, so 56 ÷ 8 = 7 and 56 ÷ 7 = 8.",
             "The numbers on the diagonal (1, 4, 9, 16...) are the square numbers."],
     "links": [["Times tables check practice", "/times-tables-check/"], ["Printable times tables chart", "/printables/times-tables-chart/"]]},
    {"slug": "unit-converter", "icon": "⚖️", "title": "Unit converter",
     "seo": "Unit converter for kids: length, mass, capacity, time and temperature",
     "desc": "A free unit converter for school maths: cm, m, km, g, kg, ml, litres, minutes, hours, °C and °F, plus inches, miles, pounds and pints. It shows how to convert, not just the answer.",
     "lede": "Choose what you are measuring, type a number and pick the units. You'll see the answer and how to work it out.",
     "how": ["To go from a bigger unit to a smaller one (km to m), multiply: there are more of the smaller units.",
             "To go from a smaller unit to a bigger one (g to kg), divide.",
             "Learn the key facts: 10 mm = 1 cm, 100 cm = 1 m, 1000 m = 1 km, 1000 g = 1 kg, 1000 ml = 1 l.",
             "Imperial units such as miles and pints are not exact whole numbers of metric units: 1 mile is about 1.6 km."],
     "links": [["Measurement topic (KS2)", "/maths/measurement/"], ["What is...? explainers", "/what-is/"]]},
]


def _cards():
    return "".join(f'<a class="card topic" href="/tools/{t["slug"]}/"><span class="ks2-ic" aria-hidden="true">{t["icon"]}</span>'
                   f'<h3>{E(t["title"])}</h3><p>{E(t["desc"].split(": ")[0].split(". ")[0])}.</p><span class="go">Open →</span></a>'
                   for t in TOOLS)


def hub():
    body = f"""
<section class="hero"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › Maths tools</p>
  <p class="eyebrow">Free · no sign-up</p>
  <h1>Free maths tools</h1>
  <p class="lede">A protractor, a fraction wall, a number line, a multiplication grid and a unit converter. They work on phones, tablets and classroom boards, and nothing you do is saved or sent anywhere.</p>
</div></section>
<section class="section tight"><div class="wrap"><div class="cards three">{_cards()}</div></div></section>"""
    meta = {"title": "Free maths tools for kids: protractor, fraction wall, number line and more",
            "description": "Free interactive maths tools for ages 9 to 14: an online protractor, a fraction wall, a number line, a 12 × 12 multiplication grid and a unit converter. No sign-up, great on a classroom board.",
            "body_class": "tools-page"}
    return ("/tools/", meta, body, "mathtools.py")


def page(t):
    import topics
    how = "".join(f"<li>{topics.rich(x) if '<b>' not in x else x}</li>" for x in t["how"])
    links = "".join(f'<li><a href="{E(h)}">{E(x)}</a></li>' for x, h in t["links"])
    others = "".join(f'<li><a href="/tools/{o["slug"]}/">{o["icon"]} {E(o["title"])}</a></li>' for o in TOOLS if o is not t)
    body = f"""
<section class="hero"><div class="wrap narrow">
  <p class="crumbs"><a href="/">Home</a> › <a href="/tools/">Maths tools</a> › {E(t["title"])}</p>
  <p class="eyebrow">Free maths tool</p>
  <h1>{t["icon"]} {E(t["title"])}</h1>
  <p class="lede">{E(t["lede"])}</p>
</div></section>
<section class="section tight"><div class="wrap narrow">
  <div class="card tool" id="tool" data-tool="{t["slug"]}" aria-live="polite">
    <noscript><p class="note">This tool needs JavaScript switched on.</p></noscript>
  </div>
</div></section>
<section class="section tight"><div class="wrap narrow two-col">
  <div class="card"><h2>How to use it</h2><ol>{how}</ol></div>
  <div class="card"><h2>Keep going</h2><ul>{links}</ul><h3>More tools</h3><ul>{others}</ul></div>
</div></section>
<script src="/static/js/tools.js" defer></script>"""
    meta = {"title": t["seo"], "description": t["desc"], "body_class": "tools-page"}
    return (f"/tools/{t['slug']}/", meta, body, "mathtools.py")


def pages():
    return [hub()] + [page(t) for t in TOOLS]
