"""Interactive click-through CubeSat launch mission: console, ascent stages,
and three selectable real New Tashkent orbital imaging targets.

Elevated contrast, clean typography readable at 780px GitHub profile width,
zero CSS custom properties inside transforms, and proper reduced-motion final states.
"""
import base64
import json
import os
import random

from svgkit import *

ROOT = os.path.join(HERE, "..")
W, H = 1280, 484
STAGES = ["Liftoff", "Stage separation", "Deploy the CubeSat", "First light"]
EASE = "cubic-bezier(.45,0,.55,1)"


def load_site_meta():
    geo = json.load(open(os.path.join(ROOT, "assets", "src", "top-sites.geojson"), encoding="utf-8"))
    out = {}
    for f in geo["features"]:
        p = f["properties"]
        pts = [pt for poly in f["geometry"]["coordinates"] for ring in poly for pt in ring]
        lat = sum(q[1] for q in pts) / len(pts)
        lon = sum(q[0] for q in pts) / len(pts)
        out[p["site"]] = {
            "area_ha": p["area_ha"],
            "change": p["change"],
            "rank": p["rank"],
            "lat": lat,
            "lon": lon,
        }
    return out


def stars(c, n=85, seed=3, y0=114, y1=H - 12):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.uniform(26, W - 26), rnd.uniform(y0, y1)
        r = rnd.choice([0.9, 1.1, 1.4, 1.8])
        cls = ' class="tw"' if i % 8 == 0 else ""
        out.append(f'<circle{cls} cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{INK}" fill-opacity="{rnd.uniform(.28, .85):.2f}"/>')
    c.add("".join(out))


def header(c, k, title, sub, right_tag=None):
    c.text(44, 46, f"STAGE {k} OF 4", 15, GLINT, 600, "mono")
    c.text(44, 84, title, 30, INK, 700)
    c.text(44, 114, sub, 19, INK3, 500)
    for i in range(4):
        x = W - 44 - (4 - i) * 72 + 10
        col = GLINT if i < k - 1 else (REVIEW if i == k - 1 else LINE2)
        c.add(f'<rect x="{x}" y="38" width="62" height="7" rx="3.5" fill="{col}"/>')
    c.text(W - 44, 74, right_tag or STAGES[k - 1], 16, INK2, 500, "mono", anchor="end")


def earth_limb(c, top=426, r=5200):
    c.add_def(
        '<radialGradient id="limb_glow" cx="50%" cy="100%" r="60%">'
        '<stop offset="0%" stop-color="#9cc3ff" stop-opacity=".22"/>'
        '<stop offset="65%" stop-color="#9cc3ff" stop-opacity="0"/>'
        "</radialGradient>"
    )
    c.add(
        f'<clipPath id="fr"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#fr)">'
        f'<rect x="0" y="{top-90}" width="{W}" height="{H-top+90}" fill="url(#limb_glow)"/>'
        f'<circle cx="{W/2}" cy="{top + r}" r="{r}" fill="#0a1320" stroke="{GLINT}" stroke-opacity=".75" stroke-width="2"/>'
        f'<circle cx="{W/2}" cy="{top + r}" r="{r + 10}" fill="none" stroke="{GLINT}" stroke-opacity=".2" stroke-width="1.5"/></g>'
    )


def rocket_vertical():
    return (
        f'<path d="M-9 -30L-13 0H13L9 -30Z" fill="{INK3}"/>'
        f'<rect x="-15" y="-180" width="30" height="150" rx="3" fill="{INK}"/>'
        f'<path d="M-15 -180C-15 -205 -6 -222 0 -230C6 -222 15 -205 15 -180Z" fill="{INK}"/>'
        f'<rect x="-15" y="-112" width="30" height="5" fill="{VOID}" fill-opacity=".6"/>'
        f'<rect x="-15" y="-160" width="30" height="9" fill="{GLINT}"/>'
        f'<path d="M-15 -70L-32 -26L-15 -38ZM15 -70L32 -26L15 -38Z" fill="{INK2}"/>'
    )


