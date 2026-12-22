"""Draw the README pictures. One drawing, two inks: dark lines for light pages, pale lines for dark ones."""
import math
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR = Path(sys.argv[1])
OUT = Path(sys.argv[2])
INKS = {
    "light": {"ink": "#17211f", "sea": "#0b7a75", "deep": "#075350", "thread": "#cf3a24", "rust": "#8f2314", "page": "#ffffff", "wash": "#dcebe8", "skin": "#ffffff", "line": "#17211f", "hair": "#17211f", "side": "#5d6f6b"},
    "dark": {"ink": "#efe7d8", "sea": "#3fb8ad", "deep": "#1f7a73", "thread": "#ff6b4d", "rust": "#b33d26", "page": "#0d1117", "wash": "#17302f", "skin": "#efe7d8", "line": "#0d1117", "hair": "#0d1117", "side": "#8f8878"},
}
FONTS = {w: TTFont(FONT_DIR / f"gfs-neohellenic-latin-{w}-normal.woff2") for w in (400, 700)}


def text(words, x, y, size, fill, weight=400, anchor="start"):
    """Set words as outlines, so the lettering looks the same on every machine."""
    font = FONTS[weight]
    glyphs, cmap, scale = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in words]
    step = {n: glyphs[n].width * (0.72 if n == "space" else 1) for n in names}
    width = sum(step[n] for n in names) * scale
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        glyphs[n].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += step[n] * scale
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def polar(cx, cy, r, degrees):
    a = math.radians(degrees)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def pt(p):
    return f"{p[0]:.1f} {p[1]:.1f}"


# ---------------------------------------------------------------- the mechanism

TEETH = 24
PITCH = 360 / TEETH
ROOT, WAVE = 204, 36
CONTACT = ROOT + WAVE * 0.8
SPAN = 4.5 * PITCH / 2          # half the angle between the two pallets
AXIS = -8                       # direction from the wheel to the pivot of the catch
SWING = 4.5
NEUTRAL = CONTACT + 3


def wave_ring(cx, cy, tip_angle):
    """A ring of running waves. Each crest is one tooth, leaning the way the wheel turns."""
    def at(u, v, k):
        return pt(polar(cx, cy, ROOT + WAVE * v, tip_angle + (1.03 - u - k) * PITCH))
    d = "M" + at(0, 0, 0)
    for k in range(TEETH):
        d += f"C{at(.26, .04, k)} {at(.44, .5, k)} {at(.56, .8, k)}"
        d += f"C{at(.68, 1.06, k)} {at(.92, 1.08, k)} {at(1.03, .8, k)}"
        d += f"C{at(1.07, .62, k)} {at(.97, .46, k)} {at(.89, .53, k)}"
        d += f"C{at(.96, .6, k)} {at(.9, .76, k)} {at(.8, .7, k)}"
        d += f"C{at(.68, .6, k)} {at(.7, .1, k)} {at(1, 0, k)}"
    return d + "Z"


def ring_hole(cx, cy, r):
    return f"M{cx - r} {cy}a{r} {r} 0 1 1 {2 * r} 0a{r} {r} 0 1 1 {-2 * r} 0Z"


def wheel(cx, cy, c, tip_angle):
    out = f'<path fill="{c["sea"]}" fill-rule="evenodd" d="{wave_ring(cx, cy, tip_angle)}{ring_hole(cx, cy, 168)}"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" stroke="{c["page"]}" stroke-width="2.5"/>'
    for k in range(5):
        a = tip_angle + 72 * k
        p = [polar(cx, cy, 34, a - 24), polar(cx, cy, 100, a - 4.2), polar(cx, cy, 150, a - 4), polar(cx, cy, 172, a - 9),
             polar(cx, cy, 172, a + 9), polar(cx, cy, 150, a + 4), polar(cx, cy, 100, a + 4.2), polar(cx, cy, 34, a + 24)]
        out += f'<path fill="{c["sea"]}" d="M{pt(p[0])}Q{pt(p[1])} {pt(p[2])}Q{pt(polar(cx, cy, 164, a - 5))} {pt(p[3])}L{pt(p[4])}Q{pt(polar(cx, cy, 164, a + 5))} {pt(p[5])}Q{pt(p[6])} {pt(p[7])}Z"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="46" fill="{c["sea"]}"/><circle cx="{cx}" cy="{cy}" r="37" fill="none" stroke="{c["page"]}" stroke-width="2.5"/>'
    return out


def pivot(cx, cy):
    return polar(cx, cy, NEUTRAL / math.cos(math.radians(SPAN)), AXIS)


def catch(cx, cy, c):
    """The two-armed catch, bent like a bow. Each arm stops one wave, then lets it go."""
    px, py = pivot(cx, cy)
    toward = math.radians(AXIS + 180)

    def at(x, y):             # x runs from the pivot to the wheel, y along the bow
        return pt((px + x * math.cos(toward) - y * math.sin(toward), py + x * math.sin(toward) + y * math.cos(toward)))

    def on(r, a, side):
        return at(r * math.cos(math.radians(a)), side * r * math.sin(math.radians(a)))
    d = ""
    for side in (1, -1):
        hit = polar(cx, cy, CONTACT, AXIS - side * SPAN)
        rho = math.dist((px, py), hit)
        tip = 90 - SPAN + 1
        outer, inner = (rho + 17, rho) if side == 1 else (rho, rho - 17)
        lead_out, lead_in = (tip + 5, tip) if side == 1 else (tip, tip + 5)
        there = (f"C{at(-27, side * 60)} {at(-34, side * 172)} {on(outer, 86, side)}Q{on(outer + 2, 74, side)} {on(outer, lead_out, side)}L{on(inner, lead_in, side)}"
                 f"Q{on(inner + 1, 70, side)} {on(inner - 3, 77, side)}C{at(8, side * (inner - 6))} {at(-2, side * 70)} {at(23, 0)}")
        d += f"M{at(-24, 0)}{there}Z"
    return f'<path fill="{c["thread"]}" d="{d}"/>'


