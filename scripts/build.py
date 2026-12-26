"""Builds every graphic in the Dark COSMONOVA Architectural Flight Folio system
and compiles README.md from scripts/README.template.md.

    uv run --with-requirements scripts/requirements.txt python scripts/build.py
"""
import base64
import hashlib
import math
import os
from pathlib import Path
import random
import re

from svgkit import *
import cards
import launch
import skyline
import showcase
import discovery
import tool_cards

ROOT = os.path.join(HERE, "..")


def pt(cx, cy, r, bearing):
    a = math.radians(bearing)
    return cx + r * math.sin(a), cy - r * math.cos(a)


# ───────────────────────────── hero: Dark COSMONOVA Dossier + Pitch-Black Optical Radar Aperture ─────────────────────────────
BLIPS = [
    # label, bearing, range, color, ambition?, anchor, dx, dy
    ("Review queue", 44, 54, GLINT, False, "start", 14, 6),
    ("VibeStudio", 140, 54, SIGNAL, False, "start", 14, 6),
    ("Eco-marathon car", 248, 54, AMBER_DARK, False, "end", -14, 6),
    ("CV research", 16, 124, GLINT, True, "start", 14, 6),
    ("VibeStudio v1", 128, 126, SIGNAL, True, "start", 12, 5),
    ("Hardware startup", 204, 160, AMBER_DARK, True, "end", -14, 5),
    ("CubeSat in orbit", 322, 180, GLINT, True, "end", -14, -4),
]


