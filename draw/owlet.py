"""The owlet on the trade card: a downy young owl standing on a bundle of folded letters.

owlet(x, y) places it with its feet on the point (x, y); up is negative y. The parts are drawn from back to front:
letters, feet, body, wings, head. Every tuft of down is one short curved stroke, scattered by a random generator with a
fixed seed, so a redraw always gives the same picture.
"""
import math
import random

from svglib import INK

# The greys of the down, darkest to palest.
TONES = ["#3d3831", "#625b51", "#8a8276", "#b0a899", "#d2cabb", "#f4efe4"]

DEFS = """<defs>
<radialGradient id="owl-iris" cx="50%" cy="58%" r="55%">
<stop offset="0" stop-color="#f6cf6a"/>
<stop offset=".72" stop-color="#dd9f2f"/>
<stop offset="1" stop-color="#9a6414"/>
</radialGradient>
<linearGradient id="owl-paper" x1="0" y1="0" x2="1" y2=".5">
<stop offset="0" stop-color="#f6ebcf"/>
<stop offset=".6" stop-color="#ebdab2"/>
<stop offset="1" stop-color="#d8c291"/>
</linearGradient>
<clipPath id="owl-lid">
<circle r="11.4"/>
</clipPath>
</defs>"""

# One nine-second round: look one way, look the other, chirp twice with a hop. Breathing and blinking run beside it.
# The resting pose is the finished picture, for anyone who has motion switched off.
CSS = """.owl-hop,.owl-breathe,.owl-head,.owl-jaw,.owl-blink,.owl-look,.owl-wing,.owl-letter{transform-origin:0 0}
.owl-hop{animation:owl-hop 9s ease-in-out infinite}
.owl-breathe{animation:owl-breathe 3s ease-in-out infinite}
.owl-head{animation:owl-head 9s cubic-bezier(.4,0,.2,1) infinite}
.owl-look{animation:owl-look 9s ease-in-out infinite}
.owl-jaw{transform:scaleY(.62);animation:owl-jaw 9s ease-in-out infinite}
.owl-wing{animation:owl-wing 9s ease-in-out infinite}
.owl-blink{transform:translateY(-14px);animation:owl-blink 4.5s linear infinite}
.owl-letter{animation:owl-letter 9s ease-in-out infinite}
@keyframes owl-letter{0%,61%,66%,72%,79%,100%{transform:none}63%,69%,75%{transform:scale(1.008,.97)}}
@keyframes owl-breathe{50%{transform:scale(1.018,1.025)}}
@keyframes owl-head{0%,14%{transform:rotate(0)}20%,36%{transform:rotate(-17deg)}43%,56%{transform:rotate(0)}62%,82%{transform:rotate(11deg)}90%,100%{transform:rotate(0)}}
@keyframes owl-look{0%,12%{transform:none}17%,36%{transform:translate(1.6px,.8px)}43%,56%{transform:none}61%,82%{transform:translate(1.8px,-1px)}90%,100%{transform:none}}
@keyframes owl-jaw{0%,63%,69%,75%,100%{transform:scaleY(.62)}66%,72%{transform:scaleY(1.4)}}
@keyframes owl-wing{0%,62%,78%,100%{transform:rotate(0)}65%,70%,75%{transform:rotate(26deg)}67.5%,72.5%{transform:rotate(8deg)}}
@keyframes owl-hop{0%,61%,77%,100%{transform:none}63%{transform:translateY(1px) scale(1.03,.95)}66%,72%{transform:translateY(-6px) scale(.985,1.02)}69%,75%{transform:translateY(1px) scale(1.02,.97)}}
@keyframes owl-blink{0%,44%,50%,54%,60%,100%{transform:translateY(-14px)}46.5%,47.5%,56.5%,57.5%{transform:translateY(7.6px)}}
"""


