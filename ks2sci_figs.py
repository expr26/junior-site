"""Pictures for KS2 Science: big emoji tiles with labels (HTML, no images to load). Registered into topics.EXTRA_FIGS.

  pics   {"items": [["🌱", "roots"], ["🍃", "leaves"]], "arrows": false}
         a row of tiles; with "arrows": true they are joined by → (for life cycles, food chains, the water cycle)
"""
import html


def pics(items, arrows=False, **_):
    e = html.escape
    tiles = []
    for k, (icon, label) in enumerate(items):
        if arrows and k:
            tiles.append('<span class="pic-arrow" aria-hidden="true">→</span>')
        tiles.append(f'<span class="pic"><span class="pic-ic" aria-hidden="true">{icon}</span><span class="pic-l">{e(label)}</span></span>')
    words = (" then " if arrows else ", ").join(label for _, label in items)
    return f'<div class="pics" role="img" aria-label="{e(words, quote=True)}">{"".join(tiles)}</div>'


FIGS = {"pics": pics}