def hero():
    W, H = 1280, 624
    c = Canvas(W, H, "hero")
    sheet(c, grid=True, marks=False)
    T = 8
    css = []

    # Top architectural title-block bar
    c.add(f'<rect x="2" y="2" width="{W-4}" height="48" fill="{PAPER2}"/>')
    c.add(f'<path d="M0 50H{W}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.text(44, 31, "TASHKENT, UZBEKISTAN  ·  41.2995° N  69.2401° E", 14, INK2, 600, "mono")
    c.add(f'<circle class="led" cx="956" cy="25" r="5" fill="{EMERALD}"/>')
    c.text(970, 31, "Online", 15, INK, 700, "display")
    c.text(1236, 31, "ACTIVE SINCE 2022", 14, GLINT, 600, "mono", anchor="end")

    # Left dossier column (x=0..638)
    size = 104
    while c.width("Abdulbosit", size, 700, "display", track=-22) > 544:
        size -= 2
    c.text(44, 168, "Abdulbosit", size, INK, 700, "display", track=-22)
    c.text(48, 224, "Software for satellites and AI agents.", 25, INK, 600)
    c.text(48, 258, "Hardware for the road, the workshop and, next, orbit.", 23, INK2, 500)

    # Ruled specification ledger directly on the plate (ZERO nested card!)
    rows = [
        ("Orbit", "Change detection over New Tashkent", "tracking", COBALT),
        ("Agents", "VibeStudio, a studio beside coding agents", "building", SIGNAL),
        ("Machines", "Carbon-fibre car shell, CNC, 3D printers", "on the bench", AMBER),
    ]
    y0 = 310
    for i, (name, desc, status, col) in enumerate(rows):
        y = y0 + i * 74
        c.add(f'<path d="M48 {y-14}H596" stroke="{BORDER if i == 0 else RULE}" stroke-width="{1.5 if i == 0 else 1.2}"/>')
        c.add(f'<rect class="p{i}" x="48" y="{y+8}" width="11" height="11" rx="1" fill="{col}"/>')
        c.text(72, y + 19, name, 22, INK, 700, "display")
        c.text(72, y + 46, desc, 17, INK2, 500)
        c.tag(596, y + 20, status, fg=col, border=col, bg=PAPER2, size=13, anchor="end")
        css.append(f".p{i}{{animation:led 2.4s {i*0.8:.1f}s infinite}}")
    c.add(f'<path d="M48 {y0+208}H596" stroke="{BORDER}" stroke-width="1.5"/>')
    c.text(48, 578, "Team lead at COSMONOVA  ·  Uzbekistan", 17, INK2, 600)

    # Right half: Pitch-Black Optical Radar Aperture Bay (sharp vertical seam!)
    ax, ay, aw, ah = 638, 50, W - 640, H - 52
    c.add(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="{APERTURE}"/>')
    c.add(f'<path d="M{ax} {ay}V{H}" stroke="{BORDER}" stroke-width="1.8"/>')

    cx, cy, R = ax + aw / 2, ay + ah / 2 - 10, 200
    c.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{SPACE_PANEL}"/>')
    for r in (R / 3, 2 * R / 3, R):
        c.add(
            f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{SPACE_LINE2 if r == R else SPACE_LINE}" '
            f'stroke-width="{1.6 if r == R else 1.2}"/>'
        )
    c.add(f'<path d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}" stroke="{SPACE_LINE}" stroke-width="1.1"/>')

    ticks = []
    for a in range(0, 360, 5):
        r2 = R + (11 if a % 30 == 0 else 5)
        x1, y1 = pt(cx, cy, R, a)
        x2, y2 = pt(cx, cy, r2, a)
        ticks.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
    c.add(f'<path d="{"".join(ticks)}" stroke="{SPACE_DIM}" stroke-width="1.3"/>')
    for a in range(0, 360, 30):
        x, y = pt(cx, cy, R + 24, a)
        c.text(x, y + 5, f"{a:03d}", 13, SPACE_DIM, 500, "mono", anchor="middle")

    for r, lab in ((R / 3, "now"), (2 * R / 3, "next"), (R, "target")):
        c.text(cx - 8, cy + r - 6, lab, 13, SPACE_MUTE, 500, "mono", anchor="end", halo=SPACE_PANEL)

    # Radar sweep beam
    wedges = []
    for a1, a2, op in ((-42, -26, 0.04), (-26, -14, 0.09), (-14, -5, 0.16), (-5, 0, 0.25)):
        x1, y1 = pt(cx, cy, R, a1)
        x2, y2 = pt(cx, cy, R, a2)
        wedges.append(f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}Z" fill="{GLINT}" fill-opacity="{op}"/>')
    c.add(f'<g class="sweep">{"".join(wedges)}<path d="M{cx} {cy}V{cy-R}" stroke="{GLINT}" stroke-width="2.2" stroke-opacity=".95"/></g>')
    css.append(f".sweep{{transform-origin:{cx}px {cy}px;animation:spin {T}s linear infinite}}")

    for i, (lab, b, r, col, amb, anc, dx, dy) in enumerate(BLIPS):
        x, y = pt(cx, cy, r, b)
        delay = -(T - b / 360 * T)
        c.add(f'<circle class="r{i}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="none" stroke="{col}" stroke-width="2"/>')
        css.append(f".r{i}{{transform-origin:{x:.1f}px {y:.1f}px;animation:burst {T}s {delay:.2f}s linear infinite}}")
        if amb:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{SPACE_PANEL}" stroke="{col}" stroke-width="2.4" stroke-dasharray="3.2 2.4"/>')
        else:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{col}"/>')
        css.append(f".b{i}{{animation:blip {T}s {delay:.2f}s linear infinite}}")
        big = lab == "CubeSat in orbit"
        c.text(
            x + dx,
            y + dy,
            lab,
            17 if big else 15,
            SPACE_INK if big else SPACE_MUTE,
            700 if big else 600,
            "display" if big else "sans",
            anchor=anc,
            halo=SPACE_PANEL,
        )

    # Bottom-right legend inside optical bay
    c.add(f'<circle cx="{ax+330}" cy="{H-26}" r="5.5" fill="{SPACE_INK}"/>')
    c.text(ax + 344, H - 20, "built or running", 14, SPACE_MUTE, 500)
    c.add(f'<circle cx="{ax+486}" cy="{H-26}" r="5.5" fill="none" stroke="{SPACE_MUTE}" stroke-width="2" stroke-dasharray="3.2 2.4"/>')
    c.text(ax + 500, H - 20, "ambition", 14, SPACE_MUTE, 500)

    # Re-stroke crisp outer drafting frame over aperture edge
    c.add(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="3" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    css += [
        "@keyframes spin{to{transform:rotate(360deg)}}",
        "@keyframes blip{0%{opacity:1}55%{opacity:.5}100%{opacity:.5}}",
        "@keyframes burst{0%{transform:scale(1);opacity:.9}28%{transform:scale(3.2);opacity:0}100%{opacity:0}}",
        "@keyframes led{0%,100%{opacity:1}50%{opacity:.32}}",
        ".led{animation:led 1.6s infinite}",
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}",
    ]
    c.save(
        "hero.svg",
        "".join(css),
        "Abdulbosit",
        "A dark COSMONOVA obsidian dossier plate beside a pitch-black orbital radar bay mapping Abdulbosit's live projects and ambitions out to a 3U CubeSat in orbit.",
    )


# ───────────────────────────── flight plan (Dark COSMONOVA Trajectory Chart) ─────────────────────────────
EVENTS = [
    (0.00, "Liftoff, 2022", ["First repositories:", "Telegram bots in Uzbek"], 50, -84, "start", False),
    (0.19, "Max-Q", ["Computer vision: YOLO,", "licence-plate reading"], 24, 4, "start", False),
    (0.35, "Stage separation", ["Carbon-fibre shell for a", "Shell Eco-marathon car"], 24, 14, "start", False),
    (0.50, "Now", ["Team lead at COSMONOVA,", "building VibeStudio"], -12, -106, "start", True),
    (0.67, "Orbit insertion", ["VibeStudio v1, used by", "real teams"], -10, 44, "start", True),
    (0.84, "Transfer burn", ["A hardware company:", "printers, CNC, robots"], -10, 46, "start", True),
    (0.985, "Target orbit", ["A CubeSat from Uzbekistan", "imaging the Earth"], 6, -100, "end", True),
]


def flight():
    W, H = 1280, 568
    c = Canvas(W, H, "flight")
    sheet(c, grid=True)

    c.text(50, 68, "Flight plan", 34, INK, 700, "display", track=-14)
    c.text(50, 100, "From first commit to orbit", 19, INK2, 500)

    # Top-center legend in crisp COSMONOVA ink
    c.add(f'<path d="M462 60H506" stroke="{INK}" stroke-width="3"/>')
    c.text(516, 66, "flown", 16, INK, 600)
    c.add(f'<path d="M594 60H638" stroke="{AMBER}" stroke-width="3" stroke-dasharray="7 6"/>')
    c.text(648, 66, "planned", 16, AMBER, 600)

    # Pitch-black Earth horizon base at bottom
    ER, ecx, ecy = 4200, 640, 506 + 4200
    c.add(f'<clipPath id="fc"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="2"/></clipPath><g clip-path="url(#fc)">')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER}" fill="{APERTURE}" stroke="{GLINT}" stroke-opacity=".75" stroke-width="1.8"/>')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER+10}" fill="none" stroke="{GLINT}" stroke-opacity=".22" stroke-width="1.2" stroke-dasharray="4 4"/>')
    for y in (176, 260, 344, 428):
        c.add(f'<path d="M42 {y}H{W-42}" stroke="{RULE}" stroke-width="1" stroke-dasharray="2 6"/>')
    c.add("</g>")

    gx = lambda x: ecy - math.sqrt(ER ** 2 - (x - ecx) ** 2)
    x0 = 104
    y0 = gx(x0)
    top = 180

    def traj(s):
        return x0 + 1110 * s ** 1.55, y0 - (y0 - top) * (1 - (1 - s) ** 2.85)

    N = 240
    pts = [traj(i / N) for i in range(N + 1)]
    now_i = int(0.50 * N)
    d_flown = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[: now_i + 1])
    d_plan = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[now_i:])
    c.add(f'<path d="{d_plan}" fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="8 6" class="march"/>')
    c.add(f'<path d="{d_flown}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
    c.add(f'<path d="M{x0-16} {y0}H{x0+16}M{x0-9} {y0}L{x0} {y0-9}L{x0+9} {y0}" stroke="{INK2}" stroke-width="2.2" fill="none"/>')

    for s, ev, lines, lxo, lyo, anc, stem in EVENTS:
        x, y = traj(s)
        future = s > 0.5
        if stem:
            sy_end = y + lyo + (58 if lyo < 0 else -16)
            c.add(f'<path d="M{x:.1f} {y:.1f}L{x:.1f} {sy_end:.1f}" stroke="{BORDER}" stroke-width="1.3" stroke-dasharray="2 3"/>')
        if ev == "Now":
            c.add(f'<circle class="nowring" cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="{GLINT}" stroke-width="2.4"/>')
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{GLINT}"/>')
        elif future:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{PAPER}" stroke="{AMBER}" stroke-width="2.8"/>')
        else:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{INK}"/>')
        evcol = GLINT if ev == "Now" else (AMBER if future else INK3)
        lx, ly = x + lxo, y + lyo
        c.text(lx, ly, ev, 16, evcol, 600, "mono", anchor=anc, halo=PAPER)
        for k, l in enumerate(lines):
            c.text(
                lx,
                ly + 25 + k * 24,
                l,
                18,
                INK if ev in ("Now", "Target orbit") else INK2,
                700 if ev in ("Now", "Target orbit") else 500,
                anchor=anc,
                halo=PAPER,
            )

    rocket = (
        f'<g class="rk"><path d="M-15 -5.5L6 -5.5L17 0L6 5.5L-15 5.5Z" fill="{INK}"/>'
        f'<path d="M-15 -5.5L-21 -10.5L-17 -4.5ZM-15 5.5L-21 10.5L-17 4.5Z" fill="{INK2}"/>'
        f'<path class="flame" d="M-16 -3.5L-34 0L-16 3.5Z" fill="{AMBER}"/>'
        f'<animateMotion dur="9s" begin="-3.8s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;0.75;1" '
        f'calcMode="spline" keySplines=".45 0 .55 1;0 0 1 1" path="{d_flown}"/></g>'
    )
    c.add(rocket)
    nx, ny = traj(0.50)
    css = (
        ".march{animation:march 1.4s linear infinite}@keyframes march{to{stroke-dashoffset:-14}}"
        f".nowring{{transform-origin:{nx:.1f}px {ny:.1f}px;animation:ring 2.2s infinite}}"
        "@keyframes ring{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}"
        ".flame{transform-origin:-16px 0;animation:fl .18s infinite alternate}@keyframes fl{to{transform:scaleX(.6)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.rk{display:none}}"
    )
    c.save(
        "flight-plan.svg",
        css,
        "Flight plan",
        "A dark COSMONOVA launch trajectory from first commit in 2022 through COSMONOVA and VibeStudio to a CubeSat from Uzbekistan.",
    )


# ───────────────────────────── pillar tiles (3 distinct tactile plates!) ─────────────────────────────
def tile_base(name, sub, col):
    c = Canvas(600, 464, name)
    sheet(c, rx=3, marks=False)
    c.add(f'<path d="M0 334H600" stroke="{BORDER}" stroke-width="1.6"/>')
    c.add(f'<rect x="34" y="362" width="14" height="14" rx="1" fill="{col}"/>')
    c.text(60, 384, name, 44, INK, 700, "display", track=-14)
    c.text(34, 430, sub, 23, INK2, 500)
    return c


def tile_orbit():
    """Pitch-black orbital pixel aperture recessed inside dark COSMONOVA plate."""
    c = tile_base("Orbit", "Watching the ground change", COBALT)
    rnd = random.Random(5)
    CS = 20
    X0, Y0, C, R = 34, 28, 26, 14
    patch = {(c_, r) for r in range(4, 9) for c_ in range(9, 16) if not (r in (4, 8) and c_ in (9, 15))}
    spots = {(3, 10), (4, 10), (20, 3), (21, 3), (21, 4), (19, 11), (20, 11)}

    def layer(after):
        o = []
        for r in range(R):
            for cc in range(C):
                L = 22 + ((cc // 5 + r // 4) % 3) * 6 + rnd.randint(-2, 2)
                col = hexc(L - 2, L + 2, L + 8)
                if after and (cc, r) in patch:
                    v = rnd.randint(140, 180)
                    col = hexc(v + 4, v + 2, v)
                if after and (cc, r) in spots:
                    v = rnd.randint(200, 220)
                    col = hexc(v, v + 3, v + 6)
                o.append(f'<rect x="{cc*CS}" y="{r*CS}" width="{CS+.4}" height="{CS+.4}" fill="{col}"/>')
        return "".join(o)

    def outline(cells):
        e = []
        for (cc, r) in cells:
            x, y = cc * CS, r * CS
            if (cc, r - 1) not in cells: e.append(f"M{x} {y}H{x+CS}")
            if (cc, r + 1) not in cells: e.append(f"M{x} {y+CS}H{x+CS}")
            if (cc - 1, r) not in cells: e.append(f"M{x} {y}V{y+CS}")
            if (cc + 1, r) not in cells: e.append(f"M{x+CS} {y}V{y+CS}")
        return "".join(e)

    PW, PH = C * CS, R * CS
    c.add(f'<clipPath id="oc"><rect width="{PW}" height="{PH}" rx="2"/></clipPath>')
    c.add(
        f'<g transform="translate({X0} {Y0})"><g clip-path="url(#oc)"><g>{layer(False)}</g><g class="scan">{layer(True)}'
        f'<path d="{outline(patch)}{outline({(3,10),(4,10)})}{outline({(20,3),(21,3),(21,4)})}{outline({(19,11),(20,11)})}" '
        f'fill="none" stroke="{SIGNAL}" stroke-width="3" stroke-linecap="square"/></g>'
        f'<g class="beam"><rect x="0" y="-28" width="{PW}" height="28" fill="{GLINT}" fill-opacity=".18"/>'
        f'<rect x="0" y="-1" width="{PW}" height="2.8" fill="{GLINT}"/></g></g>'
        f'<rect x="0" y="0" width="{PW}" height="{PH}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/></g>'
    )
    css = (
        ".scan{clip-path:inset(0 0 100% 0);animation:sc 7s -4s infinite cubic-bezier(.45,0,.55,1)}"
        ".beam{animation:bm 7s -4s infinite cubic-bezier(.45,0,.55,1)}"
        f"@keyframes bm{{0%,6%{{transform:translateY(0);opacity:1}}52%{{transform:translateY({PH}px);opacity:1}}"
        f"56%,100%{{transform:translateY({PH}px);opacity:0}}}}"
        "@keyframes sc{0%,6%{clip-path:inset(0 0 100% 0);opacity:1}52%,86%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.scan{animation:none;clip-path:none}.beam{animation:none;opacity:0}}"
    )
    c.save("tile-orbit.svg", css, "Orbit", "A satellite scan line sweeps a pitch-black optical pixel window, revealing new construction outlined in red.")


def tile_agents():
    """Dark studio wireframe + red-pen markup -> pitch-black MCP Agent bay."""
    c = tile_base("Agents", "Showing the agent what's wrong", SIGNAL)
    px, py, pw, ph = 34, 28, 336, 280
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="2" fill="{PAPER2}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.add(f'<path d="M{px} {py+34}H{px+pw}" stroke="{RULE}" stroke-width="1.5"/>')
    for i in range(3):
        c.add(f'<circle cx="{px+20+i*18}" cy="{py+17}" r="5" fill="{BORDER}"/>')
    c.add(f'<rect x="{px+26}" y="{py+62}" width="210" height="18" rx="1" fill="{BORDER}"/>')
    c.add(f'<rect x="{px+26}" y="{py+94}" width="260" height="11" rx="1" fill="{RULE}"/>')
    c.add(f'<rect x="{px+26}" y="{py+116}" width="210" height="11" rx="1" fill="{RULE}"/>')
    bx, by, bw, bh = px + 26, py + 166, 150, 54
    c.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="2" fill="#182232" stroke="{BORDER}" stroke-width="1.6"/>')
    c.add(f'<rect x="{bx+30}" y="{by+23}" width="88" height="9" rx="1" fill="{INK3}"/>')
    box = f"M{bx-9} {by+2}L{bx+bw+8} {by-4}L{bx+bw+5} {by+bh+7}L{bx-7} {by+bh+5}Z"
    c.add(f'<path class="pen" d="{box}" pathLength="1" fill="none" stroke="{SIGNAL}" stroke-width="4.8" stroke-linecap="round" stroke-linejoin="round"/>')

    c.add('<g class="pin">')
    c.add(f'<circle cx="{bx+bw+8}" cy="{by-6}" r="16" fill="{SIGNAL}"/>')
    c.text(bx + bw + 8, by + 1, "1", 20, "#ffffff", 700, "display", anchor="middle")
    c.add("</g>")

    # Pitch-black MCP Agent bay right beside the wireframe
    ax = 392
    c.add(f'<rect x="{ax}" y="{py}" width="174" height="{ph}" rx="2" fill="{APERTURE}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.text(ax + 18, py + 34, "MCP", 22, SPACE_INK, 700, "mono")
    c.add(f'<circle class="ok" cx="{ax+150}" cy="{py+26}" r="6" fill="{TIER_A_DARK}"/>')
    for i, (lab, col) in enumerate((("PNG", SIGNAL), ("DOM", GLINT), ("CSS", AMBER_DARK))):
        yy = py + 58 + i * 56
        c.add(f'<g class="chip c{i}"><rect x="{ax+14}" y="{yy}" width="146" height="44" rx="2" fill="{SPACE_PANEL}" stroke="{SPACE_LINE2}" stroke-width="1.2"/>')
        c.add(f'<rect x="{ax+24}" y="{yy+13}" width="8" height="18" rx="1" fill="{col}"/>')
        c.text(ax + 44, yy + 30, lab, 20, SPACE_INK, 700, "mono")
        c.add("</g>")

    c.add('<g class="done">')
    c.add(f'<rect x="{ax+14}" y="{py+228}" width="146" height="36" rx="2" fill="#0f2b1c" stroke="{TIER_A_DARK}" stroke-width="1.6"/>')
    c.text(ax + 87, py + 252, "FIXED", 17, TIER_A_DARK, 700, "mono", anchor="middle")
    c.add("</g>")

    cur = (
        f'<g class="cur"><path d="M0 0L0 24L7 17L11 28L16 26L11 16L20 16Z" fill="{INK}" stroke="{PAPER}" stroke-width="1.6"/>'
        f'<animateMotion dur="7s" begin="-4.6s" repeatCount="indefinite" keyTimes="0;0.18;0.42;0.55;1" keyPoints="0;0.33;0.66;1;1" calcMode="linear" '
        f'path="M300 290L{bx-9} {by+2}L{bx+bw+8} {by+bh+6}L510 140"/></g>'
    )
    c.add(cur)
    css = (
        ".pen{stroke-dasharray:1;stroke-dashoffset:1;animation:pen 7s -4.6s infinite}"
        "@keyframes pen{0%,18%{stroke-dashoffset:1;opacity:1}42%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
        ".pin{opacity:0;animation:pop 7s -4.6s infinite}@keyframes pop{0%,42%{opacity:0}46%,92%{opacity:1}100%{opacity:0}}"
        ".chip{opacity:0;animation:chip 7s -4.6s infinite}"
        "@keyframes chip{0%,54%{opacity:0;transform:translateX(-26px)}62%,92%{opacity:1;transform:translateX(0)}100%{opacity:0}}"
        ".c1{animation-delay:-4.35s}.c2{animation-delay:-4.1s}"
        ".done,.ok{opacity:0;animation:dn 7s -4.6s infinite}@keyframes dn{0%,74%{opacity:0}80%,94%{opacity:1}100%{opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.pen{animation:none;stroke-dashoffset:0}.pin,.chip,.done,.ok{animation:none;opacity:1}.cur{display:none}}"
    )
    c.save("tile-agents.svg", css, "Agents", "A red-pen box drawn on a dark browser wireframe sends PNG, DOM, and CSS data to a pitch-black MCP agent bay.")


def tile_machines():
    """Pitch-black carbon-fibre CNC chamber recessed inside dark COSMONOVA plate."""
    c = tile_base("Machines", "Shells, toolpaths and wheels", AMBER)
    c.add(f'<rect x="34" y="28" width="532" height="280" rx="2" fill="{APERTURE}" stroke="{BORDER}" stroke-width="1.6"/>')
    g = "".join(f"M{x} 290V302" for x in range(58, 550, 24))
    c.add(f'<path d="M50 290H550" stroke="{SPACE_LINE2}" stroke-width="2.2"/><path d="{g}" stroke="{SPACE_LINE}" stroke-width="1.3"/>')
    c.add(f'<path d="M50 72H550" stroke="{SPACE_LINE2}" stroke-width="1.5" stroke-dasharray="5 5"/>')

    shell = "M76 274C98 192 176 122 300 110C418 102 512 162 530 256L530 274Z"
    c.add(f'<path d="{shell}" fill="{SPACE_PANEL}" stroke="{SPACE_LINE2}" stroke-width="2"/>')
    for i, off in enumerate((20, 10, 0)):
        c.add(
            f'<path class="ly l{2-i}" d="{shell}" pathLength="1" fill="none" '
            f'stroke="{AMBER_DARK if off == 0 else SPACE_MUTE}" stroke-opacity="{1 if off == 0 else .45}" '
            f'stroke-width="{3.8 if off == 0 else 1.6}" stroke-linejoin="round" '
            f'style="transform-origin:300px 274px;transform:scale({1 - off/220:.3f})"/>'
        )

    c.add(f'<path class="win" d="M250 142C300 124 358 124 406 140L392 169C348 159 300 159 262 171Z" fill="#102542" stroke="{GLINT}" stroke-width="1.8"/>')
    for wx in (154, 444):
        c.add(
            f'<g class="wheel"><circle cx="{wx}" cy="276" r="25" fill="{APERTURE}" stroke="{SPACE_INK}" stroke-width="3.2"/>'
            f'<g class="spoke" style="transform-origin:{wx}px 276px">'
            f'<path d="M{wx-15} 276H{wx+15}M{wx} 261V291" stroke="{SPACE_MUTE}" stroke-width="1.8"/>'
            f"</g>"
            f'<circle cx="{wx}" cy="276" r="6.5" fill="{AMBER}"/></g>'
        )

    c.add('<clipPath id="mclip"><rect x="40" y="72" width="520" height="232"/></clipPath><g clip-path="url(#mclip)">')
    c.add(
        f'<g class="nozzle">'
        f'<path d="M0 -40V-220" stroke="{SPACE_LINE2}" stroke-width="2.4"/>'
        f'<rect x="-16" y="-42" width="32" height="15" rx="2" fill="{SPACE_MUTE}"/>'
        f'<path d="M-9 -27H9L4 -9L0 0L-4 -9Z" fill="{SPACE_INK}"/>'
        f'<circle cx="0" cy="0" r="3.8" fill="{AMBER}"/>'
        f'<animateMotion dur="8s" begin="-5.4s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;0.58;1" calcMode="linear" path="{shell}"/></g></g>'
    )
    c.text(548, 58, "CARBON SHELL", 16, SPACE_MUTE, 600, "mono", anchor="end")

    css = (
        ".ly{stroke-dasharray:1;stroke-dashoffset:1;animation:ly 8s -5.4s infinite linear}"
        "@keyframes ly{0%{stroke-dashoffset:1;opacity:1}58%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
        ".l1{animation-delay:-5.15s}.l2{animation-delay:-4.9s}"
        ".win{opacity:0;animation:wv 8s -5.4s infinite}@keyframes wv{0%,56%{opacity:0}64%,92%{opacity:1}100%{opacity:0}}"
        ".wheel{opacity:0;animation:wh 8s -5.4s infinite}@keyframes wh{0%,60%{opacity:0}68%,92%{opacity:1}100%{opacity:0}}"
        ".spoke{animation:sp 2.2s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ly{stroke-dashoffset:0;opacity:1}.win,.wheel{opacity:1}.nozzle{display:none}}"
    )
    c.save("tile-machines.svg", css, "Machines", "A CNC/3DP toolhead traces an eco-marathon carbon-fibre shell inside a pitch-black fabrication chamber.")


# ───────────────────────────── 3D CubeSat (ASCII STL) ─────────────────────────────
def cubesat_stl():
    tris = []

    def box(x0, y0, z0, x1, y1, z1):
        v = [
            (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
            (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
        ]
        for a, b, cc, n in (
            (0, 2, 1, (0, 0, -1)), (0, 3, 2, (0, 0, -1)),
            (4, 5, 6, (0, 0, 1)), (4, 6, 7, (0, 0, 1)),
            (0, 1, 5, (0, -1, 0)), (0, 5, 4, (0, -1, 0)),
            (3, 7, 6, (0, 1, 0)), (3, 6, 2, (0, 1, 0)),
            (0, 4, 7, (-1, 0, 0)), (0, 7, 3, (-1, 0, 0)),
            (1, 2, 6, (1, 0, 0)), (1, 6, 5, (1, 0, 0)),
        ):
            tris.append((n, v[a], v[b], v[cc]))

    def cyl(cx, cy, z0, z1, r, n=24):
        for i in range(n):
            a1, a2 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
            p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
            nm = (math.cos((a1 + a2) / 2), math.sin((a1 + a2) / 2), 0)
            tris.append((nm, (*p1, z0), (*p2, z0), (*p2, z1)))
            tris.append((nm, (*p1, z0), (*p2, z1), (*p1, z1)))
            tris.append(((0, 0, -1), (cx, cy, z0), (*p2, z0), (*p1, z0)))

    box(-46, -46, 0, 46, 46, 340.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(
                sx * 50 - (8.5 if sx > 0 else 0),
                sy * 50 - (8.5 if sy > 0 else 0),
                -7,
                sx * 50 + (0 if sx > 0 else 8.5),
                sy * 50 + (0 if sy > 0 else 8.5),
                347.5,
            )
    for zmid in (111, 224):
        box(-48, -48, zmid, 48, 48, zmid + 5)

    for sx in (-1, 1):
        for k in range(2):
            a = 56 + k * 104
            x_lo, x_hi = min(sx * a, sx * (a + 100)), max(sx * a, sx * (a + 100))
            box(x_lo, -1.6, 20, x_hi, 1.6, 320)
            box(x_lo, -3.2, 20, x_hi, 3.2, 26)
            box(x_lo, -3.2, 314, x_hi, 3.2, 320)
        box(min(sx * 50, sx * 56), -3.5, 158, max(sx * 50, sx * 56), 3.5, 182)

    cyl(0, 0, -34, 0, 34)
    cyl(0, 0, -44, -34, 24)
    box(-18, 46, 260, 18, 62, 296)
    for ang in (0, 90, 180, 270):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        box(
            min(0, dx * 170) - 1.5,
            min(0, dy * 170) - 1.5,
            341,
            max(0, dx * 170) + 1.5,
            max(0, dy * 170) + 1.5,
            344,
        )

    out = ["solid cubesat"]
    for n, a, b, cc in tris:
        out.append(
            f"facet normal {n[0]:.3g} {n[1]:.3g} {n[2]:.3g}\nouter loop\n"
            f"vertex {a[0]:.1f} {a[1]:.1f} {a[2]:.1f}\n"
            f"vertex {b[0]:.1f} {b[1]:.1f} {b[2]:.1f}\n"
            f"vertex {cc[0]:.1f} {cc[1]:.1f} {cc[2]:.1f}\nendloop\nendfacet"
        )
    out.append("endsolid cubesat")
    return "\n".join(out)


# ───────────────────────────── real before/after crops (Cartographic Survey Sheet!) ─────────────────────────────
SWIPE_SIDS = ["CHG-0012", "CHG-0010", "CHG-0009", "CHG-0003"]


def site_swipes():
    W, H = 1280, 548
    c = Canvas(W, H, "sites")
    sheet(c, grid=True)
    meta = launch.load_site_meta()

    c.text(48, 64, "New Tashkent from orbit", 36, INK, 700, "display", track=-14)
    c.text(48, 96, "The red outlines show where our software spotted a change.", 21, INK2, 500)

    T, S, css = 9, 282, []
    for i, sid in enumerate(SWIPE_SIDS):
        x, y = 48 + i * (S + 18), 124
        m = meta[sid]
        b = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2023.jpg"))
        a = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2025.jpg"))
        c.add(f'<clipPath id="k{i}"><rect width="{S}" height="{S}" rx="2"/></clipPath>')
        c.add(
            f'<g transform="translate({x} {y})"><g clip-path="url(#k{i})">'
            f'<image href="{b}" width="{S}" height="{S}"/>'
            f'<g class="a{i}"><image href="{a}" width="{S}" height="{S}"/></g>'
            f'<g class="d{i}">'
            f'<rect x="-1.2" width="2.4" height="{S}" fill="{SPACE_INK}"/>'
            f'<rect x="-11" y="{S//2 - 15}" width="22" height="30" rx="2" fill="{APERTURE}" stroke="{SPACE_INK}" stroke-width="1.6"/>'
            f'<path d="M-4.5 {S//2}L-1 {S//2-3.5}M-4.5 {S//2}L-1 {S//2+3.5}M4.5 {S//2}L1 {S//2-3.5}M4.5 {S//2}L1 {S//2+3.5}" stroke="{SPACE_INK}" stroke-width="1.5" stroke-linecap="round"/>'
            f"</g>"
            f'<rect x="8" y="8" width="54" height="24" rx="1" fill="{APERTURE}" fill-opacity=".86"/>'
            f'<rect x="{S-62}" y="8" width="54" height="24" rx="1" fill="{APERTURE}" fill-opacity=".86"/>'
            f"</g>"
            f'<rect x="0" y="0" width="{S}" height="{S}" rx="2" fill="none" stroke="{BORDER}" stroke-width="1.8"/></g>'
        )
        c.text(x + 35, y + 25, "2023", 13, SPACE_MUTE, 600, "mono", anchor="middle")
        c.text(x + S - 35, y + 25, "2025", 13, GLINT, 700, "mono", anchor="middle")

        dl = -2.4 - i * 0.45
        css.append(
            f".a{i}{{animation:sw{i} {T}s {dl:.2f}s infinite cubic-bezier(.45,0,.55,1)}}"
            f".d{i}{{animation:dv{i} {T}s {dl:.2f}s infinite cubic-bezier(.45,0,.55,1)}}"
            f"@keyframes sw{i}{{0%,16%{{clip-path:inset(0 0 0 0)}}48%,64%{{clip-path:inset(0 0 0 100%)}}94%,100%{{clip-path:inset(0 0 0 0)}}}}"
            f"@keyframes dv{i}{{0%,16%{{transform:translateX(0);opacity:0}}19%{{opacity:1}}48%,64%{{transform:translateX({S}px);opacity:1}}"
            f"67%{{opacity:1}}94%{{transform:translateX(0);opacity:1}}100%{{transform:translateX(0);opacity:0}}}}"
        )
        c.runs(
            x,
            y + S + 34,
            [(sid, INK, "mono", 700), (f"   {m['area_ha']:.2f} ha", GLINT, "display", 700)],
            17,
        )
        c.text(x, y + S + 60, f"Rank #{m['rank']} · {m['lat']:.3f}°N {m['lon']:.3f}°E", 14, INK3, 600, "mono")

    c.add(f'<path d="M0 {H-46}H{W}" stroke="{RULE}" stroke-width="1.3"/>')
    c.text(48, H - 18, "Contains modified Copernicus Sentinel data, 2023 to 2025. Areas synced directly from top-sites.geojson.", 14, INK3, 500)
    css.append(
        "@media (prefers-reduced-motion:reduce){"
        ".a0,.a1,.a2,.a3{animation:none!important;clip-path:inset(0 0 0 50%)!important}"
        f".d0,.d1,.d2,.d3{{animation:none!important;transform:translateX({S//2}px)!important;opacity:1!important}}"
        "}"
    )
    c.save(
        "site-swipes.svg",
        "".join(css),
        "New Tashkent from orbit, August 2023 and August 2025",
        "A dark COSMONOVA cartographic contact sheet displaying four real Sentinel-2 2023-to-2025 construction swipes.",
    )


def img_uri_jpg(path):
    return "data:image/jpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()


# ───────────────────────────── CubeSat blueprint (Dark Spec + Pitch-Black Isometric CAD Bay) ─────────────────────────────
def cubesat_blueprint():
    W, H = 1280, 560
    c = Canvas(W, H, "cubesat")
    sheet(c, grid=True, marks=False)

    # Left half: Dark COSMONOVA engineering brief
    c.text(48, 86, "Next stop: orbit", 38, INK, 700, "display", track=-16)
    for i, l in enumerate(
        [
            "A 3U CubeSat: 10 × 10 × 34 cm, up to 4 kg,",
            "with deployable solar wings and a camera",
            "on the nadir face pointing at the Earth.",
            "It's the class of satellite I want to build",
            "and launch from Uzbekistan.",
        ]
    ):
        c.text(48, 148 + i * 36, l, 22, INK2 if i < 3 else INK, 500 if i < 3 else 700)
    c.add(f'<path d="M48 338H552" stroke="{RULE}" stroke-width="1.4"/>')
    c.text(48, 376, "1U = 10 cm cube. Three of them stacked.", 19, INK2, 500)
    c.text(48, 408, "Select this drawing to rotate the 3D model.", 19, INK, 600)
    c.text(48, 510, "NADIR IMAGER  ·  DEPLOYABLE 2x2 ARRAYS  ·  UHF", 14, COBALT, 600, "mono")

    # Right half: Pitch-black CAD isometric viewport bay
    ax, ay, aw, ah = 602, 2, W - 604, H - 4
    c.add(f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="{APERTURE}"/>')
    c.add(f'<path d="M{ax} 0V{H}" stroke="{BORDER}" stroke-width="1.8"/>')

    s, cx, cy = 0.78, 932, 422

    def iso(x, y, z):
        return (cx + (x - y) * 0.866 * s, cy + (x + y) * 0.5 * s - z * s)

    def poly(ptsl):
        return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in ptsl) + "Z"

    def wing(sx):
        out = []
        for kk in range(2):
            xa, xb = sx * (56 + 104 * kk), sx * (156 + 104 * kk)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#0f2340" stroke="{GLINT}" stroke-width="1.7"/>')
            grid = []
            for j in range(1, 3):
                xx = xa + (xb - xa) * j / 3
                a, b = iso(xx, 0, 20), iso(xx, 0, 320)
                grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            for j in range(1, 6):
                zz = 20 + 300 * j / 6
                a, b = iso(xa, 0, zz), iso(xb, 0, zz)
                grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            out.append(f'<path d="{"".join(grid)}" stroke="{GLINT}" stroke-opacity=".4" stroke-width="1.1"/>')
        out.append(f'<path d="{poly([(sx*50,0,160),(sx*56,0,160),(sx*56,0,180),(sx*50,0,180)])}" fill="{SPACE_MUTE}"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w{"r" if sx > 0 else "l"}" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'

    nc = iso(0, 0, -14)
    c.add(f'<path class="fov" d="M{nc[0]-16:.1f} {nc[1]+6:.1f}L{nc[0]-76:.1f} {H-24}H{nc[0]+76:.1f}L{nc[0]+16:.1f} {nc[1]+6:.1f}Z" fill="{GLINT}" fill-opacity=".1"/>')

    c.add(wing(-1))
    top = [(-50, -50, 340.5), (50, -50, 340.5), (50, 50, 340.5), (-50, 50, 340.5)]
    fx = [(50, -50, 0), (50, 50, 0), (50, 50, 340.5), (50, -50, 340.5)]
    fy = [(-50, 50, 0), (50, 50, 0), (50, 50, 340.5), (-50, 50, 340.5)]
    c.add(f'<path d="{poly(fy)}" fill="{SPACE_PANEL}" stroke="{SPACE_MUTE}" stroke-width="1.7" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(fx)}" fill="#161f2e" stroke="{SPACE_MUTE}" stroke-width="1.7" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(top)}" fill="#212d40" stroke="{SPACE_MUTE}" stroke-width="1.7" stroke-linejoin="round"/>')

    c.add(f'<ellipse cx="{nc[0]:.1f}" cy="{nc[1]+10:.1f}" rx="20" ry="11" fill="{APERTURE}" stroke="{GLINT}" stroke-width="1.6"/>')
    c.add(f'<ellipse cx="{nc[0]:.1f}" cy="{nc[1]+10:.1f}" rx="10" ry="5.5" fill="#102542" stroke="{GLINT}" stroke-opacity=".75" stroke-width="1.1"/>')

    seams = []
    for zz in (113.5, 227):
        for a3, b3 in (((-50, 50, zz), (50, 50, zz)), ((50, 50, zz), (50, -50, zz))):
            a, b = iso(*a3), iso(*b3)
            seams.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(seams)}" stroke="{SPACE_LINE2}" stroke-width="1.5" stroke-dasharray="5 4"/>')

    ant = []
    for d3 in ((170, 0), (-170, 0), (0, 170), (0, -170)):
        a, b = iso(0, 0, 342), iso(d3[0], d3[1], 342)
        ant.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(ant)}" stroke="{SPACE_MUTE}" stroke-width="1.7"/>')
    c.add(wing(1))

    # Clean outer dimensions inside black CAD viewport
    w_left_x = iso(-260, 0, 0)[0]
    dx = w_left_x - 36
    top_y = iso(0, 0, 340.5)[1]
    bot_y = iso(0, 0, 0)[1]
    c.add(
        f'<path d="M{dx:.1f} {bot_y:.1f}V{top_y:.1f}'
        f'M{dx-6:.1f} {bot_y:.1f}H{dx+6:.1f}M{dx-6:.1f} {top_y:.1f}H{dx+6:.1f}" stroke="{AMBER_DARK}" stroke-width="1.6"/>'
        f'<path d="M{dx+10:.1f} {top_y:.1f}H{iso(-50,-50,340.5)[0]:.1f}'
        f'M{dx+10:.1f} {bot_y:.1f}H{iso(-50,50,0)[0]:.1f}" stroke="{AMBER_DARK}" stroke-opacity=".35" stroke-width="1.1" stroke-dasharray="3 4"/>'
    )
    mid_y = (top_y + bot_y) / 2
    c.add(f'<g transform="rotate(-90 {dx-15:.1f} {mid_y:.1f})">')
    c.text(dx - 15, mid_y - 2, "340.5 mm", 16, AMBER_DARK, 600, "mono", anchor="middle")
    c.add("</g>")

    a, b = iso(-50, 50, 0), iso(50, 50, 0)
    c.add(
        f'<path d="M{a[0]:.1f} {a[1]+34:.1f}L{b[0]:.1f} {b[1]+34:.1f}'
        f'M{a[0]:.1f} {a[1]+28:.1f}V{a[1]+40:.1f}M{b[0]:.1f} {b[1]+28:.1f}V{b[1]+40:.1f}" stroke="{AMBER_DARK}" stroke-width="1.6"/>'
    )
    c.text((a[0] + b[0]) / 2 - 22, (a[1] + b[1]) / 2 + 62, "100 mm", 16, AMBER_DARK, 600, "mono", anchor="middle")
    c.text(nc[0], H - 28, "nadir camera", 14, GLINT, 600, "mono", anchor="middle")

    rx = 1234
    for zz, lab in ((57, "1U"), (170, "2U"), (284, "3U")):
        p2 = iso(50, -50, zz)
        c.text(rx, p2[1] + 5, lab, 16, SPACE_MUTE, 600, "mono", anchor="end")
        c.add(f'<path d="M{rx-34} {p2[1]:.1f}H{rx-68}" stroke="{SPACE_LINE2}" stroke-width="1.4"/>')

    # Crisp outer ink border
    c.add(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="3" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    css = (
        ".wr,.wl{animation:dep 9s -5s infinite cubic-bezier(.45,0,.55,1)}"
        "@keyframes dep{0%,12%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}34%,88%{transform:rotate(30deg) scaleX(1) rotate(-30deg)}"
        "100%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}}"
        ".fov{animation:fv 4s ease-in-out infinite alternate}@keyframes fv{from{opacity:.5}to{opacity:1}}"
        "@media (prefers-reduced-motion:reduce){.wr,.wl,.fov{animation:none}}"
    )
    c.save(
        "cubesat.svg",
        css,
        "3U CubeSat",
        "A dark COSMONOVA engineering sheet beside a pitch-black CAD bay showing an unfolding 3U CubeSat with nadir camera.",
    )


# ───────────────────────────── Ground-Station Signal Console (Dark COSMONOVA, zero eyebrow) ─────────────────────────────
def signal_console():
    W, H = 1280, 178
    c = Canvas(W, H, "signal")
    sheet(c, grid=True, marks=False)

    c.add(f'<circle class="led" cx="56" cy="68" r="6.5" fill="{EMERALD}"/>')
    c.text(76, 80, "Transmit a signal to Tashkent", 34, INK, 700, "display", track=-14)
    c.text(76, 118, "Pick a channel below to open a pre-filled dispatch straight in this repository.", 19, INK2, 500)

    # Pitch-black right frequency scope box
    bx, by, bw, bh = 1016, 2, 262, H - 4
    c.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{APERTURE}"/>')
    c.add(f'<path d="M{bx} 0V{H}" stroke="{BORDER}" stroke-width="1.8"/>')

    rx, ry = bx + bw / 2, 74
    c.add(f'<circle cx="{rx}" cy="{ry}" r="5.5" fill="{GLINT}"/>')
    for idx, rad in enumerate((16, 30, 44, 58)):
        c.add(f'<circle class="w{idx}" cx="{rx}" cy="{ry}" r="{rad}" fill="none" stroke="{GLINT}" stroke-width="1.6"/>')
    c.text(rx, 156, "145.800 MHz", 14, SPACE_MUTE, 600, "mono", anchor="middle")
    c.add(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="3" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')

    css = (
        ".led{animation:ld 1.8s infinite}@keyframes ld{0%,100%{opacity:1}50%{opacity:.3}}"
        ".w0{animation:wv 3.2s 0s infinite}.w1{animation:wv 3.2s .4s infinite}"
        ".w2{animation:wv 3.2s .8s infinite}.w3{animation:wv 3.2s 1.2s infinite}"
        "@keyframes wv{0%{opacity:.85}70%,100%{opacity:.1}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.w0,.w1{opacity:.5}.w2,.w3{opacity:.2}}"
    )
    c.save(
        "signal-console.svg",
        css,
        "Ground station signal console",
        "A dark COSMONOVA dispatch header with a pitch-black radio receiver scope inviting visitors to send a hello ping, suggest a satellite target, or propose a collab.",
    )


def readme():
    # GitHub has dedicated file viewers for the GeoJSON and the STL.
    assets = Path(OUT)
    (assets / "cubesat.stl").write_text(cubesat_stl() + "\n", encoding="ascii", newline="\n")
    md = (Path(HERE) / "README.template.md").read_text(encoding="utf-8")

    def bust(m):
        version = hashlib.md5((assets / m.group(1)).read_bytes()).hexdigest()[:8]
        return f"{m.group(0)}?v={version}"

    md = discovery.insert(md)
    md = re.sub(r"\./assets/([\w-]+\.svg)", bust, md)
    readme_path = Path(ROOT) / "README.md"
    readme_path.write_text(md, encoding="utf-8", newline="\n")
    print("README.md", round(readme_path.stat().st_size / 1024), "KB")


if __name__ == "__main__":
    skyline.tashkent()
    skyline.night()
    hero()
    flight()
    tile_orbit()
    tile_agents()
    tile_machines()
    cards.card_queue()
    cards.feedback_demo()
    cards.feedback_demo(compact=True)
    cards.card_vibe()
    site_swipes()
    tool_cards.build()
    showcase.demo_previews()
    showcase.targets([site for _, site, _, _ in launch.TARGETS])
    showcase.layers()
    showcase.layers(compact=True)
    showcase.patch()
    cubesat_blueprint()
    launch.build()
    signal_console()
    readme()
