"""Generate the SVG assets for the GitHub profile README.

Usage:  python3 scripts/generate_assets.py assets
Edit the text in the functions below, then re-run to regenerate every image.
"""
import os
import sys
from xml.sax.saxutils import escape as esc

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"

# ---------- design tokens (GitHub dark palette, so cards blend into the page) ----------
BG = "#0d1117"
PANEL = "#161b22"
LINE = "#30363d"
TEXT = "#e6edf3"
MUTED = "#9198a1"
DIM = "#6e7681"
BLUE = "#58a6ff"
CYAN = "#39c5cf"
VIOLET = "#a371f7"
GREEN = "#3fb950"
AMBER = "#d29922"
ROSE = "#f778ba"

MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


GLASS_FILL = "url(#glass)"
GLASS_STROKE = "url(#glassStroke)"


GAP = 40  # transparent space above a card that holds the connector from the previous section


def connector(w):
    """Dot-matrix pipe that links this card to the one above, so sections read as one flow."""
    x = w / 2
    return (f'<line x1="{x}" y1="0" x2="{x}" y2="{GAP}" stroke="{LINE}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0 7"/>'
            f'<line x1="{x}" y1="0" x2="{x}" y2="{GAP}" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" '
            f'stroke-dasharray="0 7" stroke-opacity=".9" class="drip"/>'
            f'<circle cx="{x}" cy="{GAP}" r="4.5" fill="{BG}" stroke="{BLUE}" stroke-width="1.6"/>'
            f'<circle cx="{x}" cy="{GAP}" r="1.8" fill="{BLUE}" class="pulse"/>')


def port(w, h):
    """Half-ring on a card's bottom edge where the next connector leaves."""
    return f'<circle cx="{w/2}" cy="{h}" r="4.5" fill="{BG}" stroke="{BLUE}" stroke-width="1.6"/>'


def svg(w, h, body, top=0):
    if top:
        body = connector(w) + f'<g transform="translate(0 {top})">{body}</g>'
    H = h + top
    return f"""<svg width="{w}" height="{H}" viewBox="0 0 {w} {H}" fill="none" xmlns="http://www.w3.org/2000/svg">
<style>
  .mono {{ font-family: {MONO}; }}
  .sans {{ font-family: {SANS}; }}
  .flow {{ stroke-dasharray: 4 6; animation: dash 1.6s linear infinite; }}
  .pulse {{ animation: pulse 3s ease-in-out infinite; }}
  .rise {{ animation: rise .9s ease-out both; }}
  .wave {{ animation: wave 4.5s ease-in-out infinite; }}
  .shine {{ animation: shine 5s ease-in-out infinite; }}
  @keyframes shine {{ 0%,60%,100% {{ opacity: 1; }} 75% {{ opacity: .5; }} }}
  .ld {{ animation: ld 1.6s ease-in-out infinite; }}
  .nudge {{ animation: nudge 1.8s ease-in-out infinite; }}
  .drip {{ animation: drip 1.4s linear infinite; }}
  @keyframes drip {{ 0% {{ stroke-dashoffset: 0; opacity: .2; }} 50% {{ opacity: 1; }} 100% {{ stroke-dashoffset: -14; opacity: .2; }} }}
  @keyframes dash {{ to {{ stroke-dashoffset: -20; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .4; }} 50% {{ opacity: 1; }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes wave {{ 0%,55%,100% {{ opacity: 1; }} 70% {{ opacity: .22; }} }}
  @keyframes ld {{ 0%,100% {{ opacity: .2; }} 40% {{ opacity: 1; }} }}
  @keyframes nudge {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(3px); }} }}
</style>
<defs>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".075"/><stop offset="1" stop-color="#ffffff" stop-opacity=".02"/>
  </linearGradient>
  <linearGradient id="glassStroke" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity=".22"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".06"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity=".12"/>
  </linearGradient>
  <pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">
    <circle cx="7" cy="7" r=".9" fill="#ffffff" fill-opacity=".07"/>
  </pattern>
  <filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{min(60, max(30, min(w, h) * .22)):.0f}"/></filter>
  <filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="16"/></filter>
  <clipPath id="card"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14"/></clipPath>
</defs>
{body}
</svg>
"""


