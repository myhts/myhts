"""The bus on the plan of the works: a red Routemaster, the London double-decker with an open platform at the back.

It is drawn larger than its final size, facing right, with its wheels on y = 0 and its proportions taken from a photograph
of a real one. Three views make one bus: its right side for driving right, its left side for driving left, and its front,
which shows for a moment while it turns round.
"""
from svglib import INK, PAPER, WAX, text

SCALE = 0.58
WHEEL = 8.3  # radius, before scaling
FRONT_WHEEL, REAR_WHEEL = 51, -43
RED, SEAM, CREAM, GOLD, BLACK = "#bf1622", "#74090f", "#f4ead0", "#e3bd62", "#171412"

DEFS = f"""<defs>
<linearGradient id="bus-red" gradientUnits="userSpaceOnUse" x1="0" y1="-79" x2="0" y2="-6">
<stop offset="0" stop-color="#e0474a"/><stop offset=".07" stop-color="#cd2430"/><stop offset=".3" stop-color="{RED}"/>
<stop offset=".44" stop-color="#a50f1a"/><stop offset=".5" stop-color="#c41a26"/><stop offset=".78" stop-color="#b3131e"/><stop offset="1" stop-color="#860b13"/>
</linearGradient>
<linearGradient id="bus-glass" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#8d9a94"/><stop offset=".35" stop-color="#4b5652"/><stop offset="1" stop-color="#232826"/>
</linearGradient>
</defs>"""

# The roof's rear corner is a wide curve and the front of the top deck leans back. Under it the cab is set in, and the
# bonnet stands out again below.
BODY = (
    "M-76 -6.4V-60Q-75.4 -76 -60 -78H56Q67.5 -78.6 70.4 -71L74.6 -43.6L71.4 -42.4L72.6 -28.6"
    "Q77.4 -27 77.8 -20L78 -6.4Z"
)


def wheel(x):
    """A black tyre on a dark red rim. The nuts round the hub show that it turns."""
    nuts = "".join(f'<circle cy="-3" r=".62" fill="#e2b7a6" transform="rotate({k * 45})"/>' for k in range(8))
    return (
        f'<g transform="translate({x} {-WHEEL})"><circle r="{WHEEL}" fill="{BLACK}"/><circle r="6.6" fill="none" stroke="#4a4540" stroke-width=".5"/>'
        f'<g class="bus-wheel"><circle r="4.9" fill="#6d1016" stroke="#2c0a0c" stroke-width=".7"/>'
        f'<path d="M0 -4.6A4.6 4.6 0 0 1 4.6 0L2.4 0A2.4 2.4 0 0 0 0 -2.4Z" fill="#a8353a"/>{nuts}<circle r="1.7" fill="#b9a99a" stroke="#2c0a0c" stroke-width=".5"/></g></g>'
    )


