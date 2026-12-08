"""The click-through launch game: a console plus four stage animations.

Each stage sits inside a <details> block in the README, so it starts playing when a visitor opens it.
Every animation loops with a long hold at the end, so it looks right whenever the image loads.
"""
import base64
import math
import os
import random

from svgkit import *

ROOT = os.path.join(HERE, "..")
W, H = 1280, 480
STAGES = ["Liftoff", "Stage separation", "Deploy the CubeSat", "First light"]
EASE = "cubic-bezier(.45,0,.55,1)"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def stars(c, n=90, seed=3, y1=H):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(110, y1 - 10)
        r = rnd.choice([0.8, 1, 1.2, 1.6])
        cls = ' class="tw"' if i % 9 == 0 else ""
        out.append(f'<circle{cls} cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{INK}" fill-opacity="{rnd.uniform(.25, .8):.2f}"/>')
    c.add("".join(out))


def header(c, k, title, sub):
    c.text(40, 44, f"Stage {k} of 4", 15, GLINT, 500, "mono")
    c.text(40, 80, title, 28, INK, 700)
    c.text(40, 108, sub, 18, INK3, 500)
    for i in range(4):
        x = W - 40 - (4 - i) * 70 + 10
        col = GLINT if i < k - 1 else (REVIEW if i == k - 1 else LINE2)
        c.add(f'<rect x="{x}" y="36" width="60" height="6" rx="3" fill="{col}"/>')
    c.text(W - 40, 70, STAGES[k - 1], 15, INK3, 500, "mono", anchor="end")


def earth_limb(c, top=430, r=5200):
    c.add(f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#fr)">'
          f'<circle cx="{W/2}" cy="{top + r}" r="{r}" fill="#081019" stroke="{GLINT}" stroke-opacity=".6" stroke-width="2"/>'
          f'<circle cx="{W/2}" cy="{top + r}" r="{r + 9}" fill="none" stroke="{GLINT}" stroke-opacity=".15" stroke-width="1.5"/></g>')


def rocket_vertical():
    """Rocket pointing up; origin at the bottom of the engine bell."""
    return (f'<path d="M-9 -30L-13 0H13L9 -30Z" fill="{INK3}"/>'
            f'<rect x="-15" y="-180" width="30" height="150" rx="3" fill="{INK}"/>'
            f'<path d="M-15 -180C-15 -205 -6 -222 0 -230C6 -222 15 -205 15 -180Z" fill="{INK}"/>'
            f'<rect x="-15" y="-112" width="30" height="5" fill="{VOID}" fill-opacity=".55"/>'
            f'<rect x="-15" y="-160" width="30" height="8" fill="{GLINT}"/>'
            f'<path d="M-15 -70L-32 -26L-15 -38ZM15 -70L32 -26L15 -38Z" fill="{INK2}"/>')


def rocket_parts_horizontal():
    """Booster and upper stage pointing right; origin at the joint."""
    booster = (f'<path d="M-160 -9L-186 -13V13L-160 9Z" fill="{INK3}"/>'
               f'<rect x="-160" y="-15" width="160" height="30" rx="3" fill="{INK}"/>'
               f'<path d="M-120 -15L-164 -32L-150 -15ZM-120 15L-164 32L-150 15Z" fill="{INK2}"/>')
    upper = (f'<path d="M4 -8L-12 -11V11L4 8Z" fill="{INK3}"/>'
             f'<rect x="4" y="-15" width="90" height="30" rx="3" fill="{INK}"/>'
             f'<rect x="54" y="-15" width="8" height="30" fill="{GLINT}"/>'
             f'<path d="M94 -15C120 -15 136 -6 146 0C136 6 120 15 94 15Z" fill="{INK}"/>')
    return booster, upper