def loom_weight(x, y, w, h, fill, hole):
    return (f'<path fill="{fill}" d="M{x - w * .28} {y}h{w * .56}q{w * .06} 0 {w * .08} {h * .08}l{w * .14} {h * .84}q0 {h * .08} {-w * .1} {h * .08}h{-w * .8}q{-w * .1} 0 {-w * .1} {-h * .08}l{w * .14} {-h * .84}q{w * .02} {-h * .08} {w * .08} {-h * .08}z"/>'
            f'<circle cx="{x}" cy="{y + h * .2}" r="{w * .07}" fill="{hole}"/>')


# ---------------------------------------------------------------- the figures

def ship(c):
    """Odysseus's ship, waterline at y = 0, heading right."""
    i, p, s = c["ink"], c["page"], c["sea"]
    o = ""
    for k in range(8):
        x = -58 + k * 18
        o += f'<path d="M{x} -20L{x - 26} 30" stroke="{i}" stroke-width="3.6" stroke-linecap="round"/>'
    # stays, mast and yard
    o += f'<path d="M0 -196L-98 -84M0 -196L100 -76" stroke="{i}" stroke-width="2" fill="none"/>'
    o += f'<path fill="{i}" d="M-3.5 -206h7l1.5 166h-10z"/><path fill="{i}" d="M-86 -189q86 -8 172 0v5q-86 -7 -172 0z"/><circle cx="0" cy="-208" r="5" fill="{i}"/>'
    # sail
    o += f'<path fill="{s}" d="M-78 -181Q0 -188 78 -181C98 -150 98 -112 84 -82C52 -94 -36 -94 -66 -82C-56 -112 -58 -150 -78 -181Z"/>'
    o += f'<g fill="none" stroke="{p}" stroke-width="2.2">'
    for u in (-3, -2, -1, 1, 2, 3):
        x0, x1, bulge = u * 19.5, 8 + u * 19, 14 + u * 2.2
        o += f'<path d="M{x0} -184.5Q{x0 + bulge} -140 {x1} -90"/>'
    o += '</g>'
    # hull
    o += (f'<path fill="{i}" d="M-90 -36C-116 -46 -128 -72 -117 -101C-114 -110 -101 -111 -97 -101C-94 -93 -101 -88 -105 -91'
          f'C-109 -72 -98 -56 -72 -50L66 -46C86 -46 95 -58 96 -86C96 -92 106 -93 107 -86C107 -62 107 -44 113 -29L142 -15L113 -5'
          f'C88 8 -46 10 -72 3C-90 -4 -97 -20 -90 -36Z"/>')
    o += f'<path d="M-84 -38L104 -34" stroke="{p}" stroke-width="2.4"/><path d="M-80 -30L100 -27" stroke="{p}" stroke-width="1.4"/>'
    o += f'<path d="M84 -14Q95 -25 107 -14Q95 -6 84 -14Z" fill="{p}"/><circle cx="96" cy="-14.5" r="4" fill="{i}"/>'
    # rowers' shields
    for k in range(6):
        x = -48 + k * 20
        o += f'<circle cx="{x}" cy="-50" r="8.6" fill="{i}" stroke="{p}" stroke-width="2"/><circle cx="{x}" cy="-50" r="2.4" fill="{p}"/>'
    # Odysseus at the steering oar, in his pointed cap
    o += (f'<path fill="{i}" d="M-96 -52L-92 -76Q-90 -86 -82 -87Q-73 -87 -71 -78L-68 -52Z"/>'
          f'<path d="M-76 -80L-62 -70L-70 -61" stroke="{i}" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
          f'<path fill="{i}" d="M-90 -99Q-90 -92 -84 -90L-84 -84L-76 -84L-76 -89Q-71 -90 -71 -94L-68.500 -96L-71 -100Z"/>'
          f'<path fill="{i}" d="M-93 -99Q-88 -118 -78 -119Q-72 -112 -69 -101Z"/>'
          f'<path d="M-68 -64L-112 14" stroke="{i}" stroke-width="4.5" stroke-linecap="round"/><path fill="{i}" d="M-106 0L-112 24L-122 28L-118 2Z"/>')
    return o


