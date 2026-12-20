"""A Plan of the Works, with a coach that travels the roads between the three premises, and a boat putting out.

The coach goes from the method to the rescue, returns, and goes on to the shop: the order the work itself takes.
The boat is a map-maker's vignette for the rescue: a rowing lifeboat on engraved waves, rocking gently.
"""
import pathlib
import sys

from svglib import INK, INK_SOFT, PAPER, WAX, compass, paper, plate, pressed, svg, text

W, H = 1000, 620
CREST = 10  # the width of one wave crest; a row that slides by this much looks the same, so the sea can roll for ever
# The two roads, each from the foot of the method down to one of the other premises.
ROAD_A = ((430, 244), (330, 300), (250, 330), (240, 420))
ROAD_B = ((570, 244), (670, 300), (750, 330), (760, 420))


def bezier(p):
    return f"M{p[0][0]} {p[0][1]} C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}"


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


def road(p):
    return (
        f'<path d="{bezier(p)}" fill="none" stroke="{INK}" stroke-width="11"/>'
        f'<path d="{bezier(p)}" fill="none" stroke="{PAPER}" stroke-width="7.8"/>'
    )


def premise(x, y, w, uid, numeral, role, name, lines):
    cx = x + w / 2
    out = [plate(x, y, w, 128, uid), text("sc", f"{numeral} · {role}", 14.5, cx, y + 26, fill=WAX), pressed("fell", name, 32, cx, y + 60)]
    out += [text("caslon", line, 15.5, cx, y + 87 + i * 21.7) for i, line in enumerate(lines)]
    return "".join(out)


# The coach's route as one path: down road A, back up it, across the method's doorstep, down road B.
a, b = ROAD_A, ROAD_B
route = (
    f"M{a[0][0]} {a[0][1]} C{a[1][0]} {a[1][1]} {a[2][0]} {a[2][1]} {a[3][0]} {a[3][1]} "
    f"C{a[2][0]} {a[2][1]} {a[1][0]} {a[1][1]} {a[0][0]} {a[0][1]} "
    f"L{b[0][0]} {b[0][1]} C{b[1][0]} {b[1][1]} {b[2][0]} {b[2][1]} {b[3][0]} {b[3][1]}"
)
la, lb, door = length(a), length(b), b[0][0] - a[0][0]
whole = 2 * la + door + lb


def distance_to_height(p, y, steps=400):
    """How far down the road p the coach has gone when it reaches height y."""
    total, last = 0.0, p[0]
    for i in range(1, steps + 1):
        t = i / steps
        pt = tuple(
            (1 - t) ** 3 * p[0][k] + 3 * (1 - t) ** 2 * t * p[1][k] + 3 * (1 - t) * t**2 * p[2][k] + t**3 * p[3][k]
            for k in (0, 1)
        )
        total += ((pt[0] - last[0]) ** 2 + (pt[1] - last[1]) ** 2) ** 0.5
        if pt[1] >= y:
            return total
        last = pt
    return total


# The coach is drawn behind the three premises, so it must be out of sight wherever one of them would half hide it.
# It fades in only once its roof is clear of the method's lower edge, and is gone before it reaches a lower premise.
CLEAR = distance_to_height(a, 270)  # the coach stands 21 high, and the method's lower edge is at 244
SHORT = 12  # how far before a lower premise's top edge it must be gone
FADE = 22  # the stretch of road over which it fades in or out
SPEED = 34  # along the road, per second, while it is in sight

# The journey as steps: (how far along the route it is at the end, its opacity then, seconds the step takes).
steps = [
    (CLEAR, 0, 0.5),
    (CLEAR + FADE, 1, FADE / SPEED),
    (la - SHORT - FADE, 1, (la - SHORT - CLEAR - 2 * FADE) / SPEED),
    (la - SHORT, 0, FADE / SPEED),
    (la, 0, 0.3),
    (la, 0, 1.4),  # at the rescue; it turns round here, out of sight
    (la + SHORT, 0, 0.3),
    (la + SHORT + FADE, 1, FADE / SPEED),
    (2 * la - CLEAR - FADE, 1, (la - SHORT - CLEAR - 2 * FADE) / SPEED),
    (2 * la - CLEAR, 0, FADE / SPEED),
    (2 * la + door + CLEAR, 0, 1.2),  # behind the method and across its doorstep
    (2 * la + door + CLEAR + FADE, 1, FADE / SPEED),
    (whole - SHORT - FADE, 1, (lb - SHORT - CLEAR - 2 * FADE) / SPEED),
    (whole - SHORT, 0, FADE / SPEED),
    (whole, 0, 0.3),
    (whole, 0, 1.4),  # at the shop
]
loop = sum(seconds for _, _, seconds in steps)
TURN = 5  # the step in which it turns round

