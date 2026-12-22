# /// script
# requires-python = ">=3.11"
# dependencies = ["resvg_py"]
# ///
"""Draw the extension icon: a map pin with a question mark cut out of it. Is this place any good?

Run it with `uv run dev/icon/draw.py`. Everything is drawn on a 90-unit tile with corners of 20,
Apple's icon shape near enough. 

- The question mark is a hole, so the blue shows through it.
- Up to 32 px the blue is flat and the pin fills more of the tile, since a gradient is lost there.
"""
import pathlib
import resvg_py

TILE = 90


def tile(top, bottom):
    return (f'<defs><linearGradient id="tile" x2="0" y2="1"><stop stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            f'<rect width="{TILE}" height="{TILE}" rx="20" fill="url(#tile)"/>')


PIN = "M45 86C36 70 13 58 13 35a32 32 0 0 1 64 0C77 58 54 70 45 86Z"
HOOK = "M34.5 27.5C35 20.5 39.5 17.5 45.5 17.5C52 17.5 56.5 21.5 56.5 27C56.5 34.5 45.5 35 45.5 43"
SIZES = (16, 32, 48, 96, 128)
SMALL_UP_TO = 32


def icon(colors, size, line):
    pad = TILE * (1 - size) / 2
    return (tile(*colors)
        + f'<defs><mask id="cut"><path d="{PIN}" fill="#fff"/><path d="{HOOK}" fill="none" stroke="#000" '
          f'stroke-width="{line}" stroke-linecap="round"/><circle cx="45.5" cy="54" r="{line * .6}" fill="#000"/></mask></defs>'
        # The pin runs from 3 to 86, so it moves up half a unit to sit in the middle.
        + f'<g transform="translate({pad} {pad}) scale({size}) translate(0 .5)">'
          f'<path d="{PIN}" fill="#fff" mask="url(#cut)"/></g>')


BIG = icon(("#3B8BF5", "#1257C4"), .88, 9)
SMALL = icon(("#1A66DC", "#1A66DC"), .98, 10)
out = pathlib.Path(__file__).resolve().parents[2] / "icons"
for px in SIZES:
    text = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TILE} {TILE}">{BIG if px > SMALL_UP_TO else SMALL}</svg>'
    (out / f"icon-{px}.png").write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=text, width=px, height=px)))
print(f"wrote {len(SIZES)} sizes to icons/")