def penelope(c):
    """Penelope on her stool, facing left. Floor at y = 0. Her fist closes on the thread at (-124, -216)."""
    i, p, r = c["ink"], c["page"], c["thread"]
    skin = f'fill="{c["skin"]}" stroke="{c["line"]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
    o = ""
    # stool and footstool
    o += f'<path fill="{i}" d="M-22 -122H92V-108H-22Z"/><path d="M-10 -108L-18 0M80 -108L90 0" stroke="{i}" stroke-width="9"/><path d="M-14 -52H84" stroke="{i}" stroke-width="5"/>'
    o += f'<path fill="{i}" d="M-106 -22H-30V-13H-106Z"/><path d="M-96 -13V0M-40 -13V0" stroke="{i}" stroke-width="8"/>'
    # feet
    o += f'<path {skin} d="M-74 -46C-78 -38 -92 -34 -103 -30Q-108 -24 -100 -24H-52V-46Z"/>'
    # gown: lap, knees and falling folds
    o += (f'<path fill="{i}" d="M4 -262C-18 -250 -24 -226 -20 -196C-18 -178 -22 -168 -34 -164C-58 -160 -80 -156 -90 -142C-98 -128 -92 -84 -84 -36'
          f'L-44 -36C-42 -66 -40 -88 -34 -108L88 -108C96 -140 88 -186 74 -222C66 -246 40 -268 4 -262Z"/>')
    o += f'<g stroke="{p}" stroke-width="2.2" fill="none"><path d="M-82 -126Q-78 -82 -73 -48M-71 -134Q-66 -86 -62 -48M-59 -138Q-54 -92 -52 -48"/><path d="M-86 -47L-43 -47" stroke-width="3"/></g>'
    # mantle, over the head and down the back
    o += (f'<path fill="{r}" d="M-14 -352C6 -366 38 -356 44 -326C48 -306 54 -290 72 -262C94 -226 102 -164 96 -108L58 -108C62 -150 50 -196 30 -222'
          f'C16 -240 8 -256 10 -276C12 -300 6 -318 -8 -326C-18 -332 -22 -344 -14 -352Z"/>')
    o += f'<path d="M36 -330C42 -300 56 -282 68 -258C84 -224 90 -170 86 -108M22 -262C46 -232 66 -190 70 -108" stroke="{p}" stroke-width="2.2" fill="none"/>'
    # face, then hair bound with a ribbon
    o += (f'<path {skin} d="M-24 -334C-27 -328 -29 -322 -31 -316L-38 -304Q-38 -300 -31 -300L-32 -295L-29 -292L-31 -288'
          f'C-31 -280 -24 -277 -14 -279C-12 -272 -12 -266 -16 -258C-6 -250 8 -252 16 -262C10 -274 8 -286 8 -296C8 -312 -4 -322 -24 -334Z"/>')
    o += f'<path fill="{c["hair"]}" stroke="{i}" stroke-width="2" stroke-linejoin="round" d="M-27 -331C-28 -346 -8 -356 8 -343C22 -330 22 -304 13 -282C6 -284 5 -294 4 -302C0 -307 -4 -308 -8 -306C-10 -318 -16 -326 -27 -331Z"/>'
    o += f'<path d="M-20 -346Q-4 -334 4 -303" stroke="{r}" stroke-width="3" fill="none"/>'
    o += f'<path d="M-27 -315Q-21 -320 -15 -315" stroke="{c["line"]}" stroke-width="2.2" fill="none"/><circle cx="-21.5" cy="-313.5" r="2.3" fill="{c["line"]}"/>'
    # raised arm and fist, sleeve, then the resting arm
    o += (f'<path {skin} d="M-8 -238C-24 -218 -42 -206 -58 -202C-76 -203 -92 -208 -104 -212L-108 -196C-92 -190 -72 -184 -56 -184C-34 -186 -8 -204 10 -222Z"/>')
    o += f'<path {skin} d="M-106 -214C-112 -223 -128 -224 -131 -217C-135 -213 -134 -209 -131 -207C-135 -204 -134 -199 -130 -197C-124 -192 -112 -192 -107 -195Z"/><path d="M-131 -207H-120M-129 -215L-117 -216" stroke="{c["line"]}" stroke-width="2.2" stroke-linecap="round"/>'
    o += f'<path fill="{i}" d="M10 -256C-10 -252 -26 -232 -28 -218C-20 -206 -8 -200 4 -200C18 -212 26 -236 10 -256Z"/><path d="M-26 -219Q-16 -204 3 -203" stroke="{p}" stroke-width="2.2" fill="none"/>'
    o += (f'<path {skin} d="M22 -204C24 -188 18 -176 4 -170C-14 -164 -36 -160 -54 -160Q-64 -158 -60 -152Q-40 -146 -18 -150C10 -152 34 -160 42 -180Z"/>')
    return o


