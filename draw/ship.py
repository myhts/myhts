"""The ship beside the rescue: a British man-of-war of the 1750s, under sail, with her boat in tow.

She is drawn at nearly twice her final size, heading right, with the waterline on y = 0 and the wind behind her, so the
sails and flags all blow forward. The sea is drawn at its final size, in rows that slide by one crest and start again.
"""
from svglib import BRASS, INK, PAPER, PRUSSIAN, WAX

SCALE = 0.55
CREST = 10  # the width of one wave crest; a row that slides by this much looks the same, so the sea can roll for ever
OCHRE, TAR, CANVAS = "#c9a052", "#2a241d", "#fbf4e1"

CSS = f"""
.ship,.ship-boat,.ship-sail,.ship-flag,.ship-smoke{{transform-origin:0 0}}
.ship{{animation:ship-rock 5.6s ease-in-out infinite alternate}}
.ship-boat{{animation:ship-bob 2.3s ease-in-out infinite alternate}}
.ship-sail{{animation:ship-fill 4.2s ease-in-out infinite alternate}}
.ship-flag{{animation:ship-flutter 1s ease-in-out infinite alternate}}
.ship-smoke{{opacity:0;animation:ship-gun 14s ease-out infinite}}
.ship-flash{{opacity:0;animation:ship-flash 14s linear infinite}}
.sea1{{animation:sea-roll 2.6s linear infinite}}
.sea2{{animation:sea-roll 3.8s linear infinite reverse}}
.sea3{{animation:sea-roll 5.2s linear infinite}}
@keyframes ship-rock{{0%{{transform:translateY(1.6px) rotate(-1.7deg)}}100%{{transform:translateY(-1.6px) rotate(1.9deg)}}}}
@keyframes ship-bob{{0%{{transform:translateY(1.5px) rotate(4deg)}}100%{{transform:translateY(-1.5px) rotate(-5deg)}}}}
@keyframes ship-fill{{0%{{transform:scaleX(.95)}}100%{{transform:scaleX(1.05)}}}}
@keyframes ship-flutter{{0%{{transform:skewY(-6deg) scaleX(1)}}100%{{transform:skewY(7deg) scaleX(.9)}}}}
@keyframes ship-flash{{0%,40%,41.6%,100%{{opacity:0}}40.4%,41%{{opacity:1}}}}
@keyframes ship-gun{{0%,40.3%{{opacity:0;transform:scale(.2)}}42%{{opacity:.95;transform:translate(6px,-1px) scale(.75)}}58%,100%{{opacity:0;transform:translate(26px,-22px) scale(1.7)}}}}
@keyframes sea-roll{{0%{{transform:translateX(0)}}100%{{transform:translateX(-{CREST}px)}}}}
"""

HULL = "M-121 -66L-113 -22Q-111 6 -100 16H84Q101 4 107 -24L111 -48Q58 -34 0 -34Q-46 -34 -68 -41L-70 -54Q-96 -57 -121 -66Z"


def sheer(x):
    """How much higher the planking runs at x than amidships: a hull of that time rises to both ends."""
    return 15 * ((x + 6) / 112) ** 2


def strake(low, high, fill):
    """A band of planking between two heights, following the sheer."""
    xs = range(-124, 117, 12)
    top = "L".join(f"{x} {-high - sheer(x):.1f}" for x in xs)
    foot = "L".join(f"{x} {-low - sheer(x):.1f}" for x in reversed(xs))
    return f'<path d="M{top}L{foot}Z" fill="{fill}"/>'


def gunports(height, first, count):
    out = ""
    for k in range(count):
        x = first + k * 17.4
        y = -height - sheer(x)
        out += (
            f'<path d="M{x:.1f} {y - 6.4:.1f}l6.8 -1l.4 -3.4l-7.4 .8Z" fill="{WAX}" stroke="{INK}" stroke-width=".6"/>'
            f'<rect x="{x:.1f}" y="{y - 6.6:.1f}" width="6.8" height="6.4" fill="{INK}"/><circle cx="{x + 3.4:.1f}" cy="{y - 3.2:.1f}" r="1.5" fill="{BRASS}"/>'
        )
    return out


def sail(x, top, foot, head, spread, belly, delay):
    """A square sail on the mast at x, from the yard at top to its foot, blown out to the right."""
    mid = (top + foot) / 2
    shape = (
        f"M{-head} {top}H{head}Q{spread + belly} {mid} {spread} {foot}"
        f"Q{belly * .5:.1f} {foot - 9} {-spread} {foot}Q{-spread + belly * 1.1:.1f} {mid} {-head} {top}Z"
    )
    seams = "".join(
        f"M{head * f:.1f} {top + 1}Q{(head + spread) / 2 * f + belly * .95:.1f} {mid} {spread * f:.1f} {foot - 4.4 + 3.4 * abs(f):.1f}"
        for f in (-.55, -.1, .35, .72)
    )
    return (
        f'<g transform="translate({x} 0)"><g class="ship-sail" style="animation-delay:-{delay}s">'
        f'<path d="{shape}" fill="url(#ship-canvas)" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
        f'<path d="{seams}" fill="none" stroke="{INK}" stroke-width=".55" opacity=".5"/>'
        f'<path d="M{-head + belly * .34:.1f} {top + 8}H{head + belly * .3:.1f}" stroke="{INK}" stroke-width="1" stroke-dasharray="1 3.4" opacity=".7"/></g>'
        f'<path d="M{-head - 4} {top}H{head + 4}" stroke="{TAR}" stroke-width="2.6" stroke-linecap="round"/></g>'
    )