def n(v):
    """A coordinate to one decimal place, to keep the file small."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def fluff(rnd, cx, cy, rx, ry, count, length, tone, sweep=.45, rings=6, width=1.0):
    """Down over an ellipse, laid ring by ring from the rim inwards, so the upper tufts cover the roots of the lower.

    tone(x, y, r) gives the shade at a point, as an index into TONES; r is 0 at the centre and 1 at the rim.
    sweep is how strongly the tufts hang downwards instead of pointing straight out.
    """
    out = []
    for ring in range(rings):
        hi = 1 - ring / rings
        lo = 1 - (ring + 1) / rings
        bins = {}
        m = int(count * (hi * hi - lo * lo)) + 6
        for _ in range(m):
            a = rnd.uniform(0, math.tau)
            r = math.sqrt(rnd.uniform(lo * lo, hi * hi))
            x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
            dx, dy = math.cos(a) * r, math.sin(a) * r + sweep
            d = math.hypot(dx, dy) or 1
            jitter = rnd.gauss(0, .32)
            dx, dy = dx / d, dy / d
            dx, dy = dx * math.cos(jitter) - dy * math.sin(jitter), dx * math.sin(jitter) + dy * math.cos(jitter)
            ln = length * rnd.uniform(.6, 1.25)
            bend = rnd.uniform(-.28, .28) * ln
            t = max(0, min(5, round(tone(x, y, r) + rnd.gauss(0, .75))))
            bins.setdefault(t, []).append(
                f"M{n(x)} {n(y)}q{n(dx*ln/2-dy*bend)} {n(dy*ln/2+dx*bend)} {n(dx*ln)} {n(dy*ln)}")
        for t in sorted(bins):
            w = width * (1.15 if t < 2 else 1)
            out.append(f'<path d="{"".join(bins[t])}" stroke="{TONES[t]}" stroke-width="{w:.2f}"/>')
    return '<g fill="none" stroke-linecap="round">' + "".join(out) + "</g>"


def foot(rnd, x):
    """A round, downy foot peeking out from under the belly; two soft creases are all that shows of the toes."""
    def tone(px, py, r):
        return 4.1 - (px - x) / 9 - (py - 4) / 3.6

    return (f'<ellipse cx="{x}" cy="9.4" rx="10.5" ry="2.6" fill="#3c2c14" opacity=".3"/>'
            f'<ellipse cx="{x}" cy="4" rx="9.6" ry="5.8" fill="#aaa193"/>'
            + fluff(rnd, x, 4, 9.6, 5.6, 300, 3.4, tone, sweep=.25, rings=5, width=.7)
            + f'<path d="M{x-3.2} 9.6Q{x-3.5} 7.6 {x-2.7} 6M{x+3.2} 9.6Q{x+3.5} 7.6 {x+2.7} 6" fill="none" stroke="#625b51" stroke-width=".9" stroke-linecap="round"/>')


def letters():
    """Three folded letters tied with string, the top one closed with wax: the 1750s had no envelopes."""
    rnd = random.Random(1753)

    def rough(x1, y1, x2, y2, steps=9, amount=.45):
        """A hand-cut edge."""
        return "".join(
            f"L{n(x1+(x2-x1)*k/steps)} {y1+(y2-y1)*k/steps+(rnd.uniform(-amount, amount) if k < steps else 0):.2f}"
            for k in range(1, steps + 1))

    def hatch(x1, x2, y, count, ln, dx):
        d = "".join(
            f"M{n(x1+(x2-x1)*k/count+rnd.uniform(-.3,.3))} {n(y)}l{n(dx)} {n(ln*rnd.uniform(.75,1.1))}"
            for k in range(count + 1))
        return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width=".45" stroke-linecap="round"/>'

    out = []
    # the shadow is ruled, as an engraver would lay it
    out.append('<path d="' + "".join(
        f"M{n(-50+k*2.5+rnd.uniform(-2,2))} {n(37.5+k*1.3)}H{n(68-k*4+rnd.uniform(-3,3))}" for k in range(5))
        + f'" stroke="{INK}" stroke-width=".55" opacity=".6"/>')
    # the two letters beneath: only their folded front edges and a sliver of the top show
    for x, y, w, turn, fill in ((3, 30, 53, .9, "#d9c496"), (-3, 24.5, 54, -1.4, "#e3d1a6")):
        out.append(
            f'<g transform="translate({x} {y}) rotate({turn})">'
            f'<path d="M{-w} -4{rough(-w, -4, w, -4)}Q{w+2} -1 {w} 5.6{rough(w, 5.6, -w, 5.6)}Q{-w-1.6} 2 {-w} -4Z" '
            f'fill="{fill}" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/>'
            f'<path d="M{-w+1} 2{rough(-w+1, 2, w-1, 1.6, 12, .3)}" fill="none" stroke="{INK}" stroke-width=".4" opacity=".75"/>'
            + hatch(w - 26, w - 1, .8, 17, 4.4, -1.4) + "</g>")
    # the top letter
    out.append(
        f'<path d="M-44 -5{rough(-44, -5, 45, -6)}{rough(45, -6, 55, 18.5, 5, .2)}Q56.6 21 55 24{rough(55, 24, -55, 25)}Q-57 22 -55 19.5{rough(-55, 19.5, -44, -5, 5, .2)}Z" '
        f'fill="url(#owl-paper)" stroke="{INK}" stroke-width="1" stroke-linejoin="round"/>'
        f'<path d="M-55 19.5{rough(-55, 19.5, 55, 18.5, 14, .35)}L55 24L-55 25Z" fill="#cdb684"/>'
        f'<path d="M-55 19.5{rough(-55, 19.5, 55, 18.5, 14, .35)}" fill="none" stroke="{INK}" stroke-width=".6"/>'
        # one end tucked into the other, and an old crease
        f'<path d="M-1 -5.6L0 19L55 18.5L45 -6Z" fill="#b99e68" opacity=".28"/>'
        f'<path d="M-1 -5.6L0 19" stroke="{INK}" stroke-width=".8"/>'
        f'<path d="M-29 -5L-35.5 19M-49 7.5L-.6 7M0 7L50 6.4" fill="none" stroke="#7c6437" stroke-width=".5" opacity=".7"/>')
    for k in range(9):  # shade beside the tucked end
        y = -4 + k * 2.6
        out.append(f'<path d="M{n(-.8+k*.09)} {n(y)}l{n(rnd.uniform(4,8))} -.2" stroke="{INK}" stroke-width=".4"/>')
    # the owlet's own shadow on the paper
    out.append('<path d="' + "".join(
        f"M{n(-33+k*3+rnd.uniform(-2,2))} {n(4+k*1.5)}H{n(41-k*2.4+rnd.uniform(-2,2))}" for k in range(6))
        + f'" stroke="{INK}" stroke-width=".5" opacity=".55"/>')
    out.append(hatch(30, 54, 19.4, 16, 4, -1.2))
    # string round the bundle, with its knot at the front edge
    for d, w, c in (("M-35.6 -5L-42.4 19.2Q-43.4 27 -42.4 35.5", 2, INK), ("M-35.6 -5L-42.4 19.2Q-43.4 27 -42.4 35.5", 1.1, "#a98a55")):
        out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
    bow = "M-42.6 20.5C-49 13 -54 17.5 -50.5 20.5C-48.5 22.2 -45 21.6 -42.6 20.5C-38 12.6 -32 15.4 -34 18.8C-35.4 21.2 -39.6 21.4 -42.6 20.5M-42.6 20.5Q-47 25 -46.6 31M-42.6 20.5Q-38 25 -37.4 29.4"
    out.append(f'<path d="{bow}" fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/><path d="{bow}" fill="none" stroke="#b8965c" stroke-width="1" stroke-linecap="round"/><circle cx="-42.6" cy="20.5" r="1.7" fill="#a98a55" stroke="{INK}" stroke-width=".6"/>')
    # wax, poured by hand and pressed with a small die, lying on the slope of the paper
    pts = []
    for k in range(40):
        a = math.tau * k / 40
        r = 9.4 + .8 * math.sin(3 * a + 1) + .6 * math.sin(5 * a + 2) + .35 * math.sin(7 * a)
        pts.append(f"{r*math.cos(a):.1f} {r*math.sin(a):.1f}")
    blob = "M" + "L".join(pts) + "Z"
    out.append(
        f'<g transform="translate(.4 16.4) scale(.94 .68)"><path d="{blob}" fill="#3c1408" opacity=".35" transform="translate(1 2.6)"/>'
        f'<path d="{blob}" fill="#6a120b" transform="translate(0 1.3)"/><path d="{blob}" fill="#8c1c13" stroke="#6a120b" stroke-width=".7"/>'
        f'<circle r="6.2" fill="#7c170f" stroke="#5a0f08" stroke-width=".8"/>'
        f'<path d="M0 4C-2.4 2 -4 .6 -3.9 -1.3C-3.7 -3.6 -.9 -3.8 0 -1.8C.9 -3.8 3.7 -3.6 3.9 -1.3C4 .6 2.4 2 0 4Z" fill="#560d07"/>'
        f'<path d="M-7.9 -3A8.4 8.4 0 0 1 -1 -8" fill="none" stroke="#cf5a4c" stroke-width="1.1" stroke-linecap="round" opacity=".85"/></g>')
    return ('<g transform="translate(0 37)"><g class="owl-letter"><g transform="translate(0 -37)">'
            + "".join(out) + "</g></g></g>")


def eye(x):
    """One eye. The lid rests above the eye, out of sight, and drops to blink."""
    return f"""<g transform="translate({x} -37)">