def loom(c, left, right, top, floor):
    i, p, r = c["ink"], c["page"], c["thread"]
    o = f'<path fill="{i}" d="M{left - 7} {top - 36}h14V{floor}h-14zM{right - 7} {top - 36}h14V{floor}h-14z"/>'
    x0, x1 = left + 20, right - 20
    n = 17
    step = (x1 - x0) / (n - 1)
    cloth = top + 150
    for k in range(n):
        x = x0 + k * step
        o += f'<path d="M{x:.1f} {cloth}V{floor - 78 + (k % 2) * 8}" stroke="{i}" stroke-width="1.8"/>'
    o += f'<path fill="{r}" d="M{x0 - 4:.1f} {top + 8}H{x1 + 4:.1f}V{cloth}H{x0 - 4:.1f}Z"/>'
    # woven bands: waves, then a key, so his sea is in her cloth
    band = top + 40
    w = (x1 - x0 + 8) / 7
    d = ""
    for k in range(7):
        bx = x0 - 4 + k * w
        d += f"M{bx:.1f} {band + 21}C{bx + w * .5:.1f} {band + 21} {bx + w * .25:.1f} {band - 2} {bx + w * .62:.1f} {band - 2}C{bx + w * .98:.1f} {band - 2} {bx + w * .96:.1f} {band + 13} {bx + w * .66:.1f} {band + 10}"
    o += f'<path d="{d}" fill="none" stroke="{p}" stroke-width="3"/><path d="M{x0 - 4:.1f} {band + 22}H{x1 + 4:.1f}M{x0 - 4:.1f} {band - 10}H{x1 + 4:.1f}" stroke="{p}" stroke-width="2.2"/>'
    kb = top + 84
    q = (x1 - x0 + 8) / 9
    d = f"M{x0 - 4:.1f} {kb + 24}"
    for k in range(9):
        d += f"v-24h{q * .8:.1f}v17h{-q * .42:.1f}v-8M{x0 - 4 + k * q:.1f} {kb + 24}h{q:.1f}"
    o += f'<path d="{d}" fill="none" stroke="{p}" stroke-width="2.6"/><path d="M{x0 - 4:.1f} {kb + 32}H{x1 + 4:.1f}" stroke="{p}" stroke-width="2.2"/>'
    for k in range(9):
        bx = x0 + (k + .5) * (x1 - x0) / 9
        o += f'<path d="M{bx - 6:.1f} {kb + 52}l6 -9l6 9l-6 9z" fill="{p}"/>'
    # beam, heddle rod
    o += f'<rect x="{left - 40}" y="{top - 10}" width="{right - left + 80}" height="18" rx="9" fill="{i}"/>'
    o += f'<rect x="{left - 24}" y="{cloth + 44}" width="{right - left + 48}" height="9" rx="4.5" fill="{i}"/>'
    for k in range(9):
        o += loom_weight(x0 + k * (x1 - x0) / 8, floor - 84, 20, 34, i, p)
    return o


def ball(x, y, r, c):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["thread"]}"/><g fill="none" stroke="{c["page"]}" stroke-width="{r * .09:.1f}">'
    for k in (-.55, -.2, .15, .5):
        o += f'<path d="M{x - r * .8:.1f} {y + r * k:.1f}Q{x:.1f} {y + r * (k - .55):.1f} {x + r * .8:.1f} {y + r * (k + .1):.1f}"/>'
    o += f'<path d="M{x - r * .3:.1f} {y - r * .9:.1f}Q{x + r * .5:.1f} {y:.1f} {x - r * .1:.1f} {y + r * .9:.1f}"/></g>'
    return o


# ---------------------------------------------------------------- plate one: the machine

def machine(c):
    W, H, FLOOR = 1280, 730, 694
    cx, cy = 400, 446
    px, py = pivot(cx, cy)
    ink, sea, red = c["ink"], c["sea"], c["thread"]
    tip = AXIS + SPAN
    period = 2.6
    css = (f".w{{transform-origin:{cx}px {cy}px;animation:w {period}s linear infinite}}"
           f".k{{transform-origin:{px:.1f}px {py:.1f}px;transform:rotate({SWING}deg);animation:k {period / 2}s ease-in-out infinite alternate}}"
           f".s{{transform-origin:{cx}px {cy - 190}px;animation:s {period / 2}s ease-in-out infinite alternate}}"
           f"@keyframes w{{0%,21%{{transform:rotate(0)}}29%,71%{{transform:rotate({-PITCH / 2}deg)}}79%,100%{{transform:rotate({-PITCH}deg)}}}}"
           f"@keyframes k{{from{{transform:rotate({SWING}deg)}}to{{transform:rotate({-SWING}deg)}}}}"
           "@keyframes s{from{transform:rotate(2.2deg) translateY(2px)}to{transform:rotate(-2.6deg) translateY(-3px)}}"
           "@media(prefers-reduced-motion:reduce){.w,.k,.s{animation:none}}")
    o = f"<style>{css}</style>"
    # the working lines a maker leaves in
    lines = ""
    for side in (1, -1):
        hx, hy = polar(cx, cy, NEUTRAL, AXIS + side * SPAN)
        lines += f"M{cx} {cy}L{hx:.1f} {hy:.1f}L{px:.1f} {py:.1f}"
        ux, uy = (cx - hx) / NEUTRAL * 14, (cy - hy) / NEUTRAL * 14
        d = math.dist((hx, hy), (px, py))
        vx, vy = (px - hx) / d * 14, (py - hy) / d * 14
        lines += f"M{hx + ux:.1f} {hy + uy:.1f}l{vx:.1f} {vy:.1f}l{-ux:.1f} {-uy:.1f}"
    o += f'<path d="M{cx - 285} {cy}H{cx + 60}M{cx} {cy - 60}V{FLOOR + 14}M{cx} {cy}L{pt(polar(cx, cy, 390, AXIS))}" stroke="{ink}" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="22 6 4 6"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{ROOT + WAVE + 14}" fill="none" stroke="{ink}" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="22 6 4 6"/>'
    o += f'<path d="M60 {FLOOR + 2}H1244" stroke="{ink}" stroke-width="5"/>'
    # stand
    o += f'<path fill="{ink}" d="M{cx - 8} {cy}h16l4 {FLOOR - cy - 14}h26v14h-76v-14h26z"/>'
    o += f'<g class="s"><g transform="translate({cx - 4} {cy - 208})">{ship(c)}</g></g>'
    o += f'<g class="w">{wheel(cx, cy, c, tip)}</g>'
    o += f'<path d="{lines}" stroke="{ink}" stroke-opacity=".55" stroke-width="1.5" fill="none"/>'
    # the drive: a weight shaped like home
    rx = cx - 46
    o += f'<path d="M{rx} {cy}V{cy + 66}" stroke="{ink}" stroke-width="4"/>'
    o += f'<path fill="{ink}" d="M{rx - 34} {cy + 92}L{rx} {cy + 62}L{rx + 34} {cy + 92}H{rx + 28}V{cy + 138}H{rx - 28}V{cy + 92}Z"/><path fill="{c["page"]}" d="M{rx - 8} {cy + 138}V{cy + 116}a8 8 0 0 1 16 0V{cy + 138}Z"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="11" fill="{ink}"/><circle cx="{cx}" cy="{cy}" r="3.5" fill="{c["page"]}"/>'
    # loom, bracket, catch, pendulum
    L, R, T = 800, 1000, 262
    o += loom(c, L, R, T, FLOOR)
    o += f'<path d="M{L} {py:.1f}H{px:.1f}M{L} {py + 72:.1f}L{px + 14:.1f} {py + 4:.1f}" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    # the thread: from the catch, over the beam, to her hand
    pw = (1146, FLOOR)
    hand = (pw[0] - 122, pw[1] - 210)
    o += (f'<path d="M{px + 15:.1f} {py:.1f}V{T - 30}Q{px + 15:.1f} {T - 44} {px + 30:.1f} {T - 44}H{R + 26}Q{R + 40} {T - 44} {R + 39} {T - 28}L{hand[0]} {hand[1]}'
          f'C{hand[0] - 6} {hand[1] + 90} {hand[0] + 6} {FLOOR - 60} {hand[0] - 2} {FLOOR}Q{hand[0] - 4} {FLOOR + 11} {hand[0] - 18} {FLOOR + 11}'
          f'H654Q640 {FLOOR + 11} 640 {FLOOR + 25}V{H}" fill="none" stroke="{red}" stroke-width="4.5" stroke-linejoin="round"/>')
    bob = py + 176
    o += f'<g class="k"><path d="M{px:.1f} {py + 126:.1f}V{bob}" stroke="{red}" stroke-width="7"/>{loom_weight(px, bob - 6, 58, 78, red, c["page"])}{catch(cx, cy, c)}<circle cx="{px:.1f}" cy="{py:.1f}" r="21" fill="{red}"/></g>'
    o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="{ink}"/><circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{c["page"]}"/>'
    o += f'<g transform="translate({pw[0]} {pw[1]})">{penelope(c)}</g>'
    # lettering
    o += text("Mythopraxis", 612, 116, 108, ink, 700)
    o += text("Use stories to build your agents.", 616, 172, 41, ink)
    o += text("Odysseus", 40, 134, 40, sea, 700) + text("keeps going.", 40, 172, 34, ink)
    o += text("Penelope", 1096, 272, 40, red, 700) + text("says when.", 1096, 310, 34, ink)
    return svg(W, H, "Mythopraxis: Odysseus keeps going, Penelope says when",
               "A working clock mechanism. Odysseus's ship rides on a wheel whose teeth are waves. Penelope, sitting at her loom, "
               "holds the thread that works a red catch, which stops the wheel and lets one wave through at a time.", o)