def union(w, h):
    """The Union flag as it was before 1801: St George's cross over St Andrew's, with no red saltire."""
    return (
        f'<rect width="{w}" height="{h}" fill="{PRUSSIAN}"/><path d="M0 0L{w} {h}M{w} 0L0 {h}" stroke="{PAPER}" stroke-width="{h * .16:.1f}"/>'
        f'<path d="M{w / 2} 0V{h}M0 {h / 2}H{w}" stroke="{PAPER}" stroke-width="{h * .36:.1f}"/><path d="M{w / 2} 0V{h}M0 {h / 2}H{w}" stroke="#b3261a" stroke-width="{h * .2:.1f}"/>'
    )


def flags():
    return f"""
<path d="M-118 -64L-126 -112" stroke="{TAR}" stroke-width="2"/>
<g transform="translate(-126 -111)"><g class="ship-flag"><path d="M0 0Q12 -4 23 0T46 -1V25Q34 29 23 25T0 26Z" fill="#b3261a" stroke="{INK}" stroke-width="1.1"/>{union(19, 12.5)}<path d="M0 0V26" stroke="{INK}"/></g></g>
<g transform="translate(-8 -268)"><g class="ship-flag" style="animation-delay:-.5s"><path d="M0 0Q16 -6 30 0T62 -1L62 .6Q46 6 30 3.6T0 5Z" fill="#b3261a" stroke="{INK}" stroke-width=".7"/></g></g>
<path d="M150 -72V-92" stroke="{TAR}" stroke-width="1.3"/><g transform="translate(150 -92)"><g class="ship-flag" style="animation-delay:-.3s">{union(15, 10)}<path d="M0 0H15V10H0Z" fill="none" stroke="{INK}" stroke-width=".7"/></g></g>"""


def rigging():
    masts = "".join(
        f'<path d="M{x} -30V{top}" stroke="{TAR}" stroke-width="3.6"/><path d="M{x} {top}v-14" stroke="{TAR}" stroke-width="2"/>'
        for x, top in ((-74, -190), (-8, -254), (58, -232))
    )
    stays = "M150 -73L58 -232M128 -60L58 -170M58 -240L-8 -250M-8 -262L-74 -196M58 -170L-8 -110M-8 -170L-74 -110M-74 -200L-120 -66"
    shrouds = "".join(f"M{x} {top}L{x + d} {-36 - sheer(x + d):.0f}" for x, top in ((-74, -120), (-8, -150), (58, -140)) for d in (-20, -14, -8))
    return (
        f'<path d="{stays}{shrouds}" fill="none" stroke="{INK}" stroke-width=".7" opacity=".8"/>'
        f'<path d="M98 -42L166 -80" stroke="{TAR}" stroke-width="3.4" stroke-linecap="round"/>{masts}'
    )


def canvas():
    jibs = "".join(
        f'<path d="{d}" fill="url(#ship-canvas)" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
        for d in ("M66 -206Q112 -140 156 -80Q122 -92 88 -84Q88 -140 66 -206Z", "M66 -150Q96 -104 126 -62Q102 -66 80 -58Q82 -100 66 -150Z")
    )
    return (
        jibs
        # the mizzen's fore-and-aft sail, then the square sails, each mast from its foot upwards
        + f'<path d="M-104 -132L-72 -112L-70 -62Q-92 -56 -112 -64Q-100 -96 -104 -132Z" fill="url(#ship-canvas)" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/><path d="M-108 -134L-70 -110" stroke="{TAR}" stroke-width="2.2"/>'
        + sail(-74, -168, -126, 15, 21, 9, .4) + sail(-74, -190, -172, 10, 14, 6, 1.1)
        + sail(-8, -122, -60, 29, 31, 13, 0) + sail(-8, -190, -128, 21, 29, 12, .8) + sail(-8, -234, -196, 13, 20, 8, 1.6)
        + sail(58, -114, -60, 26, 28, 12, .5) + sail(58, -174, -120, 19, 26, 11, 1.3) + sail(58, -214, -180, 12, 18, 7, 2)
    )