def rocket_parts_horizontal():
    booster = (
        f'<path d="M-160 -9L-186 -13V13L-160 9Z" fill="{INK3}"/>'
        f'<rect x="-160" y="-15" width="160" height="30" rx="3" fill="{INK}"/>'
        f'<path d="M-120 -15L-164 -32L-150 -15ZM-120 15L-164 32L-150 15Z" fill="{INK2}"/>'
    )
    upper = (
        f'<path d="M4 -8L-12 -11V11L4 8Z" fill="{INK3}"/>'
        f'<rect x="4" y="-15" width="90" height="30" rx="3" fill="{INK}"/>'
        f'<rect x="54" y="-15" width="9" height="30" fill="{GLINT}"/>'
        f'<path d="M94 -15C120 -15 136 -6 146 0C136 6 120 15 94 15Z" fill="{INK}"/>'
    )
    return booster, upper


def flame(cls, length=48, width=11, horizontal=False):
    if horizontal:
        d1 = f"M0 {-width}L{-length} 0L0 {width}Z"
        d2 = f"M0 {-width*.45:.1f}L{-length*.55:.1f} 0L0 {width*.45:.1f}Z"
    else:
        d1 = f"M{-width} 0L0 {length}L{width} 0Z"
        d2 = f"M{-width*.45:.1f} 0L0 {length*.55:.1f}L{width*.45:.1f} 0Z"
    return f'<g class="{cls}"><path d="{d1}" fill="{REVIEW}"/><path d="{d2}" fill="#fff4d6"/></g>'