def frame(w, h, orbs=None):
    """Dark card + dot-matrix texture + slowly drifting blurred colour orbs (the glass backdrop)."""
    if orbs is None:
        orbs = [(w * .12, h * .15, BLUE), (w * .88, h * .9, VIOLET)]
    r = min(130, max(40, min(w, h) * .38))
    s = f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{BG}"/>'
    s += '<g clip-path="url(#card)">'
    for k, (ox, oy, col) in enumerate(orbs):
        dx = 40 if k % 2 == 0 else -40
        s += (f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="{r:.0f}" fill="{col}" fill-opacity=".28" filter="url(#blur)">'
              f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dx/3:.0f};0 0" '
              f'dur="{16 + k*5}s" repeatCount="indefinite"/></circle>')
    s += f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#dots)"/></g>'
    s += f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" stroke="{GLASS_STROKE}"/>'
    return s


def glass(x, y, w, h, rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{GLASS_FILL}" stroke="{GLASS_STROKE}"/>'


def text(x, y, s, size=12, fill=TEXT, cls="sans", weight=400, anchor="start", ls=0):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}">{esc(s)}</text>')


def head(x, y, label, title, color=BLUE, anchor="start"):
    """Section heading: small coloured eyebrow label + title."""
    return (text(x, y, label, 11, color, weight=700, ls=2.2, anchor=anchor)
            + text(x, y + 30, title, 22, TEXT, weight=700, anchor=anchor))


def loader(cx, cy, color, n=5, gap=10):
    """Minimal dot-matrix loading wave."""
    s = ""
    for k in range(n):
        s += (f'<circle cx="{cx + (k - (n-1)/2) * gap:.0f}" cy="{cy}" r="2.2" fill="{color}" class="ld" '
              f'style="animation-delay:{k*.16:.2f}s"/>')
    return s


def chip(x, y, label, color, size=11.5, h=26):
    w = int(len(label) * size * 0.56 + 26)
    s = (glass(x, y, w, h, 7)
         + f'<circle cx="{x+12}" cy="{y+h/2}" r="3" fill="{color}"/>'
         + text(x + 21, y + h / 2 + size * 0.36, label, size, TEXT, weight=500))
    return s, w + 6


def chips(x, y, labels, color):
    out = ""
    for lab in labels:
        c, w = chip(x, y, lab, color)
        out += c
        x += w + 4
    return out


def node(x, y, w, h, title, sub, color, size=13):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{BG}" fill-opacity=".55"/>' + glass(x, y, w, h, 9)
         + f'<rect x="{x}" y="{y+10}" width="3" height="{h-20}" rx="1.5" fill="{color}"/>')
    if sub:
        s += text(x + w / 2, y + h / 2 - 1, title, size, TEXT, weight=600, anchor="middle")
        s += text(x + w / 2, y + h / 2 + 15, sub, 10.5, MUTED, anchor="middle")
    else:
        s += text(x + w / 2, y + h / 2 + size * .36, title, size, TEXT, weight=600, anchor="middle")
    return s


def packet(path, color, dur, begin=0, r=2.5):
    return (f'<circle r="{r}" fill="{color}" opacity="0"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')


def wire(path, color, opacity=.55):
    return f'<path d="{path}" stroke="{color}" stroke-width="1.3" stroke-opacity="{opacity}" class="flow"/>'


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
    print("wrote", name)


# =====================================================================
# HERO — name, headline, a blueprint sketch, and the "about" spec sheet
# =====================================================================
def tspans(x, y, parts, size, weight=400, cls="sans"):
    inner = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{weight}" xml:space="preserve">{inner}</text>'


import math

# ---------------------------------------------------------------------
# Dot-matrix pixel helpers
# ---------------------------------------------------------------------
GW, GH = 48, 28          # grid size of the animation display