def hull():
    stern = "".join(f'<rect x="{-115 + c * 7.4 + r * 1.6:.1f}" y="{-54 + r * 13}" width="5.2" height="7.6" fill="#f6c56b" stroke="{INK}" stroke-width=".8"/>' for r in range(2) for c in range(3))
    return f"""
<path d="M100 -20Q118 -26 129 -46Q121 -40 108 -44Z" fill="{OCHRE}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>
<path d="M126 -42Q134 -46 132 -54Q127 -57 124 -51Q125 -46 120 -42Z" fill="{BRASS}" stroke="{INK}" stroke-width="1"/>
<g clip-path="url(#ship-hull)"><path d="{HULL}" fill="{TAR}"/>
{strake(3, 15.5, OCHRE)}{strake(18.5, 29.5, OCHRE)}{strake(31, 33, WAX)}{strake(41, 43, BRASS)}
{gunports(5, -96, 11)}{gunports(20, -86, 10)}
<path d="M-124 -58H-91L-88 -24H-124Z" fill="{WAX}"/>{stern}</g>
<path d="{HULL}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M-117 -65V-74" stroke="{INK}" stroke-width="1.4"/><path d="M-121 -74H-113L-114 -83H-120Z" fill="#f6c56b" stroke="{INK}" stroke-width="1"/>
<path d="M78 16Q80 8 87 9Q90 1 98 4Q104 -1 109 5Q117 3 119 9Q125 10 125 16Z" fill="{CANVAS}" stroke="{INK}" stroke-width="1"/>"""


def gun():
    """The signal gun at the bow: a flash, then a ball of smoke that drifts off on the wind."""
    puffs = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((6, 1, 6), (13, -4, 7), (15, 4, 6), (22, 0, 7)))
    inner = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((6, 1, 5), (13, -4, 6), (15, 4, 5), (22, 0, 6)))
    return (
        f'<g transform="translate(112 -40)"><path class="ship-flash" d="M0 0L14 -5L10 -1L20 1L10 3L13 7Z" fill="#f6a53b"/>'
        f'<g class="ship-smoke"><g fill="{INK}">{puffs}</g><g fill="#efe6d2">{inner}</g></g></g>'
    )


def tow():
    """Her boat, on a line astern."""
    return f"""<path d="M-114 -14Q-132 2 -146 -5" fill="none" stroke="{INK}" stroke-width=".9"/>
<g transform="translate(-160 2)"><g class="ship-boat"><path d="M-17 -8Q-14 4 -8 5H8Q14 3 17 -9Q0 -3 -17 -8Z" fill="{TAR}" stroke="{INK}"/><path d="M-15 -4.6Q0 0 15.4 -5.4" fill="none" stroke="{OCHRE}" stroke-width="1.4"/>
<circle cx="-5" cy="-12.4" r="2.7" fill="{INK}"/><path d="M-5 -10V-4" stroke="{INK}" stroke-width="4"/><path d="M-9.4 -14Q-5 -12.6 -.6 -14L-3 -17H-7Z" fill="{INK}"/></g></g>"""


def scallops(x, y, count, size=CREST, lift=4.5):
    """One engraved row of waves: count small crests, starting at (x, y)."""
    return f'M{x} {y} ' + " ".join(f"q{size / 2} {-lift} {size} 0" for _ in range(count))


def ship(x, y):
    """The ship and her sea, the waterline amidships at (x, y). A mask fades both ends of every row of waves."""
    return f"""
<defs>
  <linearGradient id="sea-fade" gradientUnits="userSpaceOnUse" x1="-106" y1="0" x2="106" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".14" stop-color="#fff"/>
    <stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="sea" maskUnits="userSpaceOnUse" x="-106" y="-12" width="212" height="44">
    <rect x="-106" y="-12" width="212" height="44" fill="url(#sea-fade)"/>
  </mask>
  <linearGradient id="ship-canvas" x1="0" y1="0" x2="1" y2=".25"><stop offset="0" stop-color="#d9c79c"/><stop offset=".45" stop-color="{CANVAS}"/><stop offset="1" stop-color="#eee0ba"/></linearGradient>
  <clipPath id="ship-hull"><path d="{HULL}"/></clipPath>
</defs>
<g transform="translate({x} {y})">
  <g mask="url(#sea)" fill="none" stroke="{INK}" stroke-linecap="round" stroke-width=".9" opacity=".55"><path class="sea3" d="{scallops(-110, -1, 23)}"/></g>
  <g transform="scale({SCALE})"><g class="ship">{rigging()}{canvas()}{flags()}{hull()}{gun()}</g>{tow()}</g>
  <g mask="url(#sea)" fill="none" stroke="{INK}" stroke-linecap="round">
    <path d="{scallops(-110, 6, 22)} V40 H-110Z" fill="{PAPER}" stroke="none" class="sea1"/>
    <path class="sea1" d="{scallops(-110, 6, 23)}" stroke-width="1.1"/>
    <path class="sea2" d="{scallops(-115, 12.5, 24)}" stroke-width=".9" opacity=".75"/>
    <path class="sea3" d="{scallops(-110, 19, 23)}" stroke-width=".8" opacity=".5"/>
  </g>
</g>"""