# ---------------------------------------------------------------- plate two: one agent, taken apart

LEAN = (0.40, 0.23)       # how a flat face turns toward us
SHAFT = (0.975, -0.12)    # the way the parts slide off


def solid(name, face, back, x, y, depth, scale=1.0):
    """Give a flat drawing thickness: a stack of its silhouette behind the finished face."""
    m = f"matrix({LEAN[0] * scale:.3f} {LEAN[1] * scale:.3f} 0 {scale:.3f} {x:.1f} {y:.1f})"
    o = f'<defs><g id="{name}" transform="{m}">{back}</g></defs>'
    steps = int(depth / .8)
    for k in range(steps, 0, -1):
        o += f'<use href="#{name}" x="{SHAFT[0] * k * .8:.1f}" y="{SHAFT[1] * k * .8:.1f}"/>'
    return o + f'<g transform="{m}">{face}</g>'


def ratchet(c, n=10, r=60, h=15):
    d = ""
    for k in range(n):
        a = 360 / n * k
        d += ("M" if k == 0 else "L") + pt(polar(0, 0, r, a)) + "L" + pt(polar(0, 0, r + h, a + 360 / n * .86))
    return d + "Z" + ring_hole(0, 0, 20)


def apart(c):
    W, H = 1280, 566
    ink, sea, red, page = c["ink"], c["sea"], c["thread"], c["page"]
    xs = [150, 420, 655, 860, 1085]
    o = ""

    def ay(x):                # the height of the thread at x
        return 244 + (x - 640) * SHAFT[1] / SHAFT[0]

    def thread(x0, x1):
        return f'<path d="M{x0} {ay(x0):.1f}L{x1} {ay(x1):.1f}" stroke="{red}" stroke-width="4.5"/>'
    o += thread(xs[4] + 20, W)
    # 5: the owner's rules, a slab with writing on it
    w, h = 116, 142
    slab = f"M{-w} {-h}H{w}V{h}H{-w}Z"
    marks = "".join(f'<path d="M{-w + 32} {y}H{w - 32 - cut}" stroke="{page}" stroke-width="11" stroke-linecap="round"/>' for y, cut in ((-104, 0), (-70, 48), (-36, 16), (36, 0), (70, 62), (104, 24)))
    marks += f'<circle r="15" fill="{page}"/>'
    o += solid("e", f'<path fill="{ink}" d="{slab}"/>{marks}', f'<path fill="{c["side"]}" d="{slab}"/>', xs[4], ay(xs[4]), 34)
    o += thread(xs[3], xs[4])
    # 4: the alarm
    bx, by = xs[3], ay(xs[3])
    o += (f'<path d="M{bx} {by - 6}v26" stroke="{ink}" stroke-width="8"/><circle cx="{bx}" cy="{by}" r="11" fill="none" stroke="{ink}" stroke-width="7"/>'
          f'<ellipse cx="{bx}" cy="{by + 133}" rx="66" ry="17" fill="{c["side"]}"/><circle cx="{bx + 6}" cy="{by + 146}" r="15" fill="{red}"/>'
          f'<path fill="{ink}" d="M{bx - 66} {by + 133}C{bx - 46} {by + 112} {bx - 48} {by + 78} {bx - 40} {by + 52}C{bx - 34} {by + 26} {bx - 16} {by + 18} {bx} {by + 18}'
          f'C{bx + 16} {by + 18} {bx + 34} {by + 26} {bx + 40} {by + 52}C{bx + 48} {by + 78} {bx + 46} {by + 112} {bx + 66} {by + 133}A66 17 0 0 1 {bx - 66} {by + 133}Z"/>'
          f'<path d="M{bx - 45} {by + 74}A60 12 0 0 0 {bx + 45} {by + 74}M{bx - 48} {by + 88}A60 12 0 0 0 {bx + 48} {by + 88}" fill="none" stroke="{page}" stroke-width="2.5"/>')
    for k in (0, 1):
        g = 84 + k * 18
        o += f'<path d="M{bx - g} {by + 92 - k * 8}q-9 24 0 {46 + k * 16}M{bx + g} {by + 92 - k * 8}q9 24 0 {46 + k * 16}" stroke="{red}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += thread(xs[2], xs[3] - 13)
    # 3: the tiebreak, a ratchet that only turns one way
    r = ratchet(c)
    o += solid("c", f'<path fill="{red}" fill-rule="evenodd" d="{r}"/><circle r="38" fill="none" stroke="{page}" stroke-width="4"/>', f'<path fill="{c["rust"]}" fill-rule="evenodd" d="{r}"/>', xs[2], ay(xs[2]), 26, 1.05)
    pawl = "M-10 -132a16 16 0 1 1 26 14L4 -74L-22 -66L-14 -112Z"
    o += solid("p", f'<path fill="{sea}" d="{pawl}"/><circle cx="4" cy="-127" r="5" fill="{page}"/>', f'<path fill="{c["deep"]}" d="{pawl}"/>', xs[2] + 4, ay(xs[2]), 20, 1.05)
    o += thread(xs[1], xs[2])
    # 2: the check, straight off the machine
    px, py = pivot(0, 0)
    turn = f'transform="rotate({-AXIS}) translate({-px:.1f} {-py:.1f})"'
    dark = {**c, "thread": c["rust"]}
    k = f'<g {turn}>{catch(0, 0, c)}</g><circle r="13" fill="{ink}"/>'
    o += solid("b", k, f'<g {turn}>{catch(0, 0, dark)}</g>', xs[1] + 30, ay(xs[1] + 30), 26, .92)
    o += thread(xs[0], xs[1] + 30)
    # 1: the drive
    face = wheel(0, 0, c, 6)
    back = f'<path fill="{c["deep"]}" fill-rule="evenodd" d="{wave_ring(0, 0, 6)}{ring_hole(0, 0, 168)}"/>' + wheel(0, 0, {**c, "sea": c["deep"], "page": c["deep"]}, 6).split("/>", 2)[2]
    o += solid("a", face + f'<circle r="13" fill="{ink}"/>', back, xs[0], ay(xs[0]), 30, .66)
    o += thread(0, xs[0])
    names = ["The drive", "The check", "The tiebreak", "The alarm", "Your rules"]
    at = [150, 425, 662, 870, 1098]
    for n, (name, x) in enumerate(zip(names, at, strict=True), 1):
        o += text(str(n), x, 508, 42, [sea, red, red, ink, ink][n - 1], 700, "middle") + text(name, x, 550, 34, ink, 400, "middle")
    return svg(W, H, "One agent, taken apart",
               "Five parts threaded on one red line: the wave wheel, numbered 1, the drive; the red catch, 2, the check; a ratchet that turns one way, "
               "3, the tiebreak; a bell, 4, the alarm; and a slab of writing, 5, your rules.", o)