# Two coaches follow the same timeline: one drawn facing left for the way out to the rescue, one facing right for the
# way back and on to the shop. Each is in sight only on its own legs. A single coach flipped by a second animation
# could fall out of step with the movement and travel backwards.
out_frames, back_frames, clock = ["0%{offset-distance:0%;opacity:0}"], ["0%{offset-distance:0%;opacity:0}"], 0.0
for i, (distance, opacity, seconds) in enumerate(steps):
    clock += seconds
    at = f"{100 * clock / loop:.2f}%{{offset-distance:{100 * distance / whole:.2f}%;opacity:"
    out_frames.append(f"{at}{opacity if i < TURN else 0}}}")
    back_frames.append(f"{at}{opacity if i > TURN else 0}}}")

CSS = f"""
.coach{{offset-path:path("{route}");offset-rotate:0deg;opacity:0}}
.out{{animation:out {loop:.1f}s linear infinite}}
.back{{animation:back {loop:.1f}s linear infinite}}
@supports not (offset-path:path("M0 0")){{.coach{{display:none}}}}
@keyframes out{{{"".join(out_frames)}}}
@keyframes back{{{"".join(back_frames)}}}
.boat{{transform-origin:0 0;animation:rock 4.6s ease-in-out infinite alternate}}
.oar{{animation:pull 1.7s ease-in-out infinite alternate}}
.pennant{{transform-origin:45px -27.5px;animation:flutter 1.1s ease-in-out infinite alternate}}
.sea1{{animation:roll 2.6s linear infinite}}
.sea2{{animation:roll 3.8s linear infinite reverse}}
.sea3{{animation:roll 5.2s linear infinite}}
@keyframes rock{{0%{{transform:translateY(.8px) rotate(-2.6deg)}}100%{{transform:translateY(-.8px) rotate(2.6deg)}}}}
@keyframes pull{{0%{{transform:rotate(-9deg)}}100%{{transform:rotate(8deg)}}}}
@keyframes flutter{{0%{{transform:skewY(-7deg) scaleX(1)}}100%{{transform:skewY(6deg) scaleX(.88)}}}}
@keyframes roll{{0%{{transform:translateX(0)}}100%{{transform:translateX(-{CREST}px)}}}}
"""


def scallops(x, y, count, size=CREST, lift=4.5):
    """One engraved row of waves: count small crests, starting at (x, y)."""
    return f'M{x} {y} ' + " ".join(f"q{size / 2} {-lift} {size} 0" for _ in range(count))


def boat(x, y):
    """A rowing lifeboat heading right, its waterline at (x, y): high ends, five oars, a steersman, a wax pennant.

    Four things move: the boat rocks, the oars pull, the pennant flutters and the sea rolls. Each row of waves slides
    by one crest and starts again, behind a mask that fades its ends, so the rows never seem to begin or stop.
    """
    seats = ((-24, -5.6), (-12, -4.1), (0, -3.6), (12, -4.1), (24, -5.6))
    rowers = "".join(
        f'<circle cx="{ox + 3}" cy="{top - 5.2:.1f}" r="2.2" fill="{INK}"/>'
        f'<path d="M{ox + 3} {top - 3.4:.1f} V{top + 1:.1f}" stroke="{INK}" stroke-width="2.4"/>'
        for ox, top in seats
    )
    # Each oar runs from the rower's hands to the water: pale where it crosses the dark hull, dark below it.
    oars = ""
    for ox, top in seats:
        x0, y0, x1, y1 = ox + 4, top - 1.5, ox - 10, 10
        t = (5 - y0) / (y1 - y0)  # where the oar leaves the hull's lower edge, at y = 5
        xm = x0 + t * (x1 - x0)
        oars += (
            f'<g class="oar" style="transform-origin:{x0}px {y0:.1f}px">'
            f'<path d="M{x0} {y0:.1f} L{xm:.1f} 5" stroke="{PAPER}" stroke-width="1"/>'
            f'<path d="M{xm:.1f} 5 L{x1} {y1}" stroke="{INK}" stroke-width="1"/>'
            f'<path d="M{x1 + 2.6} {y1 - 2.8} L{x1} {y1}" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>'
            f"</g>"
        )
    return f"""
<defs>
  <linearGradient id="sea-fade" gradientUnits="userSpaceOnUse" x1="-96" y1="0" x2="96" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".16" stop-color="#fff"/>
    <stop offset=".84" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="sea" maskUnits="userSpaceOnUse" x="-96" y="-12" width="192" height="44">
    <rect x="-96" y="-12" width="192" height="44" fill="url(#sea-fade)"/>
  </mask>
</defs>
<g transform="translate({x} {y}) scale(1.15)">
  <g mask="url(#sea)" fill="none" stroke="{INK}" stroke-linecap="round" stroke-width=".9" opacity=".55">
    <path class="sea3" d="{scallops(-100, 1, 21)}"/>
  </g>
  <g class="boat">
    <path d="M-38 -9 L-64 7" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>
    <circle cx="-41" cy="-20.5" r="2.4" fill="{INK}"/><path d="M-41 -18.5 V-9" stroke="{INK}" stroke-width="2.6"/>
    <path d="M45 -13 V-31" stroke="{INK}" stroke-width="1"/>
    <path class="pennant" d="M45 -31 L58 -27.5 L45 -24Z" fill="{WAX}"/>
    {rowers}
    <path d="M-53 -17.5 Q-49 -2 -37 5 L37 5 Q49 -2 53 -17.5 Q27 -3 0 -3 Q-27 -3 -53 -17.5Z" fill="{INK}"/>
    <path d="M-47.5 -9.4 Q-24 1.2 0 1.2 Q24 1.2 47.5 -9.4" fill="none" stroke="{PAPER}" stroke-width="1.1"/>
    {oars}
  </g>
  <g mask="url(#sea)" fill="none" stroke="{INK}" stroke-linecap="round">
    <path class="sea1" d="{scallops(-100, 8, 21)}" stroke-width="1.1"/>
    <path class="sea2" d="{scallops(-105, 14.5, 22)}" stroke-width=".9" opacity=".75"/>
    <path class="sea3" d="{scallops(-100, 21, 21)}" stroke-width=".8" opacity=".5"/>
  </g>
</g>"""