# ───────────────────────────── console (always visible) ─────────────────────────────
def console():
    c = Canvas(W, 344, "console")
    frame(c, grid=True, accent=REVIEW)
    stars(c, 40, 9, 26, 316)
    c.text(44, 66, "Launch a CubeSat", 34, INK, 700)
    c.text(44, 102, "A branching 4-stage mission right on this page. Launch, deploy, then aim at a real New Tashkent site.", 19, INK2, 500)
    c.add('<g class="blink">')
    c.text(W - 44, 82, "T-10", 48, GLINT, 700, "mono", anchor="end")
    c.add("</g>")

    xs = [126 + i * 342 for i in range(4)]
    c.add(f'<path d="M{xs[0]} 194H{xs[-1]}" stroke="{LINE2}" stroke-width="2.2" stroke-dasharray="7 6" class="march"/>')
    subs = ["Pad 1, UZ", "MECO / SECO", "3U deploy", "3 live targets"]
    for i, (x, name, sub) in enumerate(zip(xs, STAGES, subs)):
        stroke = REVIEW if i == 0 else (GLINT if i == 3 else LINE2)
        c.add(f'<circle cx="{x}" cy="194" r="24" fill="{PANEL}" stroke="{stroke}" stroke-width="2.5"/>')
        c.text(x, 202, str(i + 1), 21, INK if i in (0, 3) else INK2, 700, anchor="middle")
        c.text(x, 250, name, 19, INK if i == 0 else INK2, 600, anchor="middle")
        c.text(x, 276, sub, 15, GLINT if i == 3 else INK3, 500, "mono", anchor="middle")

    c.text(44, 318, "Ready on Pad 1. Open Stage 1 below to ignite engines.", 17, REVIEW, 600, "mono")
    css = (
        ".blink{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:.3}}"
        ".march{animation:mr 1.2s linear infinite}@keyframes mr{to{stroke-dashoffset:-13}}"
        ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    c.save(
        "launch-console.svg",
        css,
        "Launch a CubeSat",
        "A branching 4-stage mission console: liftoff, stage separation, deploy the CubeSat, and choose among three real New Tashkent targets for first light.",
    )


# ───────────────────────────── stage 1: liftoff ─────────────────────────────
def stage1():
    c = Canvas(W, H, "s1")
    frame(c, accent=REVIEW)
    stars(c, 70, 1, 118, 396)
    header(c, 1, "Liftoff", "Umbilical arms retract. Main engine at full thrust, clearing Pad 1.")
    gy = 422
    c.add(f'<clipPath id="g1"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#g1)">')
    c.add(f'<rect x="0" y="{gy}" width="{W}" height="{H-gy}" fill="{PANEL}"/><path d="M0 {gy}H{W}" stroke="{LINE2}" stroke-width="2"/>')

    # launch tower + retracting umbilical arms
    tx, th = 580, 290
    lat = "".join(f"M{tx} {gy-y}L{tx+26} {gy-y-26}M{tx+26} {gy-y}L{tx} {gy-y-26}" for y in range(0, th - 20, 26))
    c.add(f'<path d="M{tx} {gy}V{gy-th}M{tx+26} {gy}V{gy-th}{lat}" stroke="{INK4}" stroke-width="2" fill="none"/>')
    c.add(f'<path class="arm1" d="M{tx+26} {gy-190}H{tx+44}" stroke="{INK2}" stroke-width="2.5" stroke-linecap="round"/>')
    c.add(f'<path class="arm2" d="M{tx+26} {gy-116}H{tx+44}" stroke="{INK2}" stroke-width="2.5" stroke-linecap="round"/>')

    # smoke puffs (explicit per-puff keyframes for full cross-browser SVG-in-img compatibility)
    rnd = random.Random(4)
    puffs, puff_css = [], []
    for i in range(12):
        dx = int(rnd.choice([-1, 1]) * rnd.uniform(28, 180))
        r = int(rnd.uniform(16, 28))
        puffs.append(f'<circle class="sm sm{i}" cx="640" cy="{gy-10}" r="{r}" fill="{INK3}" fill-opacity=".26"/>')
        puff_css.append(
            f".sm{i}{{animation:sm{i} 8.5s {i*0.07 - 1.4:.2f}s infinite}}"
            f"@keyframes sm{i}{{0%{{opacity:0;transform:translate(0,0) scale(.35)}}8%{{opacity:.95}}"
            f"55%{{opacity:.75;transform:translate({dx}px,-22px) scale(2.1)}}88%,100%{{opacity:0;transform:translate({int(dx*1.25)}px,-52px) scale(2.8)}}}}"
        )
    c.add("".join(puffs))
    c.add(f'<g class="ship"><g transform="translate(640 {gy-6})">{flame("fl", 76, 13)}{rocket_vertical()}</g></g>')
    c.add("</g>")

    c.text(44, gy + 40, "THRUST 100%   ·   PITCH PROGRAM ACTIVE", 15, TIER_A, 600, "mono")
    c.text(W - 44, gy + 40, "Pad 1, Uzbekistan   41.2995° N", 15, INK2, 500, "mono", anchor="end")

    css = (
        ".ship{animation:up 8.5s -1.4s infinite}"
        "@keyframes up{0%{transform:translate(0,0);opacity:1}6%{transform:translate(1.5px,0)}9%{transform:translate(-1.5px,0)}"
        "12%{transform:translate(1px,0)}22%{transform:translate(0,0);animation-timing-function:cubic-bezier(.52,0,1,.45)}"
        "72%{transform:translate(0,-720px);opacity:1}78%,92%{transform:translate(0,-720px);opacity:0}95%{transform:translate(0,0);opacity:0}100%{transform:translate(0,0);opacity:1}}"
        f".arm1{{transform-origin:{tx+26}px {gy-190}px;animation:arm 8.5s -1.4s infinite}}"
        f".arm2{{transform-origin:{tx+26}px {gy-116}px;animation:arm 8.5s -1.4s infinite}}"
        "@keyframes arm{0%,14%{transform:rotate(0)}26%,90%{transform:rotate(-58deg)}100%{transform:rotate(0)}}"
        ".fl{transform-origin:0 0;animation:fl .12s infinite alternate}@keyframes fl{to{transform:scale(.8,.72)}}"
        ".sm{transform-box:fill-box;transform-origin:center;opacity:0}"
        + "".join(puff_css)
        + ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ship{transform:translate(0,-85px)}.arm1,.arm2{transform:rotate(-58deg)}.sm{opacity:.25}}"
    )
    c.save("launch-1.svg", css, "Stage 1: liftoff", "A rocket ignites on Pad 1 in Uzbekistan, umbilical arms retract, and it lifts off trailing smoke.")