def flame(cls, length=46, width=11, horizontal=False):
    if horizontal:   # pointing left
        d1 = f"M0 {-width}L{-length} 0L0 {width}Z"; d2 = f"M0 {-width*.45:.1f}L{-length*.55:.1f} 0L0 {width*.45:.1f}Z"
    else:            # pointing down
        d1 = f"M{-width} 0L0 {length}L{width} 0Z"; d2 = f"M{-width*.45:.1f} 0L0 {length*.55:.1f}L{width*.45:.1f} 0Z"
    return f'<g class="{cls}"><path d="{d1}" fill="{REVIEW}"/><path d="{d2}" fill="#fff4d6"/></g>'


# ───────────────────────────── console (always visible) ─────────────────────────────
def console():
    c = Canvas(W, 330, "console"); frame(c)
    stars(c, 40, 9, 330)
    c.text(40, 64, "Launch a CubeSat", 32, INK, 700)
    c.text(40, 98, "A four-stage mission you can play on this page. Open each step below to fly it.", 19, INK3, 500)
    c.add(f'<g class="blink">')
    c.text(W - 40, 78, "T-10", 46, GLINT, 600, "mono", anchor="end")
    c.add('</g>')
    xs = [110 + i * 350 for i in range(4)]
    c.add(f'<path d="M{xs[0]} 196H{xs[-1]}" stroke="{LINE2}" stroke-width="2" stroke-dasharray="6 6" class="march"/>')
    for i, (x, name) in enumerate(zip(xs, STAGES)):
        c.add(f'<circle cx="{x}" cy="196" r="22" fill="{PANEL}" stroke="{REVIEW if i == 0 else LINE2}" stroke-width="2.5"/>')
        c.text(x, 204, str(i + 1), 20, INK if i == 0 else INK3, 700, anchor="middle")
        c.text(x, 252, name, 19, INK if i == 0 else INK2, 600, anchor="middle")
    c.text(40, 302, "Ready on the pad. Start with Ignite engines.", 17, REVIEW, 500, "mono")
    css = (".blink{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:.25}}"
           ".march{animation:mr 1.2s linear infinite}@keyframes mr{to{stroke-dashoffset:-12}}"
           ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}" + RM)
    c.save("launch-console.svg", css, "Launch a CubeSat", "A launch console. Four stages: liftoff, stage separation, deploy the CubeSat, first light. Countdown T minus 10.")