class Canvas:
    """A frame of lit dots: {(x, y): colour}."""

    def __init__(self):
        self.px = {}

    def dot(self, x, y, c):
        if 0 <= x < GW and 0 <= y < GH:
            self.px[(int(x), int(y))] = c

    def clear(self, x, y):
        self.px.pop((int(x), int(y)), None)

    def rect(self, x0, y0, x1, y1, c):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                self.dot(x, y, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x = round(x0 + (x1 - x0) * i / n)
            y = round(y0 + (y1 - y0) * i / n)
            for dx in range(t):
                self.dot(x + dx, y, c)

    def disc(self, cx, cy, r, c):
        for x in range(int(cx - r) - 1, int(cx + r) + 2):
            for y in range(int(cy - r) - 1, int(cy + r) + 2):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    self.dot(x, y, c)


SKIN = "#c9d1d9"
FURN = "#484f58"
LAPTOP = BLUE
KEYHIT = "#ffffff"
MUG = AMBER
STEAM = "#8b949e"
CODE = [GREEN, CYAN, VIOLET, BLUE, GREEN, CYAN]
ZZ = VIOLET

# Layout (side view, person on the left facing right)
DESK_Y = 17                 # desk surface row
KB_X0, KB_X1 = 25, 34       # laptop base / keyboard
HINGE = (34, 16)
MUG_X = 30                  # mug stands beside the laptop on the far side, so the base hides its bottom


def furniture(c):
    c.rect(18, DESK_Y, 45, DESK_Y, FURN)          # desk top
    c.rect(20, DESK_Y + 1, 20, 27, FURN)          # desk legs
    c.rect(43, DESK_Y + 1, 43, 27, FURN)
    c.rect(3, 19, 11, 19, FURN)                   # seat
    c.rect(3, 9, 3, 19, FURN)                     # chair back
    c.rect(7, 20, 7, 27, FURN)                    # chair leg


def legs(c):
    c.rect(8, 17, 16, 18, SKIN)                   # thigh
    c.rect(15, 19, 16, 26, SKIN)                  # shin
    c.rect(15, 26, 18, 26, SKIN)                  # foot


def body_upright(c):
    c.disc(9, 5, 2.6, SKIN)                       # head
    c.clear(11, 4)                                # eye
    c.rect(7, 9, 9, 17, SKIN)                     # torso


def body_lean(c):
    """Leaning in towards the screen while working."""
    for dx in range(3):
        c.line(7 + dx, 17, 9 + dx, 9, SKIN)      # torso tilted forward
    c.disc(12.5, 5.5, 2.6, SKIN)                  # head pushed forward
    c.clear(14, 6)                                # eye looking down at the screen


def body_asleep(c):
    c.line(7, 17, 12, 12, SKIN, 2)                # torso leaning forward
    c.line(8, 17, 13, 12, SKIN)
    c.line(12, 12, 14, 15, SKIN)                  # upper arm down to the desk
    c.rect(13, 15, 18, 16, SKIN)                  # folded arms on the desk
    c.disc(16, 11.8, 2.4, SKIN)                   # head resting on the arms
    c.clear(17, 12)                               # closed eye (a dash)
    c.clear(18, 12)


def laptop(c, state, glow=False):
    c.rect(KB_X0, 16, KB_X1, 16, LAPTOP)          # base / keyboard
    hx, hy = HINGE
    if state == "closed":
        c.rect(KB_X0, 15, KB_X1, 15, LAPTOP)
    elif state == "half":
        c.line(hx, 15, hx - 6, 10, LAPTOP)
    else:
        c.line(hx, 15, hx + 2, 6, LAPTOP)         # open screen, tilted back (same weight as the base)


def mug(c, x=MUG_X, y=13):
    """Mug: 3 wide x 4 tall, handle on the side facing the person."""
    c.rect(x, y, x + 2, y + 3, MUG)
    c.dot(x - 1, y + 1, MUG)
    c.dot(x - 1, y + 2, MUG)


def steam(c, phase, x, y):
    pts = [(0, 0), (1, -2), (0, -4)] if phase == 0 else [(1, 0), (0, -2), (1, -4)]
    for dx, dy in pts:
        c.dot(x + dx, y + dy, STEAM)


def arm_type(c, key):
    """Leaning pose: elbow bent, forearm sloping down to the keys, one finger taps `key`."""
    c.line(11, 10, 13, 14, SKIN)                  # upper arm
    if key is None:                               # finger lifted between taps
        c.line(13, 14, 25, 14, SKIN)
    else:
        c.line(13, 14, key - 1, 15, SKIN)         # forearm + hand resting on the keyboard
        c.dot(key, 15, SKIN)                      # fingertip on the key
        c.dot(key, 16, KEYHIT)                    # key lights up


def arm_reach(c):
    c.line(11, 10, 13, 14, SKIN)
    c.line(13, 14, MUG_X - 2, 14, SKIN)           # hand closes on the mug handle


def arm_drink(c):
    c.line(9, 10, 12, 13, SKIN)                   # elbow out
    c.line(12, 13, 12, 7, SKIN)                   # forearm up to the face
    mug(c, 12, 4)


def code(c, n, cursor=False):
    widths = [7, 5, 9, 4, 8, 6]
    for i in range(n):
        ind = 1 if i in (1, 2, 4) else 0
        c.rect(37 + ind, 2 + i * 2, 37 + ind + widths[i], 2 + i * 2, CODE[i])
    if cursor:
        i = n
        c.dot(37 + (1 if i in (1, 2, 4) else 0), 2 + i * 2, KEYHIT)


def zee(c, x, y):
    c.rect(x, y, x + 3, y, ZZ)
    c.dot(x + 2, y + 1, ZZ)
    c.dot(x + 1, y + 2, ZZ)
    c.rect(x, y + 3, x + 3, y + 3, ZZ)


def day_frames():
    """[(canvas, seconds, phase)] — open laptop, code, coffee, sleep, repeat."""
    F = []

    def f(sec, phase, pose="rest", lap="open", key=None, lines=0, cursor=False, cup="desk", st=None, zs=()):
        c = Canvas()
        furniture(c)
        if cup == "desk":
            mug(c)
            if st is not None:
                steam(c, st, MUG_X + 1, 11)
        laptop(c, lap)
        legs(c)
        if pose == "sleep":
            body_asleep(c)
        elif pose in ("type", "reach"):
            body_lean(c)
            arm_type(c, key) if pose == "type" else arm_reach(c)
        else:
            body_upright(c)
            if pose == "rest":
                c.line(9, 10, 11, 14, SKIN)
                c.line(11, 14, 16, 15, SKIN)
            elif pose in ("type", "reach"):
                pass
            elif pose == "drink":
                arm_drink(c)
                c.clear(11, 4)
                if st is not None:
                    steam(c, st, 13, 2)
        code(c, lines, cursor)
        for zx, zy in zs:
            zee(c, zx, zy)
        F.append((c, sec, phase))

    # 1. booting up — lid opens
    f(.9, 0, lap="closed", st=0)
    f(.2, 0, lap="half", st=1)
    f(.4, 0, st=0, cursor=True)
    # 2. shipping code — fingers hit keys, lines appear
    keys = [26, 28, 25, 27, 26, 28]
    n = 0
    for i in range(12):
        if i % 2 == 1:
            n += 1
        f(.17, 1, pose="type", key=keys[i % 6], lines=n, st=(i // 2) % 2)
        f(.09, 1, pose="type", key=None, lines=n, cursor=(i % 4 < 2), st=(i // 2) % 2)
    f(.45, 1, lines=6, cursor=True, st=0)
    # 3. coffee break — reach for the mug, sip, put it back
    f(.4, 2, pose="reach", lines=6, st=1)
    f(.6, 2, pose="drink", lines=6, cup="hand", st=0)
    f(.6, 2, pose="drink", lines=6, cup="hand", st=1)
    f(.4, 2, pose="reach", lines=6)
    f(.3, 2, lines=6)
    # 4. recharging — lid closes, head down, Zzz
    f(.25, 3, lap="half")
    f(.3, 3, pose="sleep", lap="closed")
    zpos = [(21, 8), (26, 4), (31, 0)]
    for zs in ([zpos[0]], zpos[:2], zpos, zpos[1:], [zpos[2]], []):
        f(.5, 3, pose="sleep", lap="closed", zs=zs)
    return F


def day_loop(px, py, pw, ph):
    """Glass panel with the animated dot-matrix 'a day in my life' loop."""
    frames = day_frames()
    total = sum(sec for _, sec, _ in frames)
    sp, r = 6.8, 2.3
    gx = px + (pw - (GW - 1) * sp) / 2
    gy = py + 46
    s = glass(px, py, pw, ph, 14)
    s += text(px + 18, py + 28, "while (true) {", 11.5, MUTED, cls="mono")
    # status that changes with the phase
    phases = ["booting up", "shipping code", "coffee break", "recharging"]
    pcol = [BLUE, GREEN, AMBER, VIOLET]
    starts, t = [], 0.0
    for _, sec, ph_ in frames:
        starts.append((t, ph_))
        t += sec
    spans = {}
    for (t0, ph_), (_, sec, _) in zip(starts, frames):
        a, b_ = spans.get(ph_, (t0, t0))
        spans[ph_] = (min(a, t0), max(b_, t0 + sec))

    def show(a, b_):
        ka, kb = a / total, b_ / total
        if ka <= 0:
            return f'values="1;0" keyTimes="0;{kb:.4f}"'
        if kb >= .9999:
            return f'values="0;1" keyTimes="0;{ka:.4f}"'
        return f'values="0;1;0" keyTimes="0;{ka:.4f};{kb:.4f}"'

    for k, name in enumerate(phases):
        a, b_ = spans[k]
        s += (f'<g opacity="{1 if a == 0 else 0}">'
              f'<circle cx="{px+pw-118}" cy="{py+24}" r="3.5" fill="{pcol[k]}" class="pulse"/>'
              + text(px + pw - 108, py + 28, name, 11.5, pcol[k], cls="mono", weight=600)
              + f'<animate attributeName="opacity" calcMode="discrete" {show(a, b_)} dur="{total:.2f}s" repeatCount="indefinite"/></g>')
    # LED background
    s += (f'<pattern id="led" x="{gx - sp/2:.1f}" y="{gy - sp/2:.1f}" width="{sp}" height="{sp}" patternUnits="userSpaceOnUse">'
          f'<circle cx="{sp/2}" cy="{sp/2}" r="{r*.75:.2f}" fill="#ffffff" fill-opacity=".06"/></pattern>')
    s += f'<rect x="{gx - sp/2:.1f}" y="{gy - sp/2:.1f}" width="{GW*sp:.1f}" height="{GH*sp:.1f}" fill="url(#led)"/>'
    # static dots shared by every frame, drawn once
    common = set(frames[0][0].px.items())
    for c, _, _ in frames[1:]:
        common &= set(c.px.items())
    for (x, y), col in sorted(common):
        s += f'<circle cx="{gx + x*sp:.1f}" cy="{gy + y*sp:.1f}" r="{r}" fill="{col}"/>'
    t = 0.0
    for c, sec, _ in frames:
        dots = "".join(f'<circle cx="{gx + x*sp:.1f}" cy="{gy + y*sp:.1f}" r="{r}" fill="{col}"/>'
                       for (x, y), col in sorted(set(c.px.items()) - common))
        s += (f'<g opacity="{1 if t == 0 else 0}">{dots}'
              f'<animate attributeName="opacity" calcMode="discrete" {show(t, t + sec)} dur="{total:.2f}s" repeatCount="indefinite"/></g>')
        t += sec
    s += text(px + 18, py + ph - 16, "}", 11.5, MUTED, cls="mono")
    # phase progress dots
    for k in range(4):
        a, b_ = spans[k]
        cx = px + pw - 70 + k * 16
        s += f'<circle cx="{cx}" cy="{py+ph-20}" r="3" fill="#ffffff" fill-opacity=".12"/>'
        s += (f'<circle cx="{cx}" cy="{py+ph-20}" r="3" fill="{pcol[k]}" opacity="{1 if a == 0 else 0}">'
              f'<animate attributeName="opacity" calcMode="discrete" {show(a, b_)} dur="{total:.2f}s" repeatCount="indefinite"/></circle>')
    return s


# ---------------------------------------------------------------------
# 5x7 dot-matrix font for the name
# ---------------------------------------------------------------------
FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    " ": ["....."] * 7,
}


def dot_text(x, y, s, sp=6.4, r=2.85, color=TEXT):
    """LED-sign text: lit dots shimmer in a wave, unlit cells stay faintly visible."""
    out, col0 = "", 0
    for ch in s:
        glyph = FONT[ch]
        for gy, row in enumerate(glyph):
            for gx, cell in enumerate(row):
                cx, cy = x + (col0 + gx) * sp, y + gy * sp
                if cell == "#":
                    out += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{color}" class="shine" '
                            f'style="animation-delay:{(col0 + gx) * .05:.2f}s"/>')
                else:
                    out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*.6:.2f}" fill="#ffffff" fill-opacity=".06"/>'
        col0 += 6
    return out


def hero():
    W, H = 1000, 672
    b = frame(W, H)

    # --- headline block
    b += '<g class="rise">'
    b += text(56, 96, "SOFTWARE ENGINEER", 12, BLUE, weight=700, ls=3)
    b += dot_text(58, 124, "AJAY KUMAR S")
    b += tspans(56, 226, [("Building scalable ", MUTED), ("distributed systems", TEXT)], 22)
    b += tspans(56, 256, [("and ", MUTED), ("AI-powered", TEXT), (" products that hold up", MUTED)], 22)
    b += tspans(56, 286, [("in production.", MUTED)], 22)
    b += f'<rect x="56" y="312" width="44" height="3" rx="1.5" fill="url(#accent)"/>'
    b += "</g>"
    b += day_loop(590, 72, 360, 276)

    # --- divider
    b += f'<line x1="56" y1="370" x2="944" y2="370" stroke="#ffffff" stroke-opacity=".08"/>'

    # --- about (left)
    b += text(56, 414, "ABOUT", 11, BLUE, weight=700, ls=2.2)
    para = ["I'm an Information Science undergraduate at MSRIT",
            "Bangalore. I like designing distributed, event-driven",
            "backends and bringing LLMs into real products, with",
            "a focus on clean architecture, reliability and",
            "performance."]
    for i, line in enumerate(para):
        b += text(56, 448 + i * 26, line, 16, MUTED)
    b += text(56, 590, "Always up for a good system-design conversation.", 14, TEXT, weight=500)

    # --- spec sheet (right)
    sx, sw = 560, 384
    b += text(sx, 414, "AT A GLANCE", 11, BLUE, weight=700, ls=2.2)
    b += glass(sx - 16, 430, sw + 32, 212, 12)
    rows = [
        ("Education", "B.Tech, Information Science", "MSRIT Bangalore", BLUE),
        ("CGPA", "9.32 / 10", "", GREEN),
        ("Focus", "Distributed systems & applied AI", "Microservices · Kafka · RAG", AMBER),
        ("Currently", "Scalable backends & RAG pipelines", "", VIOLET),
    ]
    y = 436
    for lab, val, sub, col in rows:
        rh = 46 if sub else 34
        if y > 436:
            b += f'<line x1="{sx}" y1="{y}" x2="{sx+sw}" y2="{y}" stroke="#ffffff" stroke-opacity=".07"/>'
        b += f'<circle cx="{sx+4}" cy="{y+21}" r="3" fill="{col}" class="pulse" style="animation-delay:{(y-436)/80:.1f}s"/>'
        b += text(sx + 18, y + 25, lab, 13, DIM, weight=500)
        b += text(sx + 112, y + 25, val, 14, TEXT, weight=600)
        if sub:
            b += text(sx + 112, y + 43, sub, 12.5, MUTED)
        y += rh + 10
    write("header.svg", svg(W, H, b + port(W, H)))
# =====================================================================
# ARCHITECTURE — tech stack as a layered system design
# =====================================================================
def architecture():
    W, H = 1000, 660
    b = frame(W, H)
    b += head(W / 2, 48, "TECH STACK", "How I build systems", anchor="middle")
    b += text(W / 2, 104, "From the first request to the database — the tools I reach for at every layer.", 14, MUTED, anchor="middle")
    LX, X0, X1, Y0, STEP, NH, gap = 56, 214, 944, 136, 70, 48, 12
    tiers = [
        ("CLIENT", "what users touch", CYAN, [("Web Client", "React · Next.js"), ("REST APIs", "JSON over HTTP"), ("Auth", "JWT tokens")]),
        ("EDGE", "routing & discovery", BLUE, [("API Gateway", "Spring Cloud"), ("Service Discovery", "Eureka")]),
        ("SERVICES", "business logic", BLUE, [("Spring Boot", "Java"), ("FastAPI", "Python · async"), ("Node / Express", "TypeScript")]),
        ("MESSAGING", "async & events", AMBER, [("Apache Kafka", "event streams"), ("RabbitMQ", "task queues")]),
        ("AI / ML", "intelligence layer", VIOLET, [("LangChain", "agents & chains"), ("RAG", "retrieval"), ("Vector Search", "embeddings"), ("LLM APIs", "OpenAI")]),
        ("DATA", "state & storage", GREEN, [("PostgreSQL", "relational"), ("MongoDB", "documents"), ("Redis", "cache"), ("Hibernate / JPA", "ORM")]),
    ]
    spine = 194
    top, bot = Y0 + NH / 2, Y0 + (len(tiers) - 1) * STEP + NH / 2
    b += f'<line x1="{spine}" y1="{top}" x2="{spine}" y2="{bot}" stroke="{LINE}" stroke-width="2"/>'
    path = f"M{spine} {top} V{bot}"
    b += f'<path d="{path}" stroke="{BLUE}" stroke-width="2" stroke-opacity=".5" class="flow"/>'
    b += packet(path, CYAN, 4.5, 0, 4)
    for i, (name, desc, col, items) in enumerate(tiers):
        y = Y0 + i * STEP
        b += text(LX, y + 21, name, 11, col, weight=700, ls=1.8)
        b += text(LX, y + 38, desc, 12, DIM)
        b += f'<circle cx="{spine}" cy="{y+NH/2}" r="6" fill="{BG}" stroke="{col}" stroke-width="2"/>'
        b += f'<circle cx="{spine}" cy="{y+NH/2}" r="2.2" fill="{col}" class="pulse" style="animation-delay:{i*.4:.1f}s"/>'
        b += f'<line x1="{spine+6}" y1="{y+NH/2}" x2="{X0}" y2="{y+NH/2}" stroke="{LINE}"/>'
        n = len(items)
        w = (X1 - X0 - gap * (n - 1)) / n
        for j, (t, sub) in enumerate(items):
            b += node(X0 + j * (w + gap), y, w, NH, t, sub, col, 13)
    # platform + languages
    y = Y0 + len(tiers) * STEP + 12
    b += f'<line x1="56" y1="{y-14}" x2="944" y2="{y-14}" stroke="#ffffff" stroke-opacity=".08"/>'
    for k, (lab, col, items) in enumerate([("PLATFORM", ROSE, ["Docker", "AWS (EC2, S3)", "GitHub Actions", "Git", "CI / CD"]),
                                           ("LANGUAGES", CYAN, ["Java", "Python", "TypeScript", "JavaScript", "SQL", "C"])]):
        yy = y + 10 + k * 40
        b += text(LX, yy + 17, lab, 11, col, weight=700, ls=1.8)
        b += chips(X0, yy, items, col)
    write("architecture.svg", svg(W, H, b + port(W, H), top=GAP))


# =====================================================================
# PROJECT CARDS
# =====================================================================
def project(fname, title, tagline, bullets, stack, diagram, link_hint):
    W, H = 1000, 324
    b = frame(W, H)
    b += text(40, 46, "FEATURED PROJECT", 11, BLUE, weight=700, ls=2.2)
    b += text(40, 84, title, 28, TEXT, weight=800)
    b += text(40, 108, tagline, 14, MUTED)
    yy = 148
    for h1, body in bullets:
        b += f'<circle cx="45" cy="{yy-5}" r="3" fill="{GREEN}" class="pulse" style="animation-delay:{(yy-148)/60:.1f}s"/>'
        b += text(58, yy, h1, 14, TEXT, weight=600)
        b += text(58, yy + 19, body, 12.5, MUTED)
        yy += 46
    b += chips(40, 278, stack, BLUE)
    px, py, pw, ph = 524, 40, 436, 240
    b += glass(px, py, pw, ph, 12)
    b += text(px + 16, py + 26, link_hint, 10.5, DIM, weight=700, ls=1.6)
    b += diagram
    write(fname, svg(W, H, b + port(W, H), top=GAP))


def hv(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    return f"M{x1:.0f} {y1:.0f} H{mx:.0f} V{y2:.0f} H{x2:.0f}"


def msr_diagram():
    nh = 40
    C = {"client": (540, 140, 78), "api": (642, 140, 84), "rag": (752, 82, 92), "mq": (752, 140, 92), "cache": (752, 198, 92),
         "llm": (868, 82, 78), "work": (868, 140, 78), "pg": (868, 198, 78)}
    lab = {"client": ("Client", "Next.js", CYAN), "api": ("API", "Express", BLUE), "rag": ("RAG", "FastAPI", VIOLET),
           "mq": ("RabbitMQ", "events", AMBER), "cache": ("Redis", "cache", GREEN), "llm": ("LLM", "LangChain", VIOLET),
           "work": ("Workers", "analytics", AMBER), "pg": ("Postgres", "storage", GREEN)}
    r = lambda k: (C[k][0] + C[k][2], C[k][1] + nh / 2)
    l = lambda k: (C[k][0], C[k][1] + nh / 2)
    s = pk = ""
    for i, (a, z, col) in enumerate([("client", "api", CYAN), ("api", "rag", VIOLET), ("api", "mq", AMBER), ("api", "cache", GREEN),
                                     ("rag", "llm", VIOLET), ("mq", "work", AMBER), ("cache", "pg", GREEN)]):
        p = hv(*r(a), *l(z))
        s += wire(p, col)
        pk += packet(p, col, 1.8, i * .25)
    for k, (x, y, w) in C.items():
        t, sub, col = lab[k]
        s += node(x, y, w, nh, t, sub, col, 12)
    return s + pk


def job_diagram():
    nh = 40
    s = pk = ""
    mids = lambda y: y + nh / 2
    for i, (p, col) in enumerate([
        (hv(616, mids(140), 640, mids(140)), CYAN),
        (hv(736, mids(140), 760, mids(82)), BLUE), (hv(736, mids(140), 760, mids(140)), BLUE), (hv(736, mids(140), 760, mids(198)), BLUE),
        (hv(848, mids(82), 870, 112), AMBER), (hv(848, mids(140), 870, 140), AMBER), (hv(848, mids(198), 870, 168), AMBER),
    ]):
        s += wire(p, col)
        pk += packet(p, col, 1.6, i * .25)
    s += wire(f"M688 140 V{82+nh}", BLUE)
    s += node(540, 140, 76, nh, "Client", "web", CYAN, 12)
    s += node(640, 140, 96, nh, "Gateway", "Spring Cloud", BLUE, 12)
    s += node(640, 82, 96, nh, "Eureka", "discovery", BLUE, 12)
    s += node(760, 82, 88, nh, "auth-svc", "JWT", BLUE, 12)
    s += node(760, 140, 88, nh, "job-svc", "Spring Boot", BLUE, 12)
    s += node(760, 198, 88, nh, "apply-svc", "Spring Boot", BLUE, 12)
    s += node(870, 82, 76, 116, "Kafka", "3 brokers", AMBER, 12)
    s += node(870, 210, 76, 30, "Postgres", "", GREEN, 11.5)
    s += wire(f"M908 198 V210", GREEN)
    return s + pk


# =====================================================================
# SMALL PIECES
# =====================================================================
def banner(fname, label, title, color=BLUE, w=1000, h=100):
    b = frame(w, h, [(w * .3, 0, color), (w * .7, h, BLUE)])
    b += head(w / 2, 36, label, title, color, anchor="middle") + loader(w / 2, 86, color)
    write(fname, svg(w, h, b + port(w, h), top=GAP))


def button(fname, label, sub, col, icon):
    w, h = 320, 72
    b = frame(w, h, [(0, 0, col), (w, h, VIOLET)])
    b += f'<rect x="16" y="16" width="40" height="40" rx="10" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".3"/>'
    b += f'<g transform="translate(24 24)" stroke="{col}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
    b += text(72, 33, label, 15, TEXT, weight=700)
    b += text(72, 52, sub, 12, MUTED)
    b += f'<path d="M{w-32} 30 l6 6 -6 6" stroke="{col}" stroke-width="1.8" fill="none" stroke-linecap="round" class="nudge"/>'
    write(fname, svg(w, h, b))


ICON_MAIL = '<rect x="1" y="4" width="22" height="16" rx="2"/><path d="M2 6l10 7 10-7"/>'
ICON_IN = '<rect x="1" y="1" width="22" height="22" rx="4"/><path d="M7 10v7M7 7v.01M11 17v-7M11 13a3 3 0 0 1 6 0v4"/>'
ICON_WEB = '<circle cx="12" cy="12" r="11"/><path d="M1 12h22M12 1a16 16 0 0 1 0 22M12 1a16 16 0 0 0 0 22"/>'


def footer():
    W, H = 1000, 76
    b = frame(W, H, [(200, 0, BLUE), (800, 76, VIOLET)])
    b += loader(W / 2, 58, BLUE, 7, 9)
    b += text(W / 2, 34, "Thanks for stopping by  ·  Designed & engineered by Ajay Kumar S", 13, MUTED, anchor="middle")
    write("footer.svg", svg(W, H, b))


if __name__ == "__main__":
    hero()
    architecture()
    banner("section-projects.svg", "PROJECTS", "Things I've built")
    project("project-msr-insight.svg", "MSR Insight", "Analytics & RAG-powered AI platform",
            [("Multi-service architecture", "Decoupled analytics services over RabbitMQ."),
             ("Contextual RAG assistant", "LangChain + vector search for fast retrieval."),
             ("Caching & reliability", "Redis for hot queries, backed by solid tests.")],
            ["Next.js", "FastAPI", "LangChain", "Redis", "Postgres"],
            msr_diagram(), "ARCHITECTURE")
    project("project-job-portal.svg", "Job Portal", "Event-driven microservices recruitment engine",
            [("Event-driven microservices", "Spring Boot services talking over Kafka."),
             ("Discovery & API gateway", "Eureka registry behind Spring Cloud Gateway."),
             ("Secure & resilient", "JWT auth with asynchronous event handling.")],
            ["Spring Boot", "Kafka", "Spring Cloud", "Docker", "PostgreSQL"],
            job_diagram(), "ARCHITECTURE")
    banner("section-observability.svg", "GITHUB", "Activity", GREEN)
    banner("section-connect.svg", "CONTACT", "Let's connect", VIOLET)
    button("btn-email.svg", "Email", "akumar23755@gmail.com", CYAN, ICON_MAIL)
    button("btn-linkedin.svg", "LinkedIn", "ajay-kumar-reddy7411", BLUE, ICON_IN)
    button("btn-portfolio.svg", "Portfolio", "fun-ai-portfolio.vercel.app", VIOLET, ICON_WEB)
    footer()