# ───────────────────────────── stage 2: separation ─────────────────────────────
def stage2():
    c = Canvas(W, H, "s2")
    frame(c, accent=GLINT)
    stars(c, 100, 2, 118, 405)
    earth_limb(c, 414)
    header(c, 2, "Stage separation", "Main engine cutoff. The booster tumbles away as the upper stage ignites.")
    booster, upper = rocket_parts_horizontal()
    jx, jy = 520, 256
    c.add(
        f'<g class="drift"><g transform="translate({jx} {jy})">'
        f'<g class="boost">{booster}<g class="bfl" transform="translate(-186 0)">{flame("fl", 58, 11, True)}</g></g>'
        f'<g class="up2"><circle class="flash" cx="0" cy="0" r="22" fill="#fff4d6"/>{upper}<g class="ufl" transform="translate(-12 0)">{flame("fl", 58, 9, True)}</g></g>'
        f"</g></g>"
    )
    c.text(44, 396, "ALT 68 KM   ·   MECO -> STAGE SEP -> SECO", 15, GLINT, 600, "mono")
    css = (
        ".drift{animation:dr 8.5s -2.4s infinite linear}@keyframes dr{0%{transform:translateX(-48px)}100%{transform:translateX(44px)}}"
        ".boost{transform-origin:-80px 0;animation:bo 8.5s -2.4s infinite}"
        "@keyframes bo{0%,22%{transform:translate(0,0) rotate(0);opacity:1}"
        "78%{transform:translate(-220px,130px) rotate(-36deg);opacity:1}88%,100%{transform:translate(-240px,150px) rotate(-42deg);opacity:0}}"
        ".bfl{animation:of 8.5s -2.4s infinite}@keyframes of{0%,20%{opacity:1}23%,100%{opacity:0}}"
        ".ufl{opacity:0;animation:on 8.5s -2.4s infinite}@keyframes on{0%,28%{opacity:0}31%,88%{opacity:1}92%,100%{opacity:0}}"
        ".flash{opacity:0;transform-box:fill-box;transform-origin:center;animation:fx 8.5s -2.4s infinite}"
        "@keyframes fx{0%,21%{opacity:0;transform:scale(.2)}24%{opacity:.95;transform:scale(1.1)}32%,100%{opacity:0;transform:scale(2.5)}}"
        ".up2{animation:u2 8.5s -2.4s infinite cubic-bezier(.52,0,1,.45)}"
        "@keyframes u2{0%,28%{transform:translateX(0);opacity:1}82%{transform:translateX(840px);opacity:1}88%,100%{transform:translateX(840px);opacity:0}}"
        ".fl{transform-origin:0 0;animation:fl .12s infinite alternate}@keyframes fl{to{transform:scale(.75,.8)}}"
        ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.boost{transform:translate(-80px,45px) rotate(-18deg)}.bfl,.flash{opacity:0}.up2{transform:translateX(120px)}.ufl{opacity:1}}"
    )
    c.save("launch-2.svg", css, "Stage 2: stage separation", "Above the Earth's limb, the booster separates in a flash and tumbles away while the upper stage ignites and accelerates.")