# ---------------------------------------------------------------- plate three: the cast, still on its frame

def owl(c):
    i, p, r = c["ink"], c["page"], c["thread"]
    o = f'<path fill="{i}" d="M-46 -64C-50 -84 -20 -84 0 -70C20 -84 50 -84 46 -64C62 -24 54 42 22 70L-14 70C-52 48 -62 -22 -46 -64Z"/>'
    o += f'<circle cx="-20" cy="-42" r="18" fill="{p}"/><circle cx="20" cy="-42" r="18" fill="{p}"/><circle cx="-19" cy="-42" r="9" fill="{i}"/><circle cx="19" cy="-42" r="9" fill="{i}"/>'
    o += f'<path fill="{r}" d="M0 -38l8 13l-8 14l-8 -14z"/>'
    for row, n in enumerate((3, 4, 3)):
        for k in range(n):
            x = (k - (n - 1) / 2) * 17 - 4
            o += f'<path d="M{x - 5:.1f} {6 + row * 15}q5 9 10 0" fill="none" stroke="{p}" stroke-width="3" stroke-linecap="round"/>'
    o += f'<path d="M47 -30C44 6 34 40 14 66" fill="none" stroke="{p}" stroke-width="3"/>'
    o += f'<path d="M-14 70v12M-4 70v12M8 70v12M18 70v12" stroke="{r}" stroke-width="6" stroke-linecap="round"/>'
    return o