def pane(x, y, w, h, rail=False, shape=None):
    """A window: dark glass in a thin rubber edge, seat backs along the foot, and on some a sliding light at the top."""
    d = shape or f"M{x + 1.8} {y}H{x + w - 1.8}Q{x + w} {y} {x + w} {y + 1.8}V{y + h - 1.8}Q{x + w} {y + h} {x + w - 1.8} {y + h}H{x + 1.8}Q{x} {y + h} {x} {y + h - 1.8}V{y + 1.8}Q{x} {y} {x + 1.8} {y}Z"
    out = f'<path d="{d}" fill="url(#bus-glass)" stroke="#4d060b" stroke-width=".9"/>'
    for k in range(int(w // 7)):
        out += f'<path d="M{x + 2 + k * 7:.1f} {y + h - .5:.1f}v-2.6q0 -1.2 1.2 -1.2h1.8q1.2 0 1.2 1.2v2.6Z" fill="#5c2526"/>'
    out += f'<path d="M{x + w * .52:.1f} {y + .7}L{x + w * .3:.1f} {y + h - .7:.1f}H{x + w * .5:.1f}L{x + w * .72:.1f} {y + .7}Z" fill="#dfe7dc" opacity=".2"/>'
    if rail:
        out += f'<path d="M{x + .8} {y + 2.7}H{x + w - .8}" stroke="#d9d6c8" stroke-width=".7"/>'
    return out


def rider(x, y, coat):
    """A passenger, seen dimly through the glass."""
    return f'<g opacity=".62"><path d="M{x - 2.6} {y}Q{x - 2.4} {y - 3} {x} {y - 3.1}Q{x + 2.4} {y - 3} {x + 2.6} {y}Z" fill="{coat}"/><circle cx="{x}" cy="{y - 4.6}" r="1.6" fill="#7d6250"/><path d="M{x - 1.7} {y - 4.6}A1.7 1.7 0 0 1 {x + 1.7} {y - 4.6}Q{x} {y - 5.6} {x - 1.7} {y - 4.6}Z" fill="#1d1410"/></g>'


def upper_deck():
    """Seven windows, the middle one short, and the front glass curving round the corner."""
    x, out = -70.4, ""
    for k, w in enumerate((17, 17.5, 17.5, 9.5, 17.5, 17.5, 18.6)):
        shape = f"M{x + 7} -69.2H{x + w - 1.8}Q{x + w} -69.2 {x + w} -67.4V-59.8Q{x + w} -58 {x + w - 1.8} -58H{x + 1.8}Q{x} -58 {x} -59.8Q{x + .6} -68.6 {x + 7} -69.2Z" if k == 0 else None
        out += pane(round(x, 1), -69.2, w, 11.2, k in (2, 4, 5), shape)
        x += w + 2.3
    return out + '<path d="M61.6 -69.4H67.6L70.6 -58H61.6Z" fill="url(#bus-glass)" stroke="#4d060b" stroke-width=".9" stroke-linejoin="round"/>'


def side(near):
    """One side, facing right. The far side has the driver's cab; the near side has the platform, and no cab over the engine."""
    lower = "".join(pane(x, -37.4, w, 9.4, r) for x, w, r in ((-52, 16.4, False), (-33.4, 17.2, True), (-14, 9.4, False), (-2.4, 17.2, False), (17, 17.8, True)))
    riders = rider(-23, -58.6, "#33414a") + rider(12.5, -58.6, "#5a4630") + rider(48, -58.6, "#2d3a33") + rider(-26, -28.6, "#4a3b4d") + rider(9, -28.6, "#39434a")
    if near:
        ends = (
            # above the bonnet: the open space beside the cab, and the cab's window beyond it
            f'<path d="M51.4 -42.4H71.6L72.8 -28.4Q62 -29.6 51.4 -28Z" fill="#241b19"/><path d="M57.6 -40.6H69.6L70.6 -30.4H57.6Z" fill="url(#bus-glass)"/>'
            f'<path d="M51.4 -28Q63 -29.8 73.4 -28.2" fill="none" stroke="#e25a5c" stroke-width=".9"/><path d="M62 -23H72M62 -21H72M62 -19H72" stroke="{SEAM}" stroke-width=".8"/>'
            + pane(37.8, -37.4, 11, 9.4)
            # the open platform: the stairs going up, the white pole, the step
            + f'<path d="M-75.4 -7V-38Q-75.4 -41.6 -72 -41.6H-58Q-55.6 -41.6 -55.6 -39V-7Z" fill="#241b19"/>'
            f'<path d="M-57 -9L-57 -14H-61V-19H-65V-24H-69V-29H-73.6V-9Z" fill="#7d1219"/><path d="M-57 -14H-61M-61 -19H-65M-65 -24H-69M-69 -29H-73.6" stroke="{CREAM}" stroke-width=".7"/>'
            f'<path d="M-72.8 -41V-7.4" stroke="{CREAM}" stroke-width="1.1"/><path d="M-76 -8.4H-55V-5.6H-76Z" fill="#4a4540"/><path d="M-76 -8.4H-55" stroke="{CREAM}" stroke-width=".7"/>'
        )
    else:
        ends = (
            # the cab: its sliding door, and the driver behind the side window
            f'<path d="M38.4 -41.4H49.2V-19.4H38.4Z" fill="none" stroke="{SEAM}" stroke-width=".8"/>' + pane(39.8, -39.8, 8, 11.8)
            + f'<path d="M52.8 -41.2H69.6L71 -28.4H52.8Q51 -28.4 51 -30.2V-39.4Q51 -41.2 52.8 -41.2Z" fill="url(#bus-glass)" stroke="#4d060b" stroke-width=".9"/>'
            f'<path d="M66 -41V-28.6" stroke="#4d060b" stroke-width=".9"/>{rider(58, -28.8, "#26303a")}<path d="M62.8 -28.8L64.4 -32.6" stroke="{BLACK}" stroke-width=".9"/>'
            # locker doors, the filler and the fleet number's place
            f'<path d="M-73 -17.6H-57.6V-7M-73 -17.6V-7" fill="none" stroke="{SEAM}" stroke-width=".6"/><ellipse cx="6" cy="-13.4" rx="1.3" ry="2.1" fill="{BLACK}"/><path d="M34 -14.6h3.2v3H34Z" fill="{SEAM}"/>'
            f'<path d="M-67.4 -34.4h4.4v2.4h-4.4Z" fill="{BLACK}"/>'
        )
    seams = "".join(f"M{x} -57V-45.4" for x in (-53.4, -34.6, -5.6, 14.6, 34.4)) + "M-52.6 -26.4V-18M-3.4 -26.4V-7M36 -26.4V-7M-56 -56.2H36"
    arches = "".join(f'<path d="M{x - 10.2} -6.2V-8.4A10.2 10.4 0 0 1 {x + 10.2} -8.4V-6.2Z" fill="{BLACK}"/><path d="M{x - 10.2} -6.6V-8.4A10.2 10.4 0 0 1 {x + 10.2} -8.4V-6.6" fill="none" stroke="#e25a5c" stroke-width=".5" opacity=".7"/>' for x in (FRONT_WHEEL, REAR_WHEEL))
    return f"""<path d="M-70 -6.6H72V-3.4H-66Z" fill="{BLACK}"/>
<path d="{BODY}" fill="url(#bus-red)" stroke="#3d0508" stroke-width=".9" stroke-linejoin="round"/>
<path d="M-62 -75.4Q-20 -76.6 56 -76.2" fill="none" stroke="#ffc9c0" stroke-width="1.1" stroke-linecap="round" opacity=".75"/>
<path d="M-75 -55.4Q-50 -50 -30 -53T10 -52T44 -53T73 -51L74 -46H-75.4Z" fill="#8d0c16" opacity=".35"/>
<path d="{seams}" fill="none" stroke="{SEAM}" stroke-width=".5" opacity=".8"/>
<path d="M-75.8 -43.6H74.4" stroke="{CREAM}" stroke-width="2.3"/><path d="M-75.8 -42.2H74" stroke="{SEAM}" stroke-width=".5"/>
{upper_deck()}{lower}{riders}{ends}{arches}
<path d="M70.6 -56.4L72.6 -46" stroke="{BLACK}" stroke-width="1.6"/>
<circle cx="74.4" cy="-15.6" r="2.3" fill="#fff3cf" stroke="#8b8378" stroke-width=".8"/><path d="M75.6 -10H78.2V-7H75.6Z" fill="{BLACK}"/>"""


def fleet_name(x):
    """The gold lettering, kept apart from the side it is on, so that it never reads backwards."""
    return text("caslon", "LONDON TRANSPORT", 5, x, -19.6, fill=GOLD, spacing=.04) + f'<path d="M{x - 30} -17.7H{x + 30}" stroke="{GOLD}" stroke-width=".6"/>'


def front():
    grille = "".join(f"M{x} -25V-11" for x in (0, 1.8, 3.6, 7.2, 9, 10.8))
    return f"""<path d="M-18.6 -9H-12V-1Q-12 0 -13 0H-17.6Q-18.6 0 -18.6 -1ZM12 -9H18.6V-1Q18.6 0 17.6 0H13Q12 0 12 -1Z" fill="{BLACK}"/>
<g class="bus-shake"><path d="M-20.6 -6.4L-20.8 -44L-20 -68Q-19 -78 -9 -78.4H9Q19 -78 20 -68L20.8 -44L20.6 -6.4Z" fill="url(#bus-red)" stroke="#3d0508" stroke-width=".9"/>
<path d="M-10 -76.4H10" stroke="#ffc9c0" stroke-width="1.1" stroke-linecap="round" opacity=".75"/>
{pane(-18, -69.4, 17, 11.4, True)}{pane(1, -69.4, 17, 11.4, True)}{rider(-10, -58.6, "#33414a")}
<rect x="-11" y="-56.4" width="22" height="10" rx=".8" fill="{BLACK}" stroke="{SEAM}" stroke-width=".7"/>{text("caslon", "15", 9.6, 0, -48, fill=PAPER)}
<path d="M-20.8 -43.6H20.8" stroke="{CREAM}" stroke-width="2.3"/>
<path d="M-1.6 -42.2H19.4V-28H-1.6Z" fill="#241b19"/>{pane(7, -39.6, 10.6, 9.6)}
{pane(-18.8, -41, 16, 13)}{rider(-10.6, -28.6, "#26303a")}
<path d="M-3.4 -28.4H14.4V-8H-3.4Z" fill="#a50f1a" stroke="{SEAM}" stroke-width=".6"/>
<path d="M-1.6 -24Q-1.6 -27 1.4 -27H9.4Q12.4 -27 12.4 -24V-10H-1.6Z" fill="#2a2523" stroke="#b9b2a4" stroke-width="1"/><path d="{grille}" stroke="#8b8378" stroke-width=".6"/><path d="M5.4 -27V-10" stroke="{RED}" stroke-width="1.5"/>
<circle cx="-13.6" cy="-15" r="2.9" fill="#fff3cf" stroke="#8b8378" stroke-width=".9"/><circle cx="17" cy="-15" r="2.9" fill="#fff3cf" stroke="#8b8378" stroke-width=".9"/>
<path d="M-15 -10.4H-6V-7.6H-15Z" fill="{BLACK}"/></g>"""


def view(name, facing, near):
    """A side turned to face left (-1) or right (1). The wheels stay outside the mirror, or they would roll backwards."""
    puffs = "".join(f'<circle class="bus-puff" style="animation-delay:-{k * .8:.1f}s" cx="-79" cy="-5" r="2.4" fill="#8a8276"/>' for k in range(3))
    return (
        f'<g class="bus-{name}"><g transform="scale({facing} 1)"><ellipse cx="0" cy=".6" rx="79" ry="3.2" fill="{INK}" opacity=".32"/>{puffs}</g>'
        f'<g class="bus-lean"><g class="bus-shake"><g transform="scale({facing} 1)">{side(near)}</g>{fleet_name(-8 * facing)}</g></g>'
        f"{wheel(FRONT_WHEEL * facing)}{wheel(REAR_WHEEL * facing)}</g>"
    )


def bus():
    """The whole bus. Whatever moves it along the road does so through the class "bus"."""
    return f"""{DEFS}
<g class="bus"><g transform="scale({SCALE})">
{view("left", -1, True)}
{view("right", 1, False)}
<g class="bus-front"><ellipse cx="0" cy=".4" rx="24" ry="2.8" fill="{INK}" opacity=".32"/>{front()}</g>
</g></g>"""


def stop(x, y, flag=1):
    """A bus stop: a post with its foot at (x, y), and a red flag to its right (1) or left (-1)."""
    left = x if flag > 0 else x - 14
    return (
        f'<path d="M{x} {y}V{y - 31}" stroke="{INK}" stroke-width="1.5"/><path d="M{x - 3} {y}h6" stroke="{INK}" stroke-width="1.5"/>'
        f'<rect x="{left}" y="{y - 31}" width="14" height="9" fill="{WAX}" stroke="{INK}" stroke-width=".8"/>'
        f'{text("sc", "bus", 7, left + 7, y - 24.6, fill=PAPER, spacing=.05)}'
    )


def motion(route, centre, left, right):
    """The CSS that drives the bus. route is the road from left to right; the other three are how far along it each stop is.

    One round: from the middle stop to the left one, back to the middle, on to the right one, and back to the middle.
    The wheels follow the same steps with the same easing, so they always turn exactly as far as the bus has rolled.
    """
    drive, wait, turn = 8.5, 1.3, 1.1
    ease = "animation-timing-function:cubic-bezier(.35,0,.65,1)"
    # Each step: what it does, how long it takes, where the bus is at its end.
    steps = [("drive", drive, left), ("wait", wait, left), ("turn", turn, left), ("wait", .5, left),
             ("drive", drive, centre), ("wait", wait, centre), ("drive", drive, right), ("wait", wait, right),
             ("turn", turn, right), ("wait", .5, right), ("drive", drive, centre), ("wait", wait, centre)]
    loop = sum(s[1] for s in steps)
    per_px = 360 / (2 * 3.14159265 * WHEEL * SCALE)
    frames = {name: [] for name in ("go", "roll", "lean", "left", "right", "front")}

    def key(name, at, css):
        frames[name].append(f"{100 * at / loop:.2f}%{{{css}}}")

    def show(at, facing, squeeze=1.0):
        """Which side is in sight, and how far it has swung out of the flat."""
        for name in ("left", "right", "front"):
            seen = name == facing
            key(name, at, f"opacity:{int(seen)};transform:scaleX({squeeze if seen else .3:.2f})")

    clock, at, facing = 0.0, centre, "left"
    key("lean", 0, "transform:rotate(0)")
    show(0, facing)
    for what, seconds, to in steps:
        key("go", clock, f"offset-distance:{at:.1f}px;{ease}")
        key("roll", clock, f"transform:rotate({(at - centre) * per_px:.0f}deg);{ease}")
        if what == "drive":  # the body rocks back as it pulls away, and dips as it brakes
            back = 1.1 if to < at else -1.1
            for part, tilt in ((0, 0), (.13, back), (.4, 0), (.7, 0), (.9, -back), (1, 0)):
                if part:
                    key("lean", clock + part * seconds, f"transform:rotate({tilt}deg)")
                else:
                    key("lean", clock + .01, "transform:rotate(0)")
        if what == "turn":
            other = "right" if facing == "left" else "left"
            show(clock, facing)
            show(clock + .33 * seconds, facing, .32)
            show(clock + .34 * seconds, "front", .9)
            show(clock + .5 * seconds, "front")
            show(clock + .66 * seconds, "front", .9)
            show(clock + .67 * seconds, other, .32)
            show(clock + seconds, other)
            facing = other
        clock, at = clock + seconds, to
    key("go", loop, f"offset-distance:{centre:.1f}px")
    key("roll", loop, "transform:rotate(0deg)")
    key("lean", loop, "transform:rotate(0)")
    show(loop, "left")
    rules = "".join(f"@keyframes bus-{name}{{{''.join(f)}}}\n" for name, f in frames.items())
    return f"""
.bus{{offset-path:path("{route}");offset-rotate:auto;offset-distance:{centre:.1f}px;animation:bus-go {loop:.1f}s infinite}}
.bus-left,.bus-right,.bus-front,.bus-wheel,.bus-lean{{transform-origin:0 0}}
.bus-right,.bus-front{{opacity:0}}
.bus-left{{animation:bus-left {loop:.1f}s linear infinite}}
.bus-right{{animation:bus-right {loop:.1f}s linear infinite}}
.bus-front{{animation:bus-front {loop:.1f}s linear infinite}}
.bus-wheel{{animation:bus-roll {loop:.1f}s infinite}}
.bus-lean{{animation:bus-lean {loop:.1f}s ease-in-out infinite}}
.bus-shake{{animation:bus-shake .36s ease-in-out infinite alternate}}
.bus-puff{{opacity:0;animation:bus-puff 2.4s ease-out infinite}}
@supports not (offset-path:path("M0 0")){{.bus{{display:none}}}}
{rules}@keyframes bus-shake{{to{{transform:translateY(-.7px)}}}}
@keyframes bus-puff{{0%{{opacity:0;transform:none}}15%{{opacity:.6}}100%{{opacity:0;transform:translate(17px,-13px)}}}}
"""