# ───────────────────────────── stage 3: deploy ─────────────────────────────
def stage3():
    c = Canvas(W, H, "s3")
    frame(c, accent=GLINT)
    stars(c, 100, 5, 118, 405)
    earth_limb(c, 426)
    header(c, 3, "Deploy the CubeSat", "Fairing jettisoned. The 3U satellite pushes clear and locks its solar wings.")
    ux, uy = 310, 244
    c.add(
        f'<g transform="translate({ux} {uy})">'
        f'<path d="M-130 -8L-146 -11V11L-130 8Z" fill="{INK3}"/><rect x="-130" y="-22" width="120" height="44" rx="4" fill="{INK}"/>'
        f'<rect x="-60" y="-22" width="9" height="44" fill="{GLINT}"/>'
        f'<g class="fa"><path d="M-10 -22H50C80 -22 98 -12 110 0H-10Z" fill="{INK2}"/></g>'
        f'<g class="fb"><path d="M-10 22H50C80 22 98 12 110 0H-10Z" fill="{INK3}"/></g></g>'
    )

    s = 0.46
    def iso(x, y, z): return ((x - y) * 0.866 * s, (x + y) * 0.5 * s - z * s)
    def poly(p): return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in p) + "Z"
    def wing(sx):
        out = []
        for k in range(2):
            xa, xb = sx * (56 + 104 * k), sx * (156 + 104 * k)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#10223a" stroke="{GLINT}" stroke-width="1.5"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'

    sat = (
        wing(-1)
        + f'<path d="{poly([(-50,50,0),(50,50,0),(50,50,340),(-50,50,340)])}" fill="{PANEL}" stroke="{INK2}" stroke-width="1.5"/>'
        + f'<path d="{poly([(50,-50,0),(50,50,0),(50,50,340),(50,-50,340)])}" fill="{RAISED}" stroke="{INK2}" stroke-width="1.5"/>'
        + f'<path d="{poly([(-50,-50,340),(50,-50,340),(50,50,340),(-50,50,340)])}" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.5"/>'
        + wing(1)
    )
    c.add(f'<g class="sat"><g transform="translate({ux+24} {uy+58})">{sat}</g></g>')

    c.text(44, 396, "ALT 520 KM SSO   ·   SOLAR ARRAYS LOCKED", 15, TIER_A, 600, "mono")
    c.text(W - 44, 396, "3U CubeSat   10 × 10 × 34 cm", 15, INK2, 500, "mono", anchor="end")

    css = (
        ".fa{transform-origin:-10px -22px;animation:fa 10s -5.6s infinite}"
        "@keyframes fa{0%,8%{transform:rotate(0);opacity:1}24%,90%{transform:translate(34px,-54px) rotate(-32deg);opacity:1}95%,100%{transform:translate(34px,-54px) rotate(-32deg);opacity:0}}"
        ".fb{transform-origin:-10px 22px;animation:fb 10s -5.6s infinite}"
        "@keyframes fb{0%,8%{transform:rotate(0);opacity:1}24%,90%{transform:translate(34px,50px) rotate(30deg);opacity:1}95%,100%{transform:translate(34px,50px) rotate(30deg);opacity:0}}"
        ".sat{transform-origin:334px 302px;animation:st 10s -5.6s infinite " + EASE + "}"
        "@keyframes st{0%,18%{transform:translate(0,0) scale(.55);opacity:0}24%{opacity:1}"
        "48%{transform:translate(450px,-26px) scale(1);opacity:1}90%{transform:translate(500px,-34px) scale(1);opacity:1}96%,100%{transform:translate(500px,-34px) scale(1);opacity:0}}"
        ".w{animation:wg 10s -5.6s infinite " + EASE + "}"
        "@keyframes wg{0%,46%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}64%,100%{transform:rotate(30deg) scaleX(1) rotate(-30deg)}}"
        ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.fa{transform:translate(34px,-54px) rotate(-32deg)}.fb{transform:translate(34px,50px) rotate(30deg)}.sat{transform:translate(470px,-30px) scale(1);opacity:1}.w{transform:rotate(30deg) scaleX(1) rotate(-30deg)}}"
    )
    c.save("launch-3.svg", css, "Stage 3: deploy the CubeSat", "The fairing opens, a 3U CubeSat slides clear of the upper stage and unfolds its solar wings above the Earth.")


# ───────────────────────────── stage 4: 3 selectable New Tashkent targets ─────────────────────────────
TARGETS = [
    (
        "launch-4-stadium.svg",
        "CHG-0012",
        "Target A — New Stadium",
        [
            "In August 2023 this plot was bare earth.",
            "By August 2025 an entire stadium stood",
            "here, and our pipeline outlined it in red.",
        ],
    ),
    (
        "launch-4-complex.svg",
        "CHG-0009",
        "Target B — Sports Complex",
        [
            "Open ground in 2023 along the corridor.",
            "By 2025 a large blue-roofed arena complex",
            "and surrounding halls triggered Tier A.",
        ],
    ),
    (
        "launch-4-block.svg",
        "CHG-0003",
        "Target C — Urban Block",
        [
            "Ranked #3 in the New Tashkent queue.",
            "Multiple new building footprints appeared",
            "between passes and entered review.",
        ],
    ),
]