# ───────────────────────────── stage 1: liftoff ─────────────────────────────
def stage1():
    c = Canvas(W, H, "s1"); frame(c)
    stars(c, 70, 1, 380)
    header(c, 1, "Liftoff", "Engines lit. Clear of the tower in seconds.")
    gy = 420
    c.add(f'<clipPath id="g1"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#g1)">')
    c.add(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="{PANEL}"/><path d="M0 {gy}H{W}" stroke="{LINE2}" stroke-width="2"/>')
    # tower
    tx, th = 588, 300
    lat = "".join(f"M{tx} {gy-y}L{tx+26} {gy-y-26}M{tx+26} {gy-y}L{tx} {gy-y-26}" for y in range(0, th - 20, 26))
    c.add(f'<path d="M{tx} {gy}V{gy-th}M{tx+26} {gy}V{gy-th}{lat}M{tx+26} {gy-200}H{tx+40}M{tx+26} {gy-120}H{tx+40}" stroke="{INK4}" stroke-width="2" fill="none"/>')
    # smoke
    rnd = random.Random(4); puffs = []
    for i in range(14):
        dx = rnd.choice([-1, 1]) * rnd.uniform(20, 170); r = rnd.uniform(16, 30)
        puffs.append(f'<circle class="sm" style="--dx:{dx:.0f}px;animation-delay:{i*0.06:.2f}s" cx="640" cy="{gy-10}" r="{r:.0f}" fill="{INK3}" fill-opacity=".22"/>')
    c.add("".join(puffs))
    c.add(f'<g class="ship"><g transform="translate(640 {gy-6})">{flame("fl", 70, 13)}{rocket_vertical()}</g></g>')
    c.add('</g>')
    c.text(W - 40, gy + 40, "Pad 1, Uzbekistan   41.3° N", 15, INK3, 500, "mono", anchor="end")
    css = (f".ship{{animation:up 9s -9s infinite}}"
           f"@keyframes up{{0%{{transform:translate(0,0);opacity:1}}6%{{transform:translate(1px,0)}}8%{{transform:translate(-1px,0)}}"
           f"10%{{transform:translate(1px,0)}}24%{{transform:translate(0,0);animation-timing-function:cubic-bezier(.55,0,1,.45)}}"
           f"64%{{transform:translate(0,-760px);opacity:1}}65%,97%{{transform:translate(0,-760px);opacity:0}}100%{{transform:translate(0,0);opacity:0}}}}"
           ".fl{transform-origin:0 0;animation:fl .12s infinite alternate}@keyframes fl{to{transform:scale(.8,.7)}}"
           ".sm{transform-box:fill-box;transform-origin:center;opacity:0;animation:sm 9s infinite}"
           "@keyframes sm{0%{opacity:0;transform:translate(0,0) scale(.3)}4%{opacity:1}"
           "40%{opacity:1;transform:translate(var(--dx),-20px) scale(2.2)}80%,100%{opacity:0;transform:translate(var(--dx),-50px) scale(3)}}"
           ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}" + RM)
    c.save("launch-1.svg", css, "Stage 1: liftoff", "A rocket ignites on a pad in Uzbekistan, shakes, and climbs out of the frame trailing smoke.")


# ───────────────────────────── stage 2: separation ─────────────────────────────
def stage2():
    c = Canvas(W, H, "s2"); frame(c)
    stars(c, 110, 2)
    earth_limb(c, 410)
    header(c, 2, "Stage separation", "The booster drops away. The upper stage lights and keeps climbing.")
    booster, upper = rocket_parts_horizontal()
    jx, jy = 520, 260
    c.add(f'<g class="drift"><g transform="translate({jx} {jy})">'
          f'<g class="boost">{booster}<g class="bfl" transform="translate(-186 0)">{flame("fl", 60, 11, True)}</g></g>'
          f'<g class="up2"><circle class="flash" cx="0" cy="0" r="22" fill="#fff4d6"/>{upper}<g class="ufl" transform="translate(-12 0)">{flame("fl", 54, 9, True)}</g></g>'
          f'</g></g>')
    css = (".drift{animation:dr 9s -9s infinite linear}@keyframes dr{0%{transform:translateX(-60px)}100%{transform:translateX(40px)}}"
           ".boost{transform-origin:-80px 0;animation:bo 9s -9s infinite}"
           "@keyframes bo{0%,26%{transform:translate(0,0) rotate(0)}"
           "80%{transform:translate(-220px,150px) rotate(-38deg);opacity:1}86%,100%{transform:translate(-240px,170px) rotate(-42deg);opacity:0}}"
           ".bfl{animation:of 9s -9s infinite}@keyframes of{0%,24%{opacity:1}27%,100%{opacity:0}}"
           ".ufl{opacity:0;animation:on 9s -9s infinite}@keyframes on{0%,32%{opacity:0}35%,90%{opacity:1}92%,100%{opacity:0}}"
           ".flash{opacity:0;transform-box:fill-box;transform-origin:center;animation:fx 9s -9s infinite}"
           "@keyframes fx{0%,25%{opacity:0;transform:scale(.2)}27%{opacity:.9;transform:scale(1)}34%,100%{opacity:0;transform:scale(2.4)}}"
           f".up2{{animation:u2 9s -9s infinite}}@keyframes u2{{0%,33%{{transform:translateX(0)}}"
           f"84%{{transform:translateX(900px);opacity:1;animation-timing-function:linear}}85%,100%{{transform:translateX(900px);opacity:0}}}}"
           ".up2{animation-timing-function:cubic-bezier(.55,0,1,.45)}"
           ".fl{transform-origin:0 0;animation:fl .12s infinite alternate}@keyframes fl{to{transform:scale(.75,.8)}}"
           ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}" + RM)
    c.save("launch-2.svg", css, "Stage 2: stage separation", "In space above the Earth's limb, the booster separates in a flash and tumbles away while the upper stage ignites and flies on.")


# ───────────────────────────── stage 3: deploy ─────────────────────────────
def stage3():
    c = Canvas(W, H, "s3"); frame(c)
    stars(c, 110, 5)
    earth_limb(c, 430)
    header(c, 3, "Deploy the CubeSat", "Fairing open. The satellite pushes out and unfolds its solar wings.")
    ux, uy = 330, 270
    # upper stage with fairing halves
    c.add(f'<g transform="translate({ux} {uy})">'
          f'<path d="M-130 -8L-146 -11V11L-130 8Z" fill="{INK3}"/><rect x="-130" y="-22" width="120" height="44" rx="4" fill="{INK}"/>'
          f'<rect x="-60" y="-22" width="8" height="44" fill="{GLINT}"/>'
          f'<g class="fa"><path d="M-10 -22H50C80 -22 98 -12 110 0H-10Z" fill="{INK2}"/></g>'
          f'<g class="fb"><path d="M-10 22H50C80 22 98 12 110 0H-10Z" fill="{INK3}"/></g></g>')
    # CubeSat (small isometric) that slides out
    s = 0.42
    def iso(x, y, z): return ((x - y) * 0.866 * s, (x + y) * 0.5 * s - z * s)
    def poly(p): return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in p) + "Z"
    def wing(sx):
        out = []
        for k in range(2):
            xa, xb = sx * (56 + 104 * k), sx * (156 + 104 * k)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#0d1a2c" stroke="{GLINT}" stroke-width="1.4"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'
    sat = (wing(-1)
           + f'<path d="{poly([(-50,50,0),(50,50,0),(50,50,340),(-50,50,340)])}" fill="{PANEL}" stroke="{INK2}" stroke-width="1.4"/>'
           + f'<path d="{poly([(50,-50,0),(50,50,0),(50,50,340),(50,-50,340)])}" fill="{RAISED}" stroke="{INK2}" stroke-width="1.4"/>'
           + f'<path d="{poly([(-50,-50,340),(50,-50,340),(50,50,340),(-50,50,340)])}" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.4"/>'
           + wing(1))
    c.add(f'<g class="sat"><g transform="translate({ux+20} {uy+60})">{sat}</g></g>')
    c.text(W - 40, H - 22, "3U CubeSat   10 × 10 × 34 cm", 15, INK3, 500, "mono", anchor="end")
    css = (".fa{transform-origin:-10px -22px;animation:fa 10s -10s infinite}"
           "@keyframes fa{0%,8%{transform:rotate(0)}22%,90%{transform:translate(30px,-60px) rotate(-35deg);opacity:1}94%,100%{opacity:0}}"
           ".fb{transform-origin:-10px 22px;animation:fb 10s -10s infinite}"
           "@keyframes fb{0%,8%{transform:rotate(0)}22%,90%{transform:translate(30px,60px) rotate(35deg);opacity:1}94%,100%{opacity:0}}"
           ".sat{transform-origin:350px 330px;animation:st 10s -10s infinite}"
           f"@keyframes st{{0%,20%{{transform:translate(0,0) scale(.55);opacity:0}}24%{{opacity:1}}"
           f"48%{{transform:translate(420px,-40px) scale(1)}}92%{{transform:translate(480px,-52px) scale(1);opacity:1}}96%,100%{{opacity:0}}}}"
           ".sat{animation-timing-function:" + EASE + "}"
           ".w{animation:wg 10s -10s infinite}"
           "@keyframes wg{0%,48%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}64%,100%{transform:rotate(30deg) scaleX(1) rotate(-30deg)}}"
           ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}" + RM)
    c.save("launch-3.svg", css, "Stage 3: deploy the CubeSat", "The fairing opens, a 3U CubeSat slides out of the upper stage and unfolds its solar wings above the Earth.")


