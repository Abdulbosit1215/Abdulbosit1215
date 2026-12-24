"""Interactive branching 4-stage CubeSat mission in the Dark COSMONOVA Architectural Flight Folio.

Zero eyebrows above headings (craft-floor compliant). Every stage frames a pitch-black
optical orbital camera window inside a dark COSMONOVA obsidian mission plate.
"""
import base64
import json
import os
import random

from svgkit import *

ROOT = os.path.join(HERE, "..")
W, H = 1280, 496
STAGES = ["Liftoff", "Stage separation", "Deploy CubeSat", "First light"]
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


def stars(c, x0, y0, x1, y1, n=80, seed=3):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.uniform(x0 + 14, x1 - 14), rnd.uniform(y0 + 14, y1 - 14)
        r = rnd.choice([0.9, 1.1, 1.4, 1.8])
        cls = ' class="tw"' if i % 8 == 0 else ""
        out.append(f'<circle{cls} cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{SPACE_INK}" fill-opacity="{rnd.uniform(.3, .9):.2f}"/>')
    c.add("".join(out))


def mission_header(c, k, title, sub, right_tag=None):
    """Dark COSMONOVA title-block header: bold Space Grotesk title on left, step bar on right (NO eyebrow!)."""
    c.add(f'<rect x="2" y="2" width="{W-4}" height="106" fill="{PAPER2}"/>')
    c.add(f'<path d="M0 108H{W}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.text(44, 54, title, 34, INK, 700, "display", track=-14)
    c.text(44, 86, sub, 19, INK2, 500)

    for i in range(4):
        x = W - 44 - (4 - i) * 68 + 8
        col = GLINT if i < k - 1 else (AMBER if i == k - 1 else RULE)
        c.add(f'<rect x="{x}" y="30" width="58" height="8" rx="1" fill="{col}"/>')
    c.text(W - 44, 68, f"{k}/4  ·  {right_tag or STAGES[k - 1]}", 15, INK2, 600, "mono", anchor="end")


def aperture_box(c, x, y, w, h, clip_id="ap"):
    c.add_def(f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2"/></clipPath>')
    c.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{APERTURE}"/>')


def earth_limb_in(c, x, y, w, h, top_rel=304, r=4800):
    cy_abs = y + top_rel + r
    cx_abs = x + w / 2
    c.add(f'<circle cx="{cx_abs}" cy="{cy_abs}" r="{r}" fill="#0c1728" stroke="{GLINT}" stroke-opacity=".8" stroke-width="2"/>')
    c.add(f'<circle cx="{cx_abs}" cy="{cy_abs}" r="{r+10}" fill="none" stroke="{GLINT}" stroke-opacity=".2" stroke-width="1.5"/>')


def rocket_vertical(body=SPACE_INK):
    return (
        f'<path d="M-9 -30L-13 0H13L9 -30Z" fill="{SPACE_MUTE}"/>'
        f'<rect x="-15" y="-175" width="30" height="145" rx="2" fill="{body}"/>'
        f'<path d="M-15 -175C-15 -200 -6 -217 0 -225C6 -217 15 -200 15 -175Z" fill="{body}"/>'
        f'<rect x="-15" y="-110" width="30" height="5" fill="{APERTURE}" fill-opacity=".65"/>'
        '<path d="M-15 -156H15" stroke="#26b8df" stroke-width="8"/>'
        '<path d="M-15 -147H15" stroke="#fffbe4" stroke-width="8"/>'
        '<path d="M-15 -138H15" stroke="#38a779" stroke-width="8"/>'
        f'<path d="M-15 -68L-32 -24L-15 -36ZM15 -68L32 -24L15 -36Z" fill="{SPACE_MUTE}"/>'
    )


def rocket_parts_horizontal():
    booster = (
        f'<path d="M-160 -9L-186 -13V13L-160 9Z" fill="{SPACE_MUTE}"/>'
        f'<rect x="-160" y="-15" width="160" height="30" rx="2" fill="{SPACE_INK}"/>'
        f'<path d="M-120 -15L-164 -32L-150 -15ZM-120 15L-164 32L-150 15Z" fill="{SPACE_MUTE}"/>'
    )
    upper = (
        f'<path d="M4 -8L-12 -11V11L4 8Z" fill="{SPACE_MUTE}"/>'
        f'<rect x="4" y="-15" width="90" height="30" rx="2" fill="{SPACE_INK}"/>'
        f'<rect x="54" y="-15" width="10" height="30" fill="{GLINT}"/>'
        f'<path d="M94 -15C120 -15 136 -6 146 0C136 6 120 15 94 15Z" fill="{SPACE_INK}"/>'
    )
    return booster, upper


def flame(cls, length=52, width=12, horizontal=False):
    if horizontal:
        d1 = f"M0 {-width}L{-length} 0L0 {width}Z"
        d2 = f"M0 {-width*.45:.1f}L{-length*.55:.1f} 0L0 {width*.45:.1f}Z"
    else:
        d1 = f"M{-width} 0L0 {length}L{width} 0Z"
        d2 = f"M{-width*.45:.1f} 0L0 {length*.55:.1f}L{width*.45:.1f} 0Z"
    return f'<g class="{cls}"><path d="{d1}" fill="{AMBER}"/><path d="{d2}" fill="#fff2cc"/></g>'


def console():
    """First light, a simulated flight. Reuse the skyline and the stage-one rocket."""
    from skyline import sky, mountains

    c = Canvas(W, 390, "console")
    sky(c)
    mountains(c)
    c.add_def("""
    <linearGradient id="rocket">
      <stop stop-color="#ffd67a"/><stop offset=".15" stop-color="#fffbe1"/>
      <stop offset=".48" stop-color="#e0ecff"/><stop offset=".73" stop-color="#8da8d8"/>
      <stop offset="1" stop-color="#425889"/>
    </linearGradient>
    <pattern id="truss" width="44" height="32" patternUnits="userSpaceOnUse">
      <path d="M0 0L44 32M0 32L44 0M0 1H44" stroke="#101832" stroke-width="5"/>
    </pattern>
    """)
    c.add("""
    <g transform="translate(1060 73)">
      <rect width="44" height="276" fill="url(#truss)"/>
      <path d="M0 276V0H44V276M27 3V-33M-43 43H57M-43 138H57M-43 214H57" fill="none" stroke="#101832" stroke-width="7"/>
      <path d="M-4 7V266M-44 39H-2M-44 134H-2M-44 210H-2" stroke="#f7aa5e" stroke-width="2"/>
      <circle class="lamp" cx="27" cy="-34" r="4.5" fill="#ff705d"/>
    </g>
    <g transform="translate(1004 337) scale(1.34)">
    """ + rocket_vertical("url(#rocket)") + """
      <path d="M-15 -176H15M-15 -164H15" stroke="#102448" stroke-width="5"/>
      <path d="M-14 -95V-34" stroke="#ffba68" stroke-width="3"/>
    </g>
    <path d="M762 364V318H820V329H949L965 313H1060L1080 325H1101V340H1198V387H762Z" fill="#0c132c"/>
    """)
    rng = random.Random(1215)
    for i, (y, color) in enumerate(((368, "#c995a0"), (388, "#f5b890"))):
        c.add(f'<g class="vapour{i}" fill="{color}" opacity=".86">')
        for x in range(724, 1240, 26):
            r = rng.randrange(18, 37) + 32 * max(0, 1 - abs(x - 1004) / 150)
            c.add(f'<circle cx="{x}" cy="{y}" r="{r:.0f}"/>')
        c.add('</g>')
    c.add("""
    <path d="M0 322L207 337L361 329L611 344L660 337L911 364L1224 340L1280 330V390H0Z" fill="#08132a"/>
    <path d="M0 332L202 346L318 340L657 354L871 368L1200 352L1280 341"
      stroke="#f6a360" stroke-width="3" stroke-dasharray="4 8 2 17 1 4 4 8 5 37" fill="none"/>
    """)
    c.text(64, 169, "First light", 105, INK, 700, "display", track=-28)
    c.text(70, 228, "3U CubeSat  /  520 km orbit", 30, "#ffdaac", 600, "mono")
    c.save("launch-console.svg", """
    @media (prefers-reduced-motion:no-preference) {
      .lamp {animation:beacon 3s ease-in infinite}
      .vapour0 {animation:vent 14s ease-in-out infinite}
      .vapour1 {animation:vent 10s ease-in-out -5s infinite reverse}
    }
    @keyframes beacon {50%{opacity:.25}}
    @keyframes vent {50%{transform:translate(-36px,11px)}}
    """, "First light", "A rocket on the launch pad at dusk. Simulated 3U CubeSat flight to 520 km.")


def stage1():
    c = Canvas(W, H, "s1")
    sheet(c, marks=False)
    mission_header(c, 1, "Liftoff", "Umbilical arms retract. Main engine at full thrust, clearing Pad 1.")

    ax, ay, aw, ah = 24, 126, W - 48, 308
    aperture_box(c, ax, ay, aw, ah, "ap1")
    c.add('<g clip-path="url(#ap1)">')
    stars(c, ax, ay, ax + aw, ay + ah - 50, 65, 1)
    gy = ay + ah - 24
    c.add(f'<rect x="{ax}" y="{gy}" width="{aw}" height="{ah}" fill="{SPACE_PANEL}"/><path d="M{ax} {gy}H{ax+aw}" stroke="{SPACE_LINE2}" stroke-width="2"/>')

    # Launch tower + retracting umbilical arms
    tx, th = 580, 260
    lat = "".join(f"M{tx} {gy-y}L{tx+26} {gy-y-26}M{tx+26} {gy-y}L{tx} {gy-y-26}" for y in range(0, th - 20, 26))
    c.add(f'<path d="M{tx} {gy}V{gy-th}M{tx+26} {gy}V{gy-th}{lat}" stroke="{SPACE_DIM}" stroke-width="2" fill="none"/>')
    c.add(f'<path class="arm1" d="M{tx+26} {gy-176}H{tx+44}" stroke="{SPACE_MUTE}" stroke-width="2.5" stroke-linecap="round"/>')
    c.add(f'<path class="arm2" d="M{tx+26} {gy-108}H{tx+44}" stroke="{SPACE_MUTE}" stroke-width="2.5" stroke-linecap="round"/>')

    rnd = random.Random(4)
    puffs, puff_css = [], []
    for i in range(12):
        dx = int(rnd.choice([-1, 1]) * rnd.uniform(28, 180))
        r = int(rnd.uniform(15, 26))
        puffs.append(f'<circle class="sm sm{i}" cx="640" cy="{gy-8}" r="{r}" fill="{SPACE_MUTE}" fill-opacity=".28"/>')
        puff_css.append(
            f".sm{i}{{animation:sm{i} 8.5s {i*0.07 - 1.4:.2f}s infinite}}"
            f"@keyframes sm{i}{{0%{{opacity:0;transform:translate(0,0) scale(.35)}}8%{{opacity:.95}}"
            f"55%{{opacity:.75;transform:translate({dx}px,-22px) scale(2.1)}}88%,100%{{opacity:0;transform:translate({int(dx*1.25)}px,-50px) scale(2.8)}}}}"
        )
    c.add("".join(puffs))
    c.add(f'<g class="ship"><g transform="translate(640 {gy-6})">{flame("fl", 74, 13)}{rocket_vertical()}</g></g>')
    c.add("</g>")
    c.add(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    # Footer telemetry strip
    c.text(44, 468, "THRUST 100%  ·  PITCH PROGRAM ACTIVE", 15, EMERALD, 600, "mono")
    c.text(W - 44, 468, "PAD 1, UZBEKISTAN  ·  41.2995° N", 15, INK2, 600, "mono", anchor="end")

    css = (
        ".ship{animation:up 8.5s -1.4s infinite}"
        "@keyframes up{0%{transform:translate(0,0);opacity:1}6%{transform:translate(1.5px,0)}9%{transform:translate(-1.5px,0)}"
        "12%{transform:translate(1px,0)}22%{transform:translate(0,0);animation-timing-function:cubic-bezier(.52,0,1,.45)}"
        "72%{transform:translate(0,-640px);opacity:1}78%,92%{transform:translate(0,-640px);opacity:0}95%{transform:translate(0,0);opacity:0}100%{transform:translate(0,0);opacity:1}}"
        f".arm1{{transform-origin:{tx+26}px {gy-176}px;animation:arm 8.5s -1.4s infinite}}"
        f".arm2{{transform-origin:{tx+26}px {gy-108}px;animation:arm 8.5s -1.4s infinite}}"
        "@keyframes arm{0%,14%{transform:rotate(0)}26%,90%{transform:rotate(-58deg)}100%{transform:rotate(0)}}"
        ".fl{transform-origin:0 0;animation:fl .12s infinite alternate}@keyframes fl{to{transform:scale(.8,.72)}}"
        ".sm{transform-box:fill-box;transform-origin:center;opacity:0}"
        + "".join(puff_css)
        + ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ship{transform:translate(0,-68px)}.arm1,.arm2{transform:rotate(-58deg)}.sm{opacity:.25}}"
    )
    c.save("launch-1.svg", css, "Stage 1: liftoff", "A rocket lifts off from Pad 1 inside a pitch-black optical viewport framed in dark COSMONOVA obsidian.")


# ───────────────────────────── stage 2: separation ─────────────────────────────
def stage2():
    c = Canvas(W, H, "s2")
    sheet(c, marks=False)
    mission_header(c, 2, "Stage separation", "Main engine cutoff. The booster tumbles away as the upper stage ignites.")

    ax, ay, aw, ah = 24, 126, W - 48, 308
    aperture_box(c, ax, ay, aw, ah, "ap2")
    c.add('<g clip-path="url(#ap2)">')
    stars(c, ax, ay, ax + aw, ay + ah - 40, 90, 2)
    earth_limb_in(c, ax, ay, aw, ah, top_rel=262)
    booster, upper = rocket_parts_horizontal()
    jx, jy = 520, ay + 136
    c.add(
        f'<g class="drift"><g transform="translate({jx} {jy})">'
        f'<g class="boost">{booster}<g class="bfl" transform="translate(-186 0)">{flame("fl", 58, 11, True)}</g></g>'
        f'<g class="up2"><circle class="flash" cx="0" cy="0" r="22" fill="#fff2cc"/>{upper}<g class="ufl" transform="translate(-12 0)">{flame("fl", 58, 9, True)}</g></g>'
        f"</g></g>"
    )
    c.add("</g>")
    c.add(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    c.text(44, 468, "ALT 68 KM  ·  MECO -> STAGE SEP -> SECO", 15, COBALT, 600, "mono")
    c.text(W - 44, 468, "UPPER STAGE IGNITION NOMINAL", 15, INK2, 600, "mono", anchor="end")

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
    c.save("launch-2.svg", css, "Stage 2: stage separation", "Above the Earth's limb, the booster separates in a flash and tumbles away while the upper stage ignites.")


# ───────────────────────────── stage 3: deploy ─────────────────────────────
def stage3():
    c = Canvas(W, H, "s3")
    sheet(c, marks=False)
    mission_header(c, 3, "Deploy the CubeSat", "Fairing jettisoned. The 3U satellite pushes clear and locks its solar wings.")

    ax, ay, aw, ah = 24, 126, W - 48, 308
    aperture_box(c, ax, ay, aw, ah, "ap3")
    c.add('<g clip-path="url(#ap3)">')
    stars(c, ax, ay, ax + aw, ay + ah - 40, 90, 5)
    earth_limb_in(c, ax, ay, aw, ah, top_rel=268)

    ux, uy = 310, ay + 124
    c.add(
        f'<g transform="translate({ux} {uy})">'
        f'<path d="M-130 -8L-146 -11V11L-130 8Z" fill="{SPACE_MUTE}"/><rect x="-130" y="-22" width="120" height="44" rx="2" fill="{SPACE_INK}"/>'
        f'<rect x="-60" y="-22" width="10" height="44" fill="{GLINT}"/>'
        f'<g class="fa"><path d="M-10 -22H50C80 -22 98 -12 110 0H-10Z" fill="{SPACE_MUTE}"/></g>'
        f'<g class="fb"><path d="M-10 22H50C80 22 98 12 110 0H-10Z" fill="{SPACE_DIM}"/></g></g>'
    )

    s = 0.44
    def iso(x, y, z): return ((x - y) * 0.866 * s, (x + y) * 0.5 * s - z * s)
    def poly(p): return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in p) + "Z"
    def wing(sx):
        out = []
        for k in range(2):
            xa, xb = sx * (56 + 104 * k), sx * (156 + 104 * k)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#102542" stroke="{GLINT}" stroke-width="1.5"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'

    sat = (
        wing(-1)
        + f'<path d="{poly([(-50,50,0),(50,50,0),(50,50,340),(-50,50,340)])}" fill="{SPACE_PANEL}" stroke="{SPACE_MUTE}" stroke-width="1.5"/>'
        + f'<path d="{poly([(50,-50,0),(50,50,0),(50,50,340),(50,-50,340)])}" fill="#182130" stroke="{SPACE_MUTE}" stroke-width="1.5"/>'
        + f'<path d="{poly([(-50,-50,340),(50,-50,340),(50,50,340),(-50,50,340)])}" fill="#222e42" stroke="{SPACE_MUTE}" stroke-width="1.5"/>'
        + wing(1)
    )
    c.add(f'<g class="sat"><g transform="translate({ux+24} {uy+56})">{sat}</g></g>')
    c.add("</g>")
    c.add(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    c.text(44, 468, "ALT 520 KM SSO  ·  SOLAR ARRAYS LOCKED", 15, EMERALD, 600, "mono")
    c.text(W - 44, 468, "3U CUBESAT  ·  10 × 10 × 34 CM", 15, INK2, 600, "mono", anchor="end")

    css = (
        ".fa{transform-origin:-10px -22px;animation:fa 10s -5.6s infinite}"
        "@keyframes fa{0%,8%{transform:rotate(0);opacity:1}24%,90%{transform:translate(34px,-50px) rotate(-32deg);opacity:1}95%,100%{transform:translate(34px,-50px) rotate(-32deg);opacity:0}}"
        ".fb{transform-origin:-10px 22px;animation:fb 10s -5.6s infinite}"
        "@keyframes fb{0%,8%{transform:rotate(0);opacity:1}24%,90%{transform:translate(34px,46px) rotate(30deg);opacity:1}95%,100%{transform:translate(34px,46px) rotate(30deg);opacity:0}}"
        f".sat{{transform-origin:{ux+24}px {uy+56}px;animation:st 10s -5.6s infinite " + EASE + "}"
        "@keyframes st{0%,18%{transform:translate(0,0) scale(.55);opacity:0}24%{opacity:1}"
        "48%{transform:translate(450px,-22px) scale(1);opacity:1}90%{transform:translate(500px,-30px) scale(1);opacity:1}96%,100%{transform:translate(500px,-30px) scale(1);opacity:0}}"
        ".w{animation:wg 10s -5.6s infinite " + EASE + "}"
        "@keyframes wg{0%,46%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}64%,100%{transform:rotate(30deg) scaleX(1) rotate(-30deg)}}"
        ".tw{animation:tw 3s infinite}@keyframes tw{50%{opacity:.2}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.fa{transform:translate(34px,-50px) rotate(-32deg)}.fb{transform:translate(34px,46px) rotate(30deg)}.sat{transform:translate(470px,-26px) scale(1);opacity:1}.w{transform:rotate(30deg) scaleX(1) rotate(-30deg)}}"
    )
    c.save("launch-3.svg", css, "Stage 3: deploy the CubeSat", "The fairing opens, a 3U CubeSat slides clear and unfolds its solar wings inside a black orbital aperture.")


# ───────────────────────────── stage 4: 3 selectable New Tashkent targets ─────────────────────────────
TARGETS = [
    (
        "launch-4-complex.svg",
        "CHG-0009",
        "Target A — Sports Complex",
        [
            "Open ground in 2023 along the corridor.",
            "By 2025 a large blue-roofed arena complex",
            "and surrounding halls triggered Tier A.",
        ],
    ),
    (
        "launch-4-stadium.svg",
        "CHG-0012",
        "Target B — New Stadium",
        [
            "In August 2023 this plot was bare earth.",
            "By August 2025 an entire stadium stood",
            "here, and our pipeline outlined it in red.",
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
    sheet(c, grid=True, marks=False)
    mission_header(c, 4, f"First light: {title}", "Nadir camera locked onto your chosen New Tashkent sector.", right_tag=sid)

    # Left half: Dark COSMONOVA target survey dossier (ZERO nested box)
    c.runs(
        44,
        172,
        [
            (sid, INK, "mono", 700),
            (f"   ·   {meta['area_ha']:.2f} ha   ·   Tier A (Rank #{meta['rank']})", COBALT, "mono", 600),
        ],
        19,
    )
    change_label = meta["change"].replace("_", " ")
    c.text(44, 204, f"{meta['lat']:.4f}° N   {meta['lon']:.4f}° E   ·   {change_label}", 15, INK3, 600, "mono")
    c.add(f'<path d="M44 226H590" stroke="{RULE}" stroke-width="1.4"/>')
    for i, l in enumerate(copy_lines):
        c.text(44, 272 + i * 35, l, 22, INK2, 500)
    c.text(44, 412, "First light confirmed.", 26, EMERALD, 700, "display")
    c.text(44, 446, "Try another site or find this one on the map.", 19, INK, 500)
    c.text(44, 526, "Contains modified Copernicus Sentinel data, 2023 to 2025.", 14, INK3, 500)

    # Right half: Pitch-black optical satellite imaging bay!
    bx, by, bw, bh = 636, 126, 616, 412
    aperture_box(c, bx, by, bw, bh, "ap4")
    c.add('<g clip-path="url(#ap4)">')
    # Random accepts a string seed directly. Python's hash(sid) varies per run.
    stars(c, bx, by, bx + bw, by + 130, 45, sid)

    S = 296
    ix = bx + (bw - S) // 2
    iy = by + 76
    sx, sy = ix + S / 2, by + 32

    def uri(p):
        return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()

    d = os.path.join(ROOT, "assets", "src", "sites")
    c.add(f'<path class="beam" d="M{sx-6} {sy+14}L{ix} {iy}H{ix+S}L{sx+6} {sy+14}Z" fill="{GLINT}" fill-opacity=".12"/>')
    c.add(
        f'<g transform="translate({sx} {sy})"><rect x="-10" y="-12" width="20" height="24" rx="1" fill="#222e42" stroke="{SPACE_MUTE}" stroke-width="1.4"/>'
        f'<rect x="-64" y="-6" width="48" height="12" fill="#102542" stroke="{GLINT}" stroke-width="1.3"/>'
        f'<rect x="16" y="-6" width="48" height="12" fill="#102542" stroke="{GLINT}" stroke-width="1.3"/>'
        f'<circle cx="0" cy="14" r="4" fill="{GLINT}"/></g>'
    )

    c.add(
        f'<clipPath id="im"><rect width="{S}" height="{S}" rx="2"/></clipPath>'
        f'<g transform="translate({ix} {iy})"><g clip-path="url(#im)">'
        f'<image href="{uri(os.path.join(d, f"{sid}-2023.jpg"))}" width="{S}" height="{S}"/>'
        f'<g class="new"><image href="{uri(os.path.join(d, f"{sid}-2025.jpg"))}" width="{S}" height="{S}"/></g>'
        f'<g class="scan"><rect y="-2" width="{S}" height="3" fill="{GLINT}"/></g></g>'
        f'<rect x=".75" y=".75" width="{S-1.5}" height="{S-1.5}" rx="2" fill="none" stroke="{SPACE_LINE2}" stroke-width="1.5"/></g>'
    )
    c.text(ix, iy + S + 26, "AUG 2023", 14, SPACE_DIM, 600, "mono")
    c.text(ix + S, iy + S + 26, "AUG 2025", 14, GLINT, 600, "mono", anchor="end")
    c.add("</g>")
    c.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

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
        f"A 3U CubeSat beams down onto a real Sentinel-2 crop of {sid} ({meta['area_ha']:.2f} ha) in New Tashkent inside an optical viewport, revealing 2025 construction outlined in red.",
    )


def build():
    site_meta = load_site_meta()
    console()
    stage1()
    stage2()
    stage3()
    for fname, sid, title, copy_lines in TARGETS:
        stage4_target(fname, sid, title, copy_lines, site_meta[sid])
