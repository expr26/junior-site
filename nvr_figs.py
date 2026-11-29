"""Pictures for non-verbal reasoning (11+ practice), drawn as inline SVG at build time. Registered into topics.EXTRA_FIGS.

  nvr  {"q": [cell, cell, "?"], "opts": [cell, ...]}
       A row of question cells (a cell may also be the text "→", "?" or "|"), then a row of answer cells labelled A, B, C...
       Without "q", only the labelled row is drawn (for "which is the odd one out?").
       Optional "mirror": true draws a dashed vertical mirror line to the right of the last question cell.

A cell is {"s": shape, "rot": degrees clockwise, "flip": true/false (mirror image), "fill": "none"|"black"|"grey", "dots": n}.
Shapes: "tri", "square", "pent", "hex", "circle" (regular), "arrow" (points up at rot 0), "flag" (no symmetry at all,
so every turn and every mirror image looks different: use it for rotation and reflection questions).
Every answer is worked out by the generator that writes the questions, never by hand-drawing."""
import html
import math

INK = "#1E1B3A"
FILL = {"none": "#fff", "black": INK, "grey": "#9a95b8"}


def _reg(n, r=24):
    return " ".join(f"{r * math.sin(2 * math.pi * k / n):.1f},{-r * math.cos(2 * math.pi * k / n):.1f}" for k in range(n))


SHAPES = {
    "tri": lambda f: f'<polygon points="{_reg(3, 27)}" {f}/>',
    "square": lambda f: f'<polygon points="{_reg(4, 27)}" transform="rotate(45)" {f}/>',
    "pent": lambda f: f'<polygon points="{_reg(5, 25)}" {f}/>',
    "hex": lambda f: f'<polygon points="{_reg(6, 25)}" {f}/>',
    "circle": lambda f: f'<circle r="23" {f}/>',
    "arrow": lambda f: f'<polygon points="0,-27 17,-6 7,-6 7,25 -7,25 -7,-6 -17,-6" {f}/>',
    "flag": lambda f: f'<polygon points="-16,-27 22,-15 -8,-3 -8,27 -16,27" {f}/>',
}


def _cell(c, x, y, label=None):
    out = f'<rect x="{x}" y="{y}" width="76" height="76" rx="10" fill="#fff" stroke="#d8d3ee" stroke-width="2"/>'
    if isinstance(c, str):
        size = 30 if c == "?" else 26
        out += f'<text x="{x + 38}" y="{y + 48}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{INK}">{html.escape(c)}</text>'
    else:
        f = f'fill="{FILL[c.get("fill", "none")]}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
        n = c.get("dots", 0)
        cy = y + (32 if n else 38)
        tf = f'translate({x + 38},{cy}) rotate({c.get("rot", 0)}) scale({-0.8 if c.get("flip") else 0.8},0.8)' if n else \
             f'translate({x + 38},{cy}) rotate({c.get("rot", 0)}) scale({-1 if c.get("flip") else 1},1)'
        out += f'<g transform="{tf}">{SHAPES[c["s"]](f)}</g>'
        for k in range(n):
            out += f'<circle cx="{x + 38 + (k - (n - 1) / 2) * 11:.1f}" cy="{y + 66}" r="3.6" fill="{INK}"/>'
    if label:
        out += f'<text x="{x + 38}" y="{y + 98}" text-anchor="middle" font-size="18" font-weight="700" fill="{INK}">{label}</text>'
    return out


def nvr(opts, q=None, mirror=False, **_):
    gap, w = 86, 76
    rows = []
    width = max(len(q or []), len(opts)) * gap
    yq = 0
    if q:
        inner = "".join(_cell(c, k * gap, 0) if not (isinstance(c, str) and c in "→|") else
                        f'<text x="{k * gap + 38}" y="48" text-anchor="middle" font-size="30" font-weight="700" fill="{INK}">{html.escape(c)}</text>'
                        for k, c in enumerate(q))
        if mirror:
            mx = len(q) * gap - 5
            inner += f'<line x1="{mx}" y1="-6" x2="{mx}" y2="82" stroke="#e0457b" stroke-width="3" stroke-dasharray="6 5"/>'
            width = max(width, mx + 10)
        rows.append(inner)
        yq = 100
    rows.append("".join(_cell(c, k * gap, yq, "ABCDE"[k]) for k, c in enumerate(opts)))
    h = yq + 104
    svg = (f'<svg class="fig nvrfig" viewBox="-4 -8 {width + 8} {h + 10}" width="{width + 8}" height="{h + 10}" role="img" '
           f'aria-label="Picture puzzle: a row of shapes and answer options A to {"ABCDE"[len(opts) - 1]}">'
           f'<g font-family="sans-serif">{"".join(rows)}</g></svg>')
    return svg


FIGS = {"nvr": nvr}
