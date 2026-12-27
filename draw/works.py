"""A Plan of the Works, with a red London bus that drives the roads between the three premises, and a ship under sail.

The bus goes from the method to the rescue, returns, and goes on to the shop: the order the work itself takes.
The ship is a map-maker's vignette for the rescue: a British man-of-war of the 1750s, with her boat in tow.
"""
import pathlib
import sys

import bus
import ship
from svglib import INK, INK_SOFT, PAPER, WAX, compass, paper, plate, pressed, svg, text

W, H = 1000, 620
# One road over a low hill, from the rescue to the shop, as three pieces; the method's own short road meets it at the top.
# Its two shoulders and its top are level, so the bus can stop there, and no slope is steeper than the bus can climb.
TOP, SHOULDER = 304, 344
CLIMB = ((302, SHOULDER), (352, SHOULDER), (398, TOP), (448, TOP))
UP = ((240, 420), (240, 376), (262, SHOULDER), (302, SHOULDER))


def length(p, steps=400):
    total, last = 0.0, p[0]
    for i in range(1, steps + 1):
        t = i / steps
        pt = tuple(
            (1 - t) ** 3 * p[0][k] + 3 * (1 - t) ** 2 * t * p[1][k] + 3 * (1 - t) * t**2 * p[2][k] + t**3 * p[3][k]
            for k in (0, 1)
        )
        total += ((pt[0] - last[0]) ** 2 + (pt[1] - last[1]) ** 2) ** 0.5
        last = pt
    return total


def curve(p):
    return f"C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}"


def mirrored(p):
    """The same piece of road on the other side of the picture, still running from left to right."""
    return tuple((W - x, y) for x, y in reversed(p))


def roads():
    """Every road is inked first and then papered, so they join without a line across the junction."""
    d = f"{ROUTE} M{W / 2} 244 V{TOP}"
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in ((INK, 11), (PAPER, 7.8)))


def premise(x, y, w, uid, numeral, role, name, lines):
    cx = x + w / 2
    out = [plate(x, y, w, 128, uid), text("sc", f"{numeral} · {role}", 14.5, cx, y + 26, fill=WAX), pressed("fell", name, 32, cx, y + 60)]
    out += [text("caslon", line, 15.5, cx, y + 87 + i * 21.7) for i, line in enumerate(lines)]
    return "".join(out)


ROUTE = f"M{UP[0][0]} {UP[0][1]} {curve(UP)} {curve(CLIMB)} H{W - CLIMB[3][0]} {curve(mirrored(CLIMB))} {curve(mirrored(UP))}"
AT_RESCUE = length(UP)
AT_METHOD = AT_RESCUE + length(CLIMB) + W / 2 - CLIMB[3][0]
AT_SHOP = 2 * AT_METHOD - AT_RESCUE

CSS = bus.motion(ROUTE, AT_METHOD, AT_RESCUE, AT_SHOP) + ship.CSS

body = f"""
{paper(W, H)}
{roads()}
{bus.stop(352, 330, -1)}{bus.stop(648, 330)}{bus.stop(438, 298, -1)}
{compass(500, 392, 42)}
{pressed("fell", "A Plan of the Works", 42, 500, 66)}
{text("fell-it", "three premises, and the roads between them", 18, 500, 92, fill=INK_SOFT)}
<g transform="rotate(-24 392 356)">{text("fell-it", "built with", 18, 392, 356)}</g>
{ship.ship(128, 380)}
<g transform="rotate(24 608 356)">{text("fell-it", "built with", 18, 608, 356)}</g>
{premise(255, 112, 490, "m", "I", "The Method", "claude-kits", ["A delivery flow for Claude Code: plan it, build it test-first,", "have two agents review it. A person merges."])}
{premise(40, 420, 400, "pr", "II", "The Rescue", "lifeboat", ["AI agents that tell stranded airline passengers", "what to do, before they leave home."])}
{premise(560, 420, 400, "sh", "III", "The Shop", "lombard", ["An AI pawnbroker in 1750s London. It prices", "goods from real Old Bailey trials, and cites them."])}
{bus.bus()}
{text("fell-it", "Both are built with the method, and what each build teaches returns to it.", 17, 500, 584, fill=INK_SOFT)}
"""

label = (
    "A Plan of the Works. One: claude-kits, the method. Two: lifeboat, the rescue. Three: lombard, the shop. Each is "
    "joined to the method by a road marked 'built with'. An old red London bus drives from the method to the rescue, returns, "
    "and goes on to the shop. Beside the rescue a British man-of-war of the 1750s sails on engraved waves, her boat in tow."
)
pathlib.Path(sys.argv[1]).write_text(svg(W, H, body, CSS, label), encoding="utf-8")