def horse(c):
    i, p, r = c["ink"], c["page"], c["thread"]
    o = f'<path fill="{i}" d="M-84 66H80V76H-84Z"/><path fill="{i}" d="M-52 10H-28L-32 68H-52ZM36 10H62L64 68H44Z"/>'
    o += (f'<path fill="{i}" d="M-58 -10L-46 -58L-52 -78L-40 -72L-34 -82C-10 -74 -2 -50 0 -30H58Q72 -28 70 -8L64 22H-50Q-60 16 -58 -10Z"/>'
          f'<path fill="{i}" d="M-44 -72L-88 -44Q-92 -34 -82 -30L-46 -40Z"/><path d="M66 -22Q88 -14 82 28" stroke="{i}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    o += f'<path d="M-34 -76C-14 -66 -8 -48 -6 -30" stroke="{p}" stroke-width="3" fill="none"/><circle cx="-56" cy="-54" r="3.5" fill="{p}"/>'
    o += f'<path d="M-54 -6H66M-54 8H-8M34 8H66" stroke="{p}" stroke-width="2.5"/><path fill="{r}" d="M-2 -8H28V18H-2Z"/><circle cx="21" cy="5" r="2.5" fill="{p}"/>'
    for x in (-56, 54):
        o += f'<circle cx="{x}" cy="76" r="15" fill="{i}" stroke="{p}" stroke-width="3"/><circle cx="{x}" cy="76" r="4" fill="{p}"/>'
    return o


def thread_ball(c):
    return ball(0, 0, 66, c)


def wing(c):
    i, p, s, r = c["ink"], c["page"], c["sea"], c["thread"]
    o = ""
    for row, (n, reach, wide, fill) in enumerate(((8, 158, 13, i), (7, 108, 12, s), (5, 66, 11, i))):
        for k in range(n):
            a = 12 + k * (76 / (n - 1)) + row * 2
            ln = reach * (1 - .045 * k)
            o += (f'<path transform="translate(-70 -52) rotate({a:.1f})" fill="{fill}" stroke="{p}" stroke-width="2.5" d="M0 {-wide * .5}C{ln * .5:.1f} {-wide * 1.200:.1f} {ln * .9:.1f} {-wide:.1f} {ln:.1f} 2'
                  f'C{ln * .85:.1f} {wide * .9:.1f} {ln * .4:.1f} {wide:.1f} 0 {wide * .5}Z"/>')
    o += f'<path d="M-78 -60C-40 -84 10 -86 72 -40" stroke="{i}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M-60 -76l8 18M-30 -84l5 18M2 -82l1 18" stroke="{r}" stroke-width="6"/>'
    return o


def lens(c):
    i, p, r = c["ink"], c["page"], c["thread"]
    o = f'<path d="M34 34L78 78" stroke="{i}" stroke-width="20" stroke-linecap="round"/><path d="M40 40L50 50" stroke="{c["sea"]}" stroke-width="20"/>'
    o += f'<circle cx="-14" cy="-16" r="60" fill="{c["wash"]}" stroke="{i}" stroke-width="12"/>'
    o += f'<path fill="{r}" d="M-28 -52C-14 -58 -2 -44 -6 -24C-8 -14 -8 -8 -10 -2L-32 -2C-30 -16 -42 -44 -28 -52ZM-32 6L-11 6C-12 22 -30 24 -32 6Z"/>'
    o += f'<path d="M-32 -34L-6 -34M-32 -20L-7 -20" stroke="{c["wash"]}" stroke-width="4"/><path d="M12 -52Q28 -40 30 -20" stroke="{p}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return o


def lamp(c):
    i, p, s, r = c["ink"], c["page"], c["sea"], c["thread"]
    o = f'<path fill="{s}" d="M44 -92A38 38 0 1 0 76 -36A31 31 0 1 1 44 -92Z"/>'
    o += f'<path fill="{r}" d="M-76 -12C-92 -30 -74 -40 -76 -62C-60 -48 -52 -28 -64 -12Z"/>'
    o += (f'<path fill="{i}" d="M-84 -4C-60 -6 -50 14 -30 6C-14 -4 26 -4 40 8C52 18 40 48 12 54L20 70H-24L-14 54C-52 48 -54 16 -84 6Z"/>'
          f'<path d="M36 12C70 -8 84 30 30 40" stroke="{i}" stroke-width="8" fill="none"/><path fill="{i}" d="M-14 0Q4 -20 22 0ZM-1 -14a5 5 0 1 1 10 0z"/>')
    o += f'<path d="M-40 20C-14 10 20 10 40 20M-32 34C-10 26 18 26 34 34" stroke="{p}" stroke-width="3" fill="none"/>'
    return o


def windmill(c):
    i, p, s, r = c["ink"], c["page"], c["sea"], c["thread"]
    o = f'<path fill="{i}" d="M-26 -18L-42 80H42L26 -18Q0 -44 -26 -18Z"/><path fill="{p}" d="M-10 80V60a10 10 0 0 1 20 0V80Z"/><path fill="{p}" d="M-6 14h12v14h-12z"/>'
    for a in (22, 112, 202, 292):
        o += (f'<g transform="translate(0 -22) rotate({a})"><path fill="{s}" stroke="{p}" stroke-width="2.5" d="M4 -16H26V-84H4Z"/><path d="M4 -33H26M4 -50H26M4 -67H26M15 -16V-84" stroke="{p}" stroke-width="2.5"/>'
              f'<path d="M0 0V-88" stroke="{i}" stroke-width="7" stroke-linecap="round"/></g>')
    return o + f'<circle cx="0" cy="-22" r="9" fill="{r}"/>'


def anvil(c):
    i, p, s, r = c["ink"], c["page"], c["sea"], c["thread"]
    o = f'<path fill="{i}" d="M-88 10H64V30C40 34 26 40 24 54L42 66V80H-46V66L-28 54C-28 38 -72 40 -88 10Z"/><path d="M-60 21H54" stroke="{p}" stroke-width="3"/>'
    o += f'<g transform="translate(2 -34) rotate(-32)"><path fill="{s}" d="M-7 -6H7L9 78H-9Z" transform="rotate(-62)"/><path fill="{i}" stroke="{p}" stroke-width="3" d="M-20 -34H20V34H-20Z"/></g>'
    o += f'<path d="M-44 -6L-62 -22M-30 -14L-38 -36M-52 4L-78 -2" stroke="{r}" stroke-width="6" stroke-linecap="round"/>'
    return o


def horn(c):
    i, p, r = c["ink"], c["page"], c["thread"]
    o = f'<path fill="{i}" d="M-78 40C-40 74 34 66 48 -22L30 -44L74 -74L82 -22C84 66 -10 118 -86 52Q-88 42 -78 40Z"/>'
    o += f'<path fill="{c["sea"]}" stroke="{p}" stroke-width="3" d="M24 -46L78 -86L88 -26L46 -20Z"/>'
    o += f'<path d="M-46 56L-56 74M-20 62L-22 82M8 56L16 76M30 38L46 54" stroke="{p}" stroke-width="4"/>'
    o += f'<path d="M12 -62Q22 -84 46 -92M-6 -68Q10 -104 50 -112" stroke="{r}" stroke-width="6" fill="none" stroke-linecap="round" transform="translate(-4 14)"/>'
    return o


def scales(c):
    i, p, s, r = c["ink"], c["page"], c["sea"], c["thread"]
    o = f'<path d="M0 -78V76" stroke="{i}" stroke-width="10"/><path fill="{i}" d="M-34 72H34V82H-34Z"/><path d="M-70 -54Q0 -72 70 -54" stroke="{i}" stroke-width="9" fill="none" stroke-linecap="round"/><circle cy="-80" r="9" fill="{r}"/>'
    for x in (-68, 68):
        o += f'<path d="M{x} -54L{x - 24} 22M{x} -54L{x + 24} 22" stroke="{i}" stroke-width="3"/><path fill="{i}" d="M{x - 30} 20H{x + 30}Q{x + 24} 42 {x} 42Q{x - 24} 42 {x - 30} 20Z"/>'
    o += f'<path fill="{s}" d="M-66 18C-88 -8 -78 -34 -58 -44C-50 -24 -52 0 -62 18Z"/><path d="M-64 18Q-66 -10 -60 -36" stroke="{p}" stroke-width="2.5" fill="none"/>'
    o += f'<path fill="{r}" d="M68 16C46 0 50 -18 60 -16Q66 -15 68 -8Q70 -15 76 -16C86 -18 90 0 68 16Z"/>'
    return o


CAST = [
    (owl, "Athena", "plans before she moves"), (horse, "Cassandra", "sees it coming"), (thread_ball, "Ariadne", "plans the way back"),
    (wing, "Daedalus", "knows the limits"), (lens, "Sherlock Holmes", "looks, then decides"),
    (horn, "Heimdall", "hears trouble first"), (lamp, "Scheherazade", "earns your attention"), (windmill, "Sancho Panza", "says what he sees"),
    (anvil, "Hephaestus", "makes it to last"), (scales, "Thoth", "keeps a true record"),
]


def cast(c):
    W, H = 1280, 690
    ink = c["ink"]
    x = [136 + 252 * k for k in range(5)]
    # Ariadne's thread, paid out between the rows and out of the picture
    o = (f'<path d="M700 142C726 176 766 160 766 200V318Q766 332 752 332H26Q12 332 12 346V654Q12 668 26 668H626Q640 668 640 682V{H}" '
         f'fill="none" stroke="{c["thread"]}" stroke-width="4.5" stroke-linecap="round"/>')
    for k, (draw, name, does) in enumerate(CAST):
        row = k // 5
        cx, cy = x[k % 5], (104, 458)[row]
        o += f'<g transform="translate({cx} {cy})">{draw(c)}</g>'
        ty = (246, 598)[row]
        o += text(name, cx, ty, 32, ink, 700, "middle") + text(does, cx, ty + 33, 25.5, ink, 400, "middle")
    return svg(W, H, "Ten of the cast", "Ten characters shown as parts: " + "; ".join(f"{n} {d}" for _, n, d in CAST) + ".", o)


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc>{body}</svg>\n')


PLATES = {"machine": machine, "apart": apart, "cast": cast}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, plate in PLATES.items():
        for theme, inks in INKS.items():
            target = OUT / f"{name}-{theme}.svg"
            target.write_text(plate(inks), encoding="utf-8")
            print(target, target.stat().st_size)