# ───────────────────────────── stage 4: first light ─────────────────────────────
def stage4():
    c = Canvas(W, 560, "s4"); frame(c)
    stars(c, 60, 7, 200)
    c.text(40, 44, "Stage 4 of 4", 15, GLINT, 500, "mono")
    c.text(40, 80, "First light", 28, INK, 700)
    c.text(40, 108, "The camera opens over New Tashkent.", 18, INK3, 500)
    for i in range(4):
        c.add(f'<rect x="{W - 40 - (4 - i) * 70 + 10}" y="36" width="60" height="6" rx="3" fill="{GLINT if i < 3 else REVIEW}"/>')
    c.text(W - 40, 70, STAGES[3], 15, INK3, 500, "mono", anchor="end")

    S, ix, iy = 300, 700, 210
    sx, sy = ix + S / 2, 92
    def uri(p): return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()
    d = os.path.join(ROOT, "assets", "src", "sites")
    c.add(f'<path class="beam" d="M{sx-6} {sy+16}L{ix} {iy}H{ix+S}L{sx+6} {sy+16}Z" fill="{GLINT}" fill-opacity=".08"/>')
    # tiny satellite
    c.add(f'<g transform="translate({sx} {sy})"><rect x="-10" y="-14" width="20" height="28" rx="2" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.4"/>'
          f'<rect x="-62" y="-7" width="46" height="14" fill="#0d1a2c" stroke="{GLINT}" stroke-width="1.2"/>'
          f'<rect x="16" y="-7" width="46" height="14" fill="#0d1a2c" stroke="{GLINT}" stroke-width="1.2"/>'
          f'<circle cx="0" cy="16" r="4" fill="{GLINT}"/></g>')
    c.add(f'<clipPath id="im"><rect width="{S}" height="{S}" rx="10"/></clipPath>'
          f'<g transform="translate({ix} {iy})"><g clip-path="url(#im)">'
          f'<image href="{uri(os.path.join(d, "CHG-0012-2023.jpg"))}" width="{S}" height="{S}"/>'
          f'<g class="new"><image href="{uri(os.path.join(d, "CHG-0012-2025.jpg"))}" width="{S}" height="{S}"/></g>'
          f'<g class="scan"><rect y="-2" width="{S}" height="3" fill="{GLINT}"/></g></g>'
          f'<rect x=".5" y=".5" width="{S-1}" height="{S-1}" rx="10" fill="none" stroke="{LINE2}"/></g>')
    c.text(ix, iy + S + 28, "2023", 14, INK3, 500, "mono")
    c.text(ix + S, iy + S + 28, "2025", 14, INK2, 500, "mono", anchor="end")

    c.text(40, 220, "CHG-0012", 22, INK, 500, "mono")
    for i, l in enumerate(["In 2023 this was bare ground.", "By 2025 it was a stadium, and our", "pipeline outlined it in red."]):
        c.text(40, 262 + i * 32, l, 21, INK2, 500)
    c.text(40, 392, "Mission complete.", 24, REVIEW, 700)
    c.text(40, 426, "Next: build the real one.", 21, INK, 600)
    c.text(40, 530, "Imagery: contains modified Copernicus Sentinel data, 2023 to 2025.", 14, INK4, 500)
    css = (".new{clip-path:inset(0 0 100% 0);animation:nw 9s -9s infinite " + EASE + "}"
           "@keyframes nw{0%,18%{clip-path:inset(0 0 100% 0)}58%,94%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
           f".scan{{animation:sn 9s -9s infinite {EASE}}}@keyframes sn{{0%,18%{{transform:translateY(0);opacity:1}}58%{{transform:translateY({S}px);opacity:1}}60%,100%{{transform:translateY({S}px);opacity:0}}}}"
           ".beam{animation:bm 9s -9s infinite}@keyframes bm{0%,14%{opacity:0}18%,60%{opacity:1}70%,100%{opacity:.4}}"
           ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}" + RM)
    c.save("launch-4.svg", css, "Stage 4: first light",
           "A small satellite beams down onto a real Sentinel-2 crop of New Tashkent; a scan line reveals 2025, where a stadium stands on what was bare ground in 2023.")


def build():
    console(); stage1(); stage2(); stage3(); stage4()