def coach(leg, mirror):
    """A coach and one horse, with the wheels resting on the road's centre line. Drawn facing right; mirror turns it."""
    return f"""
<g class="coach {leg} moving"><g transform="scale({-1 if mirror else 1} 1)"><g transform="translate(-15 0)">
  <ellipse cx="14" cy="3" rx="32" ry="2.6" fill="{INK}" opacity=".16"/>
  <g stroke="{INK}" stroke-linejoin="round" stroke-linecap="round">
    <path d="M-13 -7 L-13 -16 Q-13 -21 -8 -21 L7 -21 Q12 -21 13 -16 L14 -7Z" fill="{WAX}" stroke-width=".9"/>
    <rect x="-9" y="-18" width="7" height="6" fill="{PAPER}" stroke-width=".6"/>
    <rect x="2" y="-18" width="6.5" height="6" fill="{PAPER}" stroke-width=".6"/>
    <path d="M-16 -7 H18 M14 -13 h6 v6 M19 -6 L29 -9" fill="none" stroke-width="1.2"/>
    <circle cx="-7" cy="-3" r="5.6" fill="{PAPER}" stroke-width="1.3"/>
    <circle cx="10" cy="-2" r="4.6" fill="{PAPER}" stroke-width="1.3"/>
    <path d="M-7 -8.6 V2.6 M-12.6 -3 H-1.4 M10 -6.6 V2.6 M5.4 -2 H14.6" fill="none" stroke-width=".6"/>
    <path d="M30 -7 V1.5 M33 -7 L32 1.5 M39 -7 L40 1.5 M42 -8 L43.5 1.5 M28 -11 q-4 2 -3 7" fill="none" stroke-width="1.3"/>
  </g>
  <ellipse cx="36" cy="-10" rx="8" ry="3.9" fill="{INK}"/>
  <path d="M41 -12 L46.5 -20 L48 -22 L48.6 -20 L52 -17 L51 -15.5 L47.5 -16.5 L44.5 -9Z" fill="{INK}"/>
</g></g></g>"""


body = f"""
{paper(W, H)}
{road(ROAD_A)}{road(ROAD_B)}
{compass(500, 392, 42)}
{pressed("fell", "A Plan of the Works", 42, 500, 66)}
{text("fell-it", "three premises, and the roads between them", 18, 500, 92, fill=INK_SOFT)}
<g transform="rotate(-27 246 272)">{text("fell-it", "built with", 18, 246, 272)}</g>
{boat(130, 352)}
<g transform="rotate(27 754 272)">{text("fell-it", "built with", 18, 754, 272)}</g>
{coach("out", True)}{coach("back", False)}
{premise(255, 112, 490, "m", "I", "The Method", "claude-kits", ["A delivery flow for Claude Code: plan it, build it test-first,", "have two agents review it. A person merges."])}
{premise(40, 420, 400, "pr", "II", "The Rescue", "lifeboat", ["AI agents that tell stranded airline passengers", "what to do, before they leave home."])}
{premise(560, 420, 400, "sh", "III", "The Shop", "lombard", ["An AI pawnbroker in 1750s London. It prices", "goods from real Old Bailey trials, and cites them."])}
{text("fell-it", "Both are built with the method, and what each build teaches returns to it.", 17, 500, 584, fill=INK_SOFT)}
"""

label = (
    "A Plan of the Works. One: claude-kits, the method. Two: lifeboat, the rescue. Three: lombard, the shop. Each is "
    "joined to the method by a road marked 'built with'. A coach travels from the method to the rescue, returns, "
    "and goes on to the shop. Beside the rescue a rowing lifeboat puts out on engraved waves."
)
pathlib.Path(sys.argv[1]).write_text(svg(W, H, body, CSS, label), encoding="utf-8")