<circle r="12.6" fill="#3d3831" opacity=".55"/><circle r="11" fill="{INK}"/>
<circle r="9.7" fill="url(#owl-iris)"/>
<g class="owl-look"><circle r="6.1" fill="#120e0a"/><circle cx="-2.5" cy="-2.9" r="2.2" fill="#fffdf6"/><circle cx="2.3" cy="2.6" r="1" fill="#fffdf6" opacity=".75"/></g>
<path d="M-10.4 -3.4A11 11 0 0 1 10.4 -3.4Q0 -8.6 -10.4 -3.4Z" fill="#3d3831" opacity=".5"/>
<g clip-path="url(#owl-lid)"><g class="owl-blink"><rect x="-12" y="-24" width="24" height="24" fill="#c2baab"/><path d="M-12 -1Q0 5 12 -1L12 -3H-12Z" fill="#c2baab"/><path d="M-7 -12L-6 -5M-3 -13L-2.6 -4M2 -13L1.8 -4M6.4 -12L5.4 -5M-9 -8L-8 -3M9 -8L8 -3" stroke="#e6dfd1" stroke-width=".9" stroke-linecap="round"/><path d="M-12 -1Q0 5 12 -1" fill="none" stroke="{INK}" stroke-width="1.7"/></g></g>
</g>"""


def owlet(x, y):
    rnd = random.Random(1757)

    def head_tone(x, y, r):
        t = 3.2 - x / 42 - (y + 36) / 40            # lit from the upper left, as the card is
        for ex in (-19, 19):
            d = math.hypot(x - ex, y + 37)
            if d < 21:
                t += 1.5 * (1 - abs(d - 15) / 9) if d > 8 else 0   # pale discs round the eyes
        if abs(x) < 13 and -70 < y < -48:
            t -= 1.5 * (1 - abs(x) / 13)                         # a smudge down the brow
        if r > .86:
            t -= .3
        return max(1.1, t)

    def body_tone(x, y, r):
        t = 2.9 - x / 34 - (y + 40) / 60
        t += .9 * math.sin(y / 4.6 + math.sin(x / 6)) * (1 if y > -56 else .4)  # faint bars across the breast
        if y < -60:
            t -= 1.6                                             # shade under the chin
        return t

    def wing_tone(x, y, r):
        return 2.3 - x / 30 - (y - 18) / 40

    body = (f'<ellipse cx="0" cy="-37" rx="45" ry="36" fill="#968e81"/>'
            + fluff(rnd, 0, -37, 48, 36, 1250, 7.5, body_tone, sweep=.55, rings=9, width=.8))
    head = (f'<ellipse cx="0" cy="-34" rx="48" ry="39" fill="#9a9285"/>'
            + fluff(rnd, 0, -34, 50, 41, 1650, 8, head_tone, sweep=.1, rings=10, width=.8))
    # one wing, hanging from its shoulder at (0, 0); the other is its mirror image
    wing = ('<ellipse cx="0" cy="17" rx="9" ry="18" fill="#80786c"/>'
            + fluff(rnd, 0, 17, 10, 19, 260, 7, wing_tone, sweep=.9, rings=5, width=.8))
    # wisps that stand up from the crown
    wisps = "".join(
        f"M{n(x)} {n(-72+abs(x)*.16)}q{n(x*.1+rnd.uniform(-3,3))} {n(-6)} {n(x*.32+rnd.uniform(-3,3))} {n(-rnd.uniform(9,15))}"
        for x in [rnd.uniform(-24, 24) for _ in range(40)])
    toes = random.Random(1755)
    feet = foot(toes, -17) + foot(toes, 17)

    return DEFS + f"""<g transform="translate({x} {y})">
{letters()}
<g class="owl-hop">
{feet}
<g class="owl-breathe">{body}</g>
<g transform="translate(-41 -54) rotate(10)"><g class="owl-wing">{wing}</g></g>
<g transform="translate(41 -54) rotate(-10) scale(-1 1)"><g class="owl-wing">{wing}</g></g>
<g transform="translate(0 -58)"><g class="owl-head">
<path d="{wisps}" fill="none" stroke="#a0978a" stroke-width=".7" stroke-linecap="round"/>
{head}
{eye(-19)}{eye(19)}
<g transform="translate(0 -29)">
<g class="owl-jaw"><path d="M-8 2Q-8 13 0 17Q8 13 8 2Z" fill="#2a2a2c" stroke="{INK}" stroke-width=".8"/><path d="M-6.4 2Q-6 11.6 0 14.4Q6 11.6 6.4 2Z" fill="#c9706a"/></g>
<path d="M0 -10Q8.6 -6 8.2 4Q5 5.4 2.6 8.4Q1 13 0 14.6Q-1 13 -2.6 8.4Q-5 5.4 -8.2 4Q-8.6 -6 0 -10Z" fill="#33363a" stroke="{INK}" stroke-width=".9" stroke-linejoin="round"/>
<path d="M-3.4 -5.4Q-5.4 -2 -4.8 1.6" fill="none" stroke="#9aa3a8" stroke-width="1.6" stroke-linecap="round"/>
</g></g></g></g></g>"""