def stage4_target(filename, sid, title, copy_lines, meta):
    c = Canvas(W, 560, f"s4_{sid}")
    frame(c, accent=TIER_A)
    stars(c, 55, hash(sid) & 0xFFFF, 114, 220)
    header(c, 4, f"First light: {title}", "Nadir camera locked onto your chosen New Tashkent sector.", right_tag=sid)

    S, ix, iy = 304, 714, 200
    sx, sy = ix + S / 2, 108

    def uri(p):
        return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()

    d = os.path.join(ROOT, "assets", "src", "sites")
    c.add(f'<path class="beam" d="M{sx-6} {sy+16}L{ix} {iy}H{ix+S}L{sx+6} {sy+16}Z" fill="{GLINT}" fill-opacity=".1"/>')
    c.add(
        f'<g transform="translate({sx} {sy})"><rect x="-10" y="-14" width="20" height="28" rx="2" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.5"/>'
        f'<rect x="-64" y="-7" width="48" height="14" fill="#10223a" stroke="{GLINT}" stroke-width="1.3"/>'
        f'<rect x="16" y="-7" width="48" height="14" fill="#10223a" stroke="{GLINT}" stroke-width="1.3"/>'
        f'<circle cx="0" cy="16" r="4.5" fill="{GLINT}"/></g>'
    )

    c.add(
        f'<clipPath id="im"><rect width="{S}" height="{S}" rx="12"/></clipPath>'
        f'<g transform="translate({ix} {iy})"><g clip-path="url(#im)">'
        f'<image href="{uri(os.path.join(d, f"{sid}-2023.jpg"))}" width="{S}" height="{S}"/>'
        f'<g class="new"><image href="{uri(os.path.join(d, f"{sid}-2025.jpg"))}" width="{S}" height="{S}"/></g>'
        f'<g class="scan"><rect y="-2" width="{S}" height="3" fill="{GLINT}"/></g></g>'
        f'<rect x=".75" y=".75" width="{S-1.5}" height="{S-1.5}" rx="12" fill="none" stroke="{LINE2}" stroke-width="1.5"/></g>'
    )
    c.text(ix, iy + S + 30, "Aug 2023", 15, INK3, 500, "mono")
    c.text(ix + S, iy + S + 30, "Aug 2025", 15, INK, 600, "mono", anchor="end")

    # Left dossier panel
    c.add(f'<rect x="44" y="182" width="584" height="316" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="1.2"/>')
    c.runs(
        70,
        226,
        [
            (sid, INK, "mono", 700),
            (f"   ·   {meta['area_ha']:.2f} ha   ·   Tier A (Rank #{meta['rank']})", GLINT, "mono", 500),
        ],
        19,
    )
    c.text(70, 256, f"{meta['lat']:.4f}° N   {meta['lon']:.4f}° E   ·   {meta['change']}", 15, INK3, 500, "mono")
    for i, l in enumerate(copy_lines):
        c.text(70, 304 + i * 33, l, 21, INK2, 500)
    c.text(70, 434, "First light confirmed.", 24, TIER_A, 700)
    c.text(70, 468, "Try another target below, or open the live map.", 19, INK, 500)
    c.text(44, 534, "Imagery: contains modified Copernicus Sentinel data, 2023 to 2025.", 15, INK4, 500)

    css = (
        ".new{clip-path:inset(0 0 100% 0);animation:nw 9s -5.4s infinite " + EASE + "}"
        "@keyframes nw{0%,14%{clip-path:inset(0 0 100% 0);opacity:1}54%,92%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
        f".scan{{animation:sn 9s -5.4s infinite {EASE}}}"
        f"@keyframes sn{{0%,14%{{transform:translateY(0);opacity:1}}54%{{transform:translateY({S}px);opacity:1}}58%,100%{{transform:translateY({S}px);opacity:0}}}}"
        ".beam{animation:bm 9s -5.4s infinite}@keyframes bm{0%,10%{opacity:.15}16%,58%{opacity:1}72%,100%{opacity:.45}}"
        ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.new{clip-path:inset(0 0 0 0);opacity:1}.scan{opacity:0}.beam{opacity:.6}}"
    )
    c.save(
        filename,
        css,
        f"Stage 4: first light over {sid}",
        f"A 3U CubeSat beams down onto a real Sentinel-2 crop of {sid} ({meta['area_ha']:.2f} ha) in New Tashkent, revealing 2025 construction outlined in red.",
    )


def build():
    site_meta = load_site_meta()
    console()
    stage1()
    stage2()
    stage3()
    for fname, sid, title, copy_lines in TARGETS:
        stage4_target(fname, sid, title, copy_lines, site_meta[sid])
