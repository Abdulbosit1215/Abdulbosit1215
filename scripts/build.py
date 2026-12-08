"""Builds every graphic in assets/ and writes README.md from README.template.md.

    uv run --with-requirements scripts/requirements.txt python scripts/build.py

Needs: fonttools, brotli, uharfbuzz, pillow.
"""
import base64
import datetime as dt
import hashlib
import json
import math
import os
import random
import re
import subprocess
import urllib.request

from svgkit import *          # Canvas, frame, palette, OUT, HERE
import cards
import launch

USER = "Abdulbosit1215"
TODAY = dt.date.today()
FIRST_COMMIT = dt.date(2022, 8, 1)
ORBIT, AGENT, MACHINE = GLINT, DANGER, REVIEW
ROOT = os.path.join(HERE, "..")


def fmt(n):
    return f"{n:,}"


def pt(cx, cy, r, bearing):
    a = math.radians(bearing)
    return cx + r * math.sin(a), cy - r * math.cos(a)


# ───────────────────────────── live stats ─────────────────────────────
def stats():
    q = """query($l:String!){user(login:$l){followers{totalCount}
      contributionsCollection{contributionCalendar{totalContributions
        weeks{contributionDays{date contributionCount}}}}
      repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount
        nodes{name pushedAt stargazerCount
          languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}"""

    s = {
        "repos": 20,
        "contrib": 176,
        "followers": 14,
        "weeks": [1, 0, 0, 4, 2, 1, 10, 0, 0, 0, 3, 1, 5, 11, 1, 43],
        "latest_repo": "VibeStudio",
        "langs": [
            ("TypeScript", 0.51, "#3178c6"),
            ("Python", 0.20, "#3572A5"),
            ("CSS", 0.13, "#663399"),
            ("JavaScript", 0.11, "#f1e05a"),
            ("HTML", 0.04, "#e34c26"),
            ("Other", 0.01, "#5b6571"),
        ],
    }

    user_data = None
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        try:
            req = urllib.request.Request(
                "https://api.github.com/graphql",
                data=json.dumps({"query": q, "variables": {"l": USER}}).encode(),
                headers={"Authorization": f"bearer {token}", "User-Agent": "profile-build"},
            )
            user_data = json.load(urllib.request.urlopen(req, timeout=20))["data"]["user"]
        except Exception as e:
            print("urllib stats failed, trying gh cli:", e)

    if user_data is None:
        try:
            p = subprocess.run(
                ["gh", "api", "graphql", "-f", f"l={USER}", "-f", f"query={q}"],
                capture_output=True,
                text=True,
                timeout=20,
            )
            if p.returncode == 0:
                user_data = json.loads(p.stdout)["data"]["user"]
        except Exception as e:
            print("gh cli stats fallback:", e)

    if user_data:
        tot = {}
        nodes = user_data["repositories"]["nodes"]
        for n in nodes:
            for e in n["languages"]["edges"]:
                k = e["node"]["name"]
                tot.setdefault(k, [0, e["node"]["color"] or INK4])
                tot[k][0] += e["size"]
        allb = sum(v[0] for v in tot.values()) or 1
        top = sorted(tot.items(), key=lambda kv: -kv[1][0])[:5]
        langs = [(k, v[0] / allb, v[1]) for k, v in top]
        rest = 1 - sum(x[1] for x in langs)
        if rest > 0.005:
            langs.append(("Other", rest, INK4))

        cal = user_data["contributionsCollection"]["contributionCalendar"]
        weeks = [sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in cal["weeks"][-16:]]
        non_profile = [n for n in nodes if n["name"].lower() != USER.lower()]
        latest = sorted(non_profile or nodes, key=lambda r: r.get("pushedAt") or "", reverse=True)[0]["name"]

        s = {
            "repos": user_data["repositories"]["totalCount"],
            "followers": user_data["followers"]["totalCount"],
            "contrib": cal["totalContributions"],
            "weeks": weeks,
            "latest_repo": latest,
            "langs": langs,
        }

    s["days"] = (TODAY - FIRST_COMMIT).days
    return s


# ───────────────────────────── hero: radar ─────────────────────────────
# Carefully tuned bearings & label offsets so zero labels collide with ring or degree ticks
BLIPS = [
    # label, bearing, range, color, ambition?, anchor, dx, dy
    ("Review queue", 44, 54, ORBIT, False, "start", 14, 5),
    ("VibeStudio", 142, 54, AGENT, False, "start", 14, 5),
    ("Eco-marathon car", 248, 56, MACHINE, False, "end", -14, 5),
    ("CV research", 16, 126, ORBIT, True, "start", 14, 5),
    ("VibeStudio v1", 126, 140, AGENT, True, "start", 14, 5),
    ("Hardware startup", 204, 128, MACHINE, True, "end", -14, 5),
    ("CubeSat in orbit", 322, 182, ORBIT, True, "end", -14, -4),
]


def hero(s):
    W, H = 1280, 610
    c = Canvas(W, H, "hero")
    frame(c)
    T = 8
    css = []

    # top bar
    c.text(36, 31, "Ground station, Tashkent     41.2995° N   69.2401° E", 15, INK3, 500, "mono")
    c.add(f'<circle class="led" cx="1058" cy="26" r="5" fill="{TIER_A}"/>')
    c.text(1072, 31, "Live", 15, INK2, 600)
    c.text(1244, 31, f"T+ {fmt(s['days'])} days", 15, GLINT, 500, "mono", anchor="end")
    c.add(f'<path d="M0 50H{W}" stroke="{LINE}" stroke-width="1.5"/>')

    # left column
    size = 108
    while c.width("Abdulbosit", size, 700, track=-18) > 550:
        size -= 2
    c.text(50, 166, "Abdulbosit", size, INK, 700, track=-18)
    c.text(56, 224, "Software for satellites and AI agents.", 25, INK2, 500)
    c.text(56, 258, "Hardware for the road, the workshop and, next, orbit.", 24, INK3, 500)

    rows = [
        ("Orbit", "Change detection over New Tashkent", "tracking", ORBIT),
        ("Agents", "VibeStudio, a studio beside coding agents", "building", AGENT),
        ("Machines", "Carbon-fibre car shell, CNC, 3D printers", "on the bench", MACHINE),
    ]
    y0 = 318
    for i, (name, desc, status, col) in enumerate(rows):
        y = y0 + i * 70
        c.add(f'<path d="M56 {y-14}H592" stroke="{LINE}" stroke-width="1.2"/>')
        c.add(f'<circle class="p{i}" cx="64" cy="{y+16}" r="5.5" fill="{col}"/>')
        c.text(84, y + 15, name, 22, INK, 700)
        c.text(84, y + 42, desc, 17, INK3, 500)
        c.text(592, y + 15, status, 14, col, 500, "mono", anchor="end")
        css.append(f".p{i}{{animation:led 2.4s {i*0.8:.1f}s infinite}}")
    c.add(f'<path d="M56 {y0+196}H592" stroke="{LINE}" stroke-width="1.2"/>')
    c.text(56, 576, f"Uzbekistan. Team lead at COSMONOVA. Latest push: {s['latest_repo']}.", 16, INK3, 500)

    # radar
    cx, cy, R = 954, 318, 204
    c.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{PANEL}"/>')
    for r in (R / 3, 2 * R / 3, R):
        c.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{LINE2 if r == R else LINE}" stroke-width="1.3"/>')
    c.add(f'<path d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}" stroke="{LINE}" stroke-width="1"/>')
    ticks = []
    for a in range(0, 360, 5):
        r2 = R + (11 if a % 30 == 0 else 5)
        x1, y1 = pt(cx, cy, R, a)
        x2, y2 = pt(cx, cy, r2, a)
        ticks.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
    c.add(f'<path d="{"".join(ticks)}" stroke="{INK4}" stroke-width="1.2"/>')
    for a in range(0, 360, 30):
        x, y = pt(cx, cy, R + 25, a)
        c.text(x, y + 4, f"{a:03d}", 12, INK4, 500, "mono", anchor="middle")

    # Ring labels along the clean left side of the south meridian (zero blip conflict)
    for r, lab in ((R / 3, "now"), (2 * R / 3, "next"), (R, "target")):
        c.text(cx - 8, cy + r - 6, lab, 12, INK4, 500, "mono", anchor="end", halo=PANEL)

    # sweep wedges + beam
    wedges = []
    for a1, a2, op in ((-40, -26, 0.04), (-26, -14, 0.07), (-14, -5, 0.12), (-5, 0, 0.2)):
        x1, y1 = pt(cx, cy, R, a1)
        x2, y2 = pt(cx, cy, R, a2)
        wedges.append(f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}Z" fill="{GLINT}" fill-opacity="{op}"/>')
    c.add(f'<g class="sweep">{"".join(wedges)}<path d="M{cx} {cy}V{cy-R}" stroke="{GLINT}" stroke-width="2" stroke-opacity=".9"/></g>')
    css.append(f".sweep{{transform-origin:{cx}px {cy}px;animation:spin {T}s linear infinite}}")

    for i, (lab, b, r, col, amb, anc, dx, dy) in enumerate(BLIPS):
        x, y = pt(cx, cy, r, b)
        delay = -(T - b / 360 * T)
        c.add(f'<circle class="r{i}" cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{col}" stroke-width="2"/>')
        css.append(f".r{i}{{transform-origin:{x:.1f}px {y:.1f}px;animation:burst {T}s {delay:.2f}s linear infinite}}")
        if amb:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{PANEL}" stroke="{col}" stroke-width="2.2" stroke-dasharray="3.2 2.4"/>')
        else:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{col}"/>')
        css.append(f".b{i}{{animation:blip {T}s {delay:.2f}s linear infinite}}")
        big = lab == "CubeSat in orbit"
        c.text(
            x + dx,
            y + dy,
            lab,
            16 if big else 14,
            INK if big else INK2,
            700 if big else 500,
            anchor=anc,
            halo=PANEL,
        )

    # legend cleanly aligned at bottom-right
    c.add(f'<circle cx="964" cy="{H-32}" r="5.5" fill="{INK2}"/>')
    c.text(978, H - 27, "built or running", 14, INK3, 500)
    c.add(f'<circle cx="1116" cy="{H-32}" r="5.5" fill="none" stroke="{INK2}" stroke-width="2" stroke-dasharray="3.2 2.4"/>')
    c.text(1130, H - 27, "ambition", 14, INK3, 500)

    css += [
        "@keyframes spin{to{transform:rotate(360deg)}}",
        "@keyframes blip{0%{opacity:1}55%{opacity:.45}100%{opacity:.45}}",
        "@keyframes burst{0%{transform:scale(1);opacity:.9}28%{transform:scale(3.2);opacity:0}100%{opacity:0}}",
        "@keyframes led{0%,100%{opacity:1}50%{opacity:.3}}",
        ".led{animation:led 1.6s infinite}",
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}",
    ]
    c.save(
        "hero.svg",
        "".join(css),
        "Abdulbosit",
        "A radar sweeps over my projects. Inner ring: the review queue, VibeStudio and an eco-marathon car. "
        "Outer rings: CV research, VibeStudio v1, a hardware startup and, at the edge, a CubeSat in orbit.",
    )


# ───────────────────────────── flight plan ─────────────────────────────
# Fixed label positions with clean leader stems — zero collisions with Earth limb or trajectory
EVENTS = [
    # s, event, lines, lx_off, ly_off, anchor, stem?
    (0.00, "Liftoff, 2022", ["First repositories:", "Telegram bots in Uzbek"], 22, -76, "start", False),
    (0.19, "Max-Q", ["Computer vision: YOLO,", "licence-plate reading"], 24, 4, "start", False),
    (0.35, "Stage separation", ["Carbon-fibre shell for a", "Shell Eco-marathon car"], 24, 14, "start", False),
    (0.50, "Now", ["Team lead at COSMONOVA,", "building VibeStudio"], -12, -104, "start", True),
    (0.67, "Orbit insertion", ["VibeStudio v1, used by", "real teams"], -10, 44, "start", True),
    (0.84, "Transfer burn", ["A hardware company:", "printers, CNC, robots"], -10, 46, "start", True),
    (0.985, "Target orbit", ["A CubeSat from Uzbekistan", "imaging the Earth"], 6, -98, "end", True),
]


def flight():
    W, H = 1280, 560
    c = Canvas(W, H, "flight")
    frame(c)
    c.text(56, 62, "Flight plan", 26, INK, 700)
    c.text(56, 92, "From first commit to orbit", 18, INK3, 500)
    # Legend cleanly positioned top-center in open sky (zero crowding near Target orbit!)
    c.add(f'<path d="M460 58H500" stroke="{INK}" stroke-width="2.5"/>')
    c.text(510, 64, "flown", 15, INK3, 500)
    c.add(f'<path d="M582 58H622" stroke="{REVIEW}" stroke-width="2.5" stroke-dasharray="7 6"/>')
    c.text(632, 64, "planned", 15, INK3, 500)

    # Earth limb
    ER, ecx, ecy = 4200, 640, 502 + 4200
    c.add(f'<clipPath id="fc"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#fc)">')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER}" fill="{PANEL}" stroke="{GLINT}" stroke-opacity=".55" stroke-width="1.5"/>')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER+10}" fill="none" stroke="{GLINT}" stroke-opacity=".12" stroke-width="1"/>')
    for y in (160, 240, 320, 400):
        c.add(f'<path d="M40 {y}H{W-40}" stroke="{RAISED2}" stroke-width="1" stroke-dasharray="2 6"/>')
    c.add("</g>")

    gx = lambda x: ecy - math.sqrt(ER ** 2 - (x - ecx) ** 2)
    x0 = 104
    y0 = gx(x0)
    top = 176

    def traj(s):
        return x0 + 1110 * s ** 1.55, y0 - (y0 - top) * (1 - (1 - s) ** 2.85)

    N = 240
    pts = [traj(i / N) for i in range(N + 1)]
    now_i = int(0.50 * N)
    d_flown = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[: now_i + 1])
    d_plan = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[now_i:])
    c.add(f'<path d="{d_plan}" fill="none" stroke="{REVIEW}" stroke-width="2.5" stroke-dasharray="7 6" class="march"/>')
    c.add(f'<path d="{d_flown}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    c.add(f'<path d="M{x0-16} {y0}H{x0+16}M{x0-9} {y0}L{x0} {y0-8}L{x0+9} {y0}" stroke="{INK3}" stroke-width="2" fill="none"/>')

    for s, ev, lines, lxo, lyo, anc, stem in EVENTS:
        x, y = traj(s)
        future = s > 0.5
        if stem:
            sy_end = y + lyo + (58 if lyo < 0 else -16)
            c.add(f'<path d="M{x:.1f} {y:.1f}L{x:.1f} {sy_end:.1f}" stroke="{LINE2}" stroke-width="1.2" stroke-dasharray="2 3"/>')
        if ev == "Now":
            c.add(f'<circle class="nowring" cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{GLINT}" stroke-width="2"/>')
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{GLINT}"/>')
        elif future:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{VOID}" stroke="{REVIEW}" stroke-width="2.5"/>')
        else:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/>')
        evcol = GLINT if ev == "Now" else (REVIEW if future else INK3)
        lx, ly = x + lxo, y + lyo
        c.text(lx, ly, ev, 14, evcol, 600, "mono", anchor=anc, halo=VOID)
        for k, l in enumerate(lines):
            c.text(
                lx,
                ly + 24 + k * 23,
                l,
                17,
                INK if ev in ("Now", "Target orbit") else INK2,
                600 if ev == "Target orbit" else 500,
                anchor=anc,
                halo=VOID,
            )

    # Rocket starts already mid-flight (begin="-3.8s") so initial frame shows active ascent!
    rocket = (
        f'<g class="rk"><path d="M-14 -5L6 -5L16 0L6 5L-14 5Z" fill="{INK}"/>'
        f'<path d="M-14 -5L-20 -10L-16 -4ZM-14 5L-20 10L-16 4Z" fill="{INK3}"/>'
        f'<path class="flame" d="M-15 -3L-30 0L-15 3Z" fill="{REVIEW}"/>'
        f'<animateMotion dur="9s" begin="-3.8s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;0.75;1" '
        f'calcMode="spline" keySplines=".45 0 .55 1;0 0 1 1" path="{d_flown}"/></g>'
    )
    c.add(rocket)
    nx, ny = traj(0.50)
    css = (
        ".march{animation:march 1.4s linear infinite}@keyframes march{to{stroke-dashoffset:-13}}"
        f".nowring{{transform-origin:{nx:.1f}px {ny:.1f}px;animation:ring 2.2s infinite}}"
        "@keyframes ring{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}"
        ".flame{transform-origin:-15px 0;animation:fl .18s infinite alternate}@keyframes fl{to{transform:scaleX(.6)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.rk{display:none}}"
    )
    c.save(
        "flight-plan.svg",
        css,
        "Flight plan",
        "A launch trajectory. Flown: first repositories in 2022, computer vision, a carbon-fibre Shell Eco-marathon car shell, "
        "now team lead at COSMONOVA building VibeStudio. Planned: VibeStudio v1, a hardware company, and a CubeSat from Uzbekistan.",
    )


# ───────────────────────────── pillar tiles ─────────────────────────────
def tile_base(name, sub, col):
    c = Canvas(600, 460, name)
    frame(c, 18)
    c.add(f'<circle cx="46" cy="370" r="7" fill="{col}"/>')
    c.text(64, 384, name, 46, INK, 700)
    c.text(40, 428, sub, 23, INK3, 500)
    return c


def tile_orbit():
    c = tile_base("Orbit", "Watching the ground change", ORBIT)
    rnd = random.Random(5)
    CS = 20
    X0, Y0, C, R = 40, 36, 26, 14
    patch = {(c_, r) for r in range(4, 9) for c_ in range(9, 16) if not (r in (4, 8) and c_ in (9, 15))}
    spots = {(3, 10), (4, 10), (20, 3), (21, 3), (21, 4), (19, 11), (20, 11)}

    def layer(after):
        o = []
        for r in range(R):
            for cc in range(C):
                L = 22 + ((cc // 5 + r // 4) % 3) * 6 + rnd.randint(-2, 2)
                col = hexc(L - 2, L, L + 3)
                if after and (cc, r) in patch:
                    v = rnd.randint(120, 160)
                    col = hexc(v + 3, v + 1, v)
                if after and (cc, r) in spots:
                    v = rnd.randint(196, 212)
                    col = hexc(v, v + 2, v + 4)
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
    c.add(f'<clipPath id="oc"><rect width="{PW}" height="{PH}" rx="8"/></clipPath>')
    c.add(
        f'<g transform="translate({X0} {Y0})"><g clip-path="url(#oc)"><g>{layer(False)}</g><g class="scan">{layer(True)}'
        f'<path d="{outline(patch)}{outline({(3,10),(4,10)})}{outline({(20,3),(21,3),(21,4)})}{outline({(19,11),(20,11)})}" '
        f'fill="none" stroke="{REVIEW}" stroke-width="2.2" stroke-linecap="square"/></g>'
        f'<g class="beam"><rect x="0" y="-26" width="{PW}" height="26" fill="{GLINT}" fill-opacity=".12"/>'
        f'<rect x="0" y="-1" width="{PW}" height="2" fill="{GLINT}"/></g></g>'
        f'<rect x=".5" y=".5" width="{PW-1}" height="{PH-1}" rx="8" fill="none" stroke="{LINE2}"/></g>'
    )
    css = (
        ".scan{clip-path:inset(0 0 100% 0);animation:sc 7s -4s infinite cubic-bezier(.45,0,.55,1)}"
        ".beam{animation:bm 7s -4s infinite cubic-bezier(.45,0,.55,1)}"
        f"@keyframes bm{{0%,6%{{transform:translateY(0);opacity:1}}52%{{transform:translateY({PH}px);opacity:1}}"
        f"56%,100%{{transform:translateY({PH}px);opacity:0}}}}"
        "@keyframes sc{0%,6%{clip-path:inset(0 0 100% 0);opacity:1}52%,86%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
        "@media (prefers-reduced-motion:reduce){.scan{animation:none;clip-path:none}.beam{animation:none;opacity:0}}"
    )
    c.save("tile-orbit.svg", css, "Orbit", "A satellite scan line passes over a pixel grid and reveals new construction outlined in amber.")


def tile_agents():
    c = tile_base("Agents", "Showing the agent what's wrong", AGENT)
    px, py, pw, ph = 40, 36, 330, 280
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<path d="M{px} {py+34}H{px+pw}" stroke="{LINE2}" stroke-width="1.5"/>')
    for i in range(3):
        c.add(f'<circle cx="{px+20+i*18}" cy="{py+17}" r="5" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+28}" y="{py+64}" width="200" height="18" rx="4" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+28}" y="{py+96}" width="260" height="10" rx="4" fill="{LINE}"/>')
    c.add(f'<rect x="{px+28}" y="{py+116}" width="210" height="10" rx="4" fill="{LINE}"/>')
    bx, by, bw, bh = px + 28, py + 170, 140, 48
    c.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{RAISED2}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<rect x="{bx+30}" y="{by+20}" width="80" height="9" rx="4" fill="{INK4}"/>')
    box = f"M{bx-9} {by+2}L{bx+bw+8} {by-4}L{bx+bw+5} {by+bh+7}L{bx-7} {by+bh+5}Z"
    c.add(f'<path class="pen" d="{box}" pathLength="1" fill="none" stroke="{DANGER}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')

    # FIX: Keep the "1" text INSIDE <g class="pin"> so it never floats orphaned when hidden!
    c.add('<g class="pin">')
    c.add(f'<circle cx="{bx+bw+8}" cy="{by-6}" r="13" fill="{DANGER}"/>')
    c.text(bx + bw + 8, by + 1, "1", 17, "#ffffff", 800, anchor="middle")
    c.add("</g>")

    # Agent panel with readable telemetry labels + live patched badge
    ax = 400
    c.add(f'<rect x="{ax}" y="{py}" width="160" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.text(ax + 16, py + 30, "MCP Agent", 16, INK2, 600)
    c.add(f'<circle class="ok" cx="{ax+140}" cy="{py+24}" r="5" fill="{TIER_A}"/>')
    for i, (lab, col) in enumerate((("annotated.png", DANGER), (".hero .cta", GLINT), ("styles diff", INK2))):
        yy = py + 54 + i * 56
        c.add(f'<g class="chip c{i}"><rect x="{ax+12}" y="{yy}" width="136" height="44" rx="8" fill="{RAISED}" stroke="{LINE}" stroke-width="1.2"/>')
        c.add(f'<rect x="{ax+22}" y="{yy+14}" width="6" height="16" rx="2" fill="{col}"/>')
        c.text(ax + 36, yy + 28, lab, 13, INK2, 500, "mono")
        c.add("</g>")

    c.add('<g class="done">')
    c.add(f'<rect x="{ax+12}" y="{py+226}" width="136" height="36" rx="8" fill="#10261a" stroke="{TIER_A}" stroke-width="1.2"/>')
    c.text(ax + 80, py + 249, "resolved", 14, TIER_A, 600, "mono", anchor="middle")
    c.add("</g>")

    # cursor
    cur = (
        f'<g class="cur"><path d="M0 0L0 22L6 16L10 26L14 24L10 15L18 15Z" fill="{INK}" stroke="{VOID}" stroke-width="1.5"/>'
        f'<animateMotion dur="7s" begin="-4.6s" repeatCount="indefinite" keyTimes="0;0.18;0.42;0.55;1" keyPoints="0;0.33;0.66;1;1" calcMode="linear" '
        f'path="M300 290L{bx-9} {by+2}L{bx+bw+8} {by+bh+6}L520 140"/></g>'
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
    c.save("tile-agents.svg", css, "Agents", "A cursor draws a red box around a button; screenshot, selector, and style diffs flow into the MCP agent until resolved.")


def tile_machines():
    c = tile_base("Machines", "Shells, toolpaths and wheels", MACHINE)
    # CNC / 3DP build plate + subtle rails
    g = "".join(f"M{x} 300V310" for x in range(60, 560, 20))
    c.add(f'<path d="M40 300H560" stroke="{LINE2}" stroke-width="2"/><path d="{g}" stroke="{LINE}" stroke-width="1.2"/>')
    c.add(f'<path d="M40 76H560" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 4"/>')

    # Eco-marathon shell side profile + toolpath layers
    shell = "M70 280C90 200 170 130 300 118C420 110 520 170 540 262L540 280Z"
    c.add(f'<path d="{shell}" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.8"/>')
    for i, off in enumerate((20, 10, 0)):
        c.add(
            f'<path class="ly l{2-i}" d="{shell}" pathLength="1" fill="none" '
            f'stroke="{MACHINE if off == 0 else INK3}" stroke-opacity="{1 if off == 0 else .45}" '
            f'stroke-width="{3 if off == 0 else 1.4}" stroke-linejoin="round" '
            f'style="transform-origin:300px 280px;transform:scale({1 - off/220:.3f})"/>'
        )

    # Animated windscreen + spinning wheels that appear cleanly after shell tracing!
    c.add(f'<path class="win" d="M250 150C300 132 360 132 410 148L396 176C350 166 300 166 262 178Z" fill="{RAISED2}" stroke="{INK3}" stroke-width="1.5"/>')
    for wx in (150, 450):
        c.add(
            f'<g class="wheel"><circle cx="{wx}" cy="282" r="24" fill="{VOID}" stroke="{INK2}" stroke-width="3"/>'
            f'<g class="spoke" style="transform-origin:{wx}px 282px">'
            f'<path d="M{wx-15} 282H{wx+15}M{wx} 267V297" stroke="{INK3}" stroke-width="1.6"/>'
            f"</g>"
            f'<circle cx="{wx}" cy="282" r="6" fill="{MACHINE}"/></g>'
        )

    # Toolhead + clipped vertical Z-rod riding along the shell contour
    c.add('<clipPath id="mclip"><rect x="30" y="76" width="540" height="240"/></clipPath><g clip-path="url(#mclip)">')
    c.add(
        f'<g class="nozzle">'
        f'<path d="M0 -40V-220" stroke="{LINE2}" stroke-width="2"/>'
        f'<rect x="-15" y="-42" width="30" height="14" rx="3" fill="{INK3}"/>'
        f'<path d="M-8 -28H8L4 -9L0 0L-4 -9Z" fill="{INK}"/>'
        f'<circle cx="0" cy="0" r="3" fill="{MACHINE}"/>'
        f'<animateMotion dur="8s" begin="-5.4s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;0.58;1" calcMode="linear" path="{shell}"/></g></g>'
    )
    c.text(560, 62, "carbon fibre", 14, INK3, 500, "mono", anchor="end")

    css = (
        ".ly{stroke-dasharray:1;stroke-dashoffset:1;animation:ly 8s -5.4s infinite linear}"
        "@keyframes ly{0%{stroke-dashoffset:1;opacity:1}58%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
        ".l1{animation-delay:-5.15s}.l2{animation-delay:-4.9s}"
        ".win{opacity:0;animation:wv 8s -5.4s infinite}@keyframes wv{0%,56%{opacity:0}64%,92%{opacity:1}100%{opacity:0}}"
        ".wheel{opacity:0;animation:wh 8s -5.4s infinite}@keyframes wh{0%,60%{opacity:0}68%,92%{opacity:1}100%{opacity:0}}"
        ".spoke{animation:sp 2.2s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ly{stroke-dashoffset:0;opacity:1}.win,.wheel{opacity:1}.nozzle{display:none}}"
    )
    c.save("tile-machines.svg", css, "Machines", "A CNC/3DP toolhead traces an eco-marathon carbon-fibre shell, followed by the canopy and spinning wheels.")


# ───────────────────────────── telemetry strip (with 16-week pulse waveform!) ─────────────────────────────
def telemetry(s):
    W, H = 1280, 270
    c = Canvas(W, H, "telemetry")
    frame(c)

    # Top row: 4 metrics on left + 16-week contribution pulse waveform on right
    cols = [
        ("Public repositories", fmt(s["repos"])),
        ("Contributions, 12 mo", fmt(s["contrib"])),
        ("Followers", fmt(s["followers"])),
        ("Mission elapsed", f"T+ {fmt(s['days'])} d"),
    ]
    for i, (lab, val) in enumerate(cols):
        x = 48 + i * 224
        c.text(x, 54, lab, 15, INK3, 500)
        c.text(x, 102, val, 38, INK, 700, track=-10)
        if i:
            c.add(f'<path d="M{x-20} 34V112" stroke="{LINE}" stroke-width="1.2"/>')

    # 16-week live activity waveform (right side, x=946..1232, clean gap below header!)
    wx0, wy_bot, wmax_h = 946, 114, 40
    weeks = s.get("weeks") or [1] * 16
    mx = max(weeks) or 1
    this_wk = weeks[-1]
    c.add(f'<path d="M926 34V112" stroke="{LINE}" stroke-width="1.2"/>')
    c.text(wx0, 54, "16-week pulse", 15, INK3, 500)
    c.text(W - 48, 54, f"{this_wk} this wk", 14, GLINT, 500, "mono", anchor="end")
    for idx, val in enumerate(weeks):
        bh = max(4.0, (val / mx) * wmax_h) if val > 0 else 3.0
        bx = wx0 + idx * 18
        col = GLINT if idx == len(weeks) - 1 else (TIER_A if val >= mx * 0.25 else (LINE2 if val > 0 else RAISED2))
        c.add(f'<rect x="{bx}" y="{wy_bot - bh:.1f}" width="11" height="{bh:.1f}" rx="2.5" fill="{col}"/>')

    # Divider
    c.add(f'<path d="M48 142H{W-48}" stroke="{LINE}" stroke-width="1.2"/>')

    # Clean clipped rounded language bar (fixes tiny sliver gap bug!)
    x0 = 48
    Wd = W - 96
    y = 172
    c.add(f'<clipPath id="lbar"><rect x="{x0}" y="{y}" width="{Wd}" height="12" rx="6"/></clipPath>')
    c.add(f'<rect x="{x0}" y="{y}" width="{Wd}" height="12" rx="6" fill="{RAISED2}"/>')
    segs_svg = []
    cx = float(x0)
    for idx, (name, frac, col) in enumerate(s["langs"]):
        w = max(4.0, Wd * frac)
        if idx == len(s["langs"]) - 1:
            w = max(4.0, (x0 + Wd) - cx)
        segs_svg.append(f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="12" fill="{col}"/>')
        if idx > 0:
            segs_svg.append(f'<rect x="{cx:.1f}" y="{y}" width="2" height="12" fill="{VOID}"/>')
        cx += w
    c.add(f'<g clip-path="url(#lbar)">{"".join(segs_svg)}</g>')

    # Legend + update timestamp
    lx = 48
    for name, frac, col in s["langs"]:
        c.add(f'<circle cx="{lx+6}" cy="{y+46}" r="5.5" fill="{col}"/>')
        lx += 18 + c.text(lx + 18, y + 52, f"{name} {frac*100:.0f}%", 16, INK2, 500) + 28
    c.text(W - 48, y + 52, f"Updated {TODAY.day} {TODAY.strftime('%b %Y')}", 14, INK4, 500, "mono", anchor="end")

    c.save(
        "telemetry.svg",
        "",
        "Telemetry",
        f"{s['repos']} public repositories, {s['contrib']} contributions in the last year ({this_wk} this week), {s['followers']} followers.",
    )


# ───────────────────────────── 3D CubeSat (upgraded ASCII STL) ─────────────────────────────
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

    # 3U chassis + 4 structural corner rails + mid-frame bulkheads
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

    # Deployed solar wings + stiffening ribs + hinges
    for sx in (-1, 1):
        for k in range(2):
            a = 56 + k * 104
            x_lo, x_hi = min(sx * a, sx * (a + 100)), max(sx * a, sx * (a + 100))
            box(x_lo, -1.6, 20, x_hi, 1.6, 320)
            box(x_lo, -3.2, 20, x_hi, 3.2, 26)
            box(x_lo, -3.2, 314, x_hi, 3.2, 320)
        box(min(sx * 50, sx * 56), -3.5, 158, max(sx * 50, sx * 56), 3.5, 182)

    # Nadir optical telescope barrel + inner baffle + star tracker + top UHF turnstile antennas
    cyl(0, 0, -34, 0, 34)
    cyl(0, 0, -44, -34, 24)
    box(-18, 46, 260, 18, 62, 296)  # S-band patch / star tracker housing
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


# ───────────────────────────── real before/after crops (synced to GeoJSON!) ─────────────────────────────
SWIPE_SIDS = ["CHG-0012", "CHG-0010", "CHG-0009", "CHG-0003"]


def site_swipes():
    W, H = 1280, 536
    c = Canvas(W, H, "sites")
    frame(c)
    meta = launch.load_site_meta()

    c.text(56, 62, "Built between August 2023 and August 2025", 26, INK, 700)
    c.text(56, 92, "Real Sentinel-2 crops of sites the pipeline flagged. The red line is the outline it drew.", 18, INK3, 500)

    T, S, css = 9, 280, []
    for i, sid in enumerate(SWIPE_SIDS):
        x, y = 56 + i * (S + 16), 120
        m = meta[sid]
        b = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2023.jpg"))
        a = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2025.jpg"))
        c.add(f'<clipPath id="k{i}"><rect width="{S}" height="{S}" rx="10"/></clipPath>')
        # FIX: divider bar + grip pill sit INSIDE clipPath k{i} so rounded corners stay clean
        c.add(
            f'<g transform="translate({x} {y})"><g clip-path="url(#k{i})">'
            f'<image href="{b}" width="{S}" height="{S}"/>'
            f'<g class="a{i}"><image href="{a}" width="{S}" height="{S}"/></g>'
            f'<g class="d{i}">'
            f'<rect x="-1" width="2" height="{S}" fill="{INK}"/>'
            f'<rect x="-10" y="{S//2 - 14}" width="20" height="28" rx="10" fill="{VOID}" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M-4 {S//2}L-1 {S//2-3}M-4 {S//2}L-1 {S//2+3}M4 {S//2}L1 {S//2-3}M4 {S//2}L1 {S//2+3}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
            f"</g></g>"
            f'<rect x=".5" y=".5" width="{S-1}" height="{S-1}" rx="10" fill="none" stroke="{LINE2}"/></g>'
        )
        # FIX: Phase delays so at t=0 all 4 crops form a wave revealing 2025 + red outlines immediately!
        dl = -2.4 - i * 0.45
        css.append(
            f".a{i}{{animation:sw{i} {T}s {dl:.2f}s infinite cubic-bezier(.45,0,.55,1)}}"
            f".d{i}{{animation:dv{i} {T}s {dl:.2f}s infinite cubic-bezier(.45,0,.55,1)}}"
            f"@keyframes sw{i}{{0%,16%{{clip-path:inset(0 0 0 0)}}48%,64%{{clip-path:inset(0 0 0 100%)}}94%,100%{{clip-path:inset(0 0 0 0)}}}}"
            f"@keyframes dv{i}{{0%,16%{{transform:translateX(0);opacity:0}}19%{{opacity:1}}48%,64%{{transform:translateX({S}px);opacity:1}}"
            f"67%{{opacity:1}}94%{{transform:translateX(0);opacity:1}}100%{{transform:translateX(0);opacity:0}}}}"
        )
        c.text(x, y + S + 28, "2023", 13, INK3, 500, "mono")
        c.text(x + S, y + S + 28, "2025", 13, INK2, 500, "mono", anchor="end")
        c.runs(
            x,
            y + S + 56,
            [(sid, INK, "mono", 600), (f"   {m['area_ha']:.2f} ha", GLINT, "sans", 500)],
            15,
        )
        c.text(x, y + S + 78, f"Rank #{m['rank']} · {m['lat']:.3f}°N {m['lon']:.3f}°E", 12, INK4, 500, "mono")

    c.text(56, H - 24, "Contains modified Copernicus Sentinel data, 2023 to 2025. Areas synced with top-sites.geojson.", 14, INK4, 500)
    css.append(
        "@media (prefers-reduced-motion:reduce){"
        ".a0,.a1,.a2,.a3{animation:none!important;clip-path:inset(0 0 0 50%)!important}"
        f".d0,.d1,.d2,.d3{{animation:none!important;transform:translateX({S//2}px)!important;opacity:1!important}}"
        "}"
    )
    c.save(
        "site-swipes.svg",
        "".join(css),
        "Built between August 2023 and August 2025",
        "Four real Sentinel-2 crops that swipe between 2023 and 2025, showing new construction outlined in red with areas synced to GeoJSON.",
    )


def img_uri_jpg(path):
    return "data:image/jpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()


# ───────────────────────────── CubeSat blueprint (zero dimension overlaps!) ─────────────────────────────
def cubesat_blueprint():
    W, H = 1280, 560
    c = Canvas(W, H, "cubesat")
    frame(c)
    c.text(56, 86, "Next stop: orbit", 34, INK, 700)
    for i, l in enumerate(
        [
            "A 3U CubeSat: 10 × 10 × 34 cm, up to 4 kg,",
            "with deployable solar wings and a camera",
            "on the nadir face pointing at the Earth.",
            "It's the class of satellite I want to build",
            "and launch from Uzbekistan.",
        ]
    ):
        c.text(56, 144 + i * 36, l, 22, INK2 if i < 3 else INK, 500 if i < 3 else 600)
    c.text(56, 354, "1U = 10 cm cube. Three of them stacked.", 18, INK3, 500)
    c.text(56, 382, "Open the 3D model below to rotate and inspect it.", 18, INK3, 500)
    c.text(56, 488, "NADIR IMAGER  ·  DEPLOYABLE 2x2 SOLAR ARRAYS  ·  UHF TURNSTILE", 13, INK4, 500, "mono")

    # Center CubeSat neatly with generous margins on both sides for clean engineering callouts
    s, cx, cy = 0.78, 926, 424

    def iso(x, y, z):
        return (cx + (x - y) * 0.866 * s, cy + (x + y) * 0.5 * s - z * s)

    def poly(ptsl):
        return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in ptsl) + "Z"

    def wing(sx):
        out = []
        for kk in range(2):
            xa, xb = sx * (56 + 104 * kk), sx * (156 + 104 * kk)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#0d1a2c" stroke="{GLINT}" stroke-width="1.6"/>')
            grid = []
            for j in range(1, 3):
                xx = xa + (xb - xa) * j / 3
                a, b = iso(xx, 0, 20), iso(xx, 0, 320)
                grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            for j in range(1, 6):
                zz = 20 + 300 * j / 6
                a, b = iso(xa, 0, zz), iso(xb, 0, zz)
                grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            out.append(f'<path d="{"".join(grid)}" stroke="{GLINT}" stroke-opacity=".35" stroke-width="1"/>')
        out.append(f'<path d="{poly([(sx*50,0,160),(sx*56,0,160),(sx*56,0,180),(sx*50,0,180)])}" fill="{INK3}"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w{"r" if sx > 0 else "l"}" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'

    # Faint optical nadir FOV cone pointing downward from bottom face (z=0)
    nc = iso(0, 0, -14)
    c.add(f'<path class="fov" d="M{nc[0]-16:.1f} {nc[1]+6:.1f}L{nc[0]-74:.1f} {H-22}H{nc[0]+74:.1f}L{nc[0]+16:.1f} {nc[1]+6:.1f}Z" fill="{GLINT}" fill-opacity=".07"/>')

    c.add(wing(-1))
    top = [(-50, -50, 340.5), (50, -50, 340.5), (50, 50, 340.5), (-50, 50, 340.5)]
    fx = [(50, -50, 0), (50, 50, 0), (50, 50, 340.5), (50, -50, 340.5)]
    fy = [(-50, 50, 0), (50, 50, 0), (50, 50, 340.5), (-50, 50, 340.5)]
    c.add(f'<path d="{poly(fy)}" fill="{PANEL}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(fx)}" fill="{RAISED}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(top)}" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')

    # Nadir optical baffle peeking below z=0
    c.add(f'<ellipse cx="{nc[0]:.1f}" cy="{nc[1]+10:.1f}" rx="20" ry="11" fill="{VOID}" stroke="{GLINT}" stroke-width="1.5"/>')
    c.add(f'<ellipse cx="{nc[0]:.1f}" cy="{nc[1]+10:.1f}" rx="10" ry="5.5" fill="#0d1a2c" stroke="{GLINT}" stroke-opacity=".6" stroke-width="1"/>')

    seams = []
    for zz in (113.5, 227):
        for a3, b3 in (((-50, 50, zz), (50, 50, zz)), ((50, 50, zz), (50, -50, zz))):
            a, b = iso(*a3), iso(*b3)
            seams.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(seams)}" stroke="{LINE2}" stroke-width="1.4" stroke-dasharray="5 4"/>')

    ant = []
    for d3 in ((170, 0), (-170, 0), (0, 170), (0, -170)):
        a, b = iso(0, 0, 342), iso(d3[0], d3[1], 342)
        ant.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(ant)}" stroke="{INK3}" stroke-width="1.6"/>')
    c.add(wing(1))

    # FIX #1: Place 340.5 mm dimension cleanly OUTSIDE the far-left solar wing tip!
    w_left_x = iso(-260, 0, 0)[0]
    dx = w_left_x - 36
    top_y = iso(0, 0, 340.5)[1]
    bot_y = iso(0, 0, 0)[1]
    c.add(
        f'<path d="M{dx:.1f} {bot_y:.1f}V{top_y:.1f}'
        f'M{dx-6:.1f} {bot_y:.1f}H{dx+6:.1f}M{dx-6:.1f} {top_y:.1f}H{dx+6:.1f}" stroke="{REVIEW}" stroke-width="1.5"/>'
        f'<path d="M{dx+10:.1f} {top_y:.1f}H{iso(-50,-50,340.5)[0]:.1f}'
        f'M{dx+10:.1f} {bot_y:.1f}H{iso(-50,50,0)[0]:.1f}" stroke="{REVIEW}" stroke-opacity=".3" stroke-width="1" stroke-dasharray="3 4"/>'
    )
    mid_y = (top_y + bot_y) / 2
    c.add(f'<g transform="rotate(-90 {dx-14:.1f} {mid_y:.1f})">')
    c.text(dx - 14, mid_y - 2, "340.5 mm", 14, REVIEW, 600, "mono", anchor="middle")
    c.add("</g>")

    # FIX #2: Clean 100 mm isometric edge bar with crisp ticks
    a, b = iso(-50, 50, 0), iso(50, 50, 0)
    c.add(
        f'<path d="M{a[0]:.1f} {a[1]+34:.1f}L{b[0]:.1f} {b[1]+34:.1f}'
        f'M{a[0]:.1f} {a[1]+28:.1f}V{a[1]+40:.1f}M{b[0]:.1f} {b[1]+28:.1f}V{b[1]+40:.1f}" stroke="{REVIEW}" stroke-width="1.4"/>'
    )
    c.text((a[0] + b[0]) / 2 - 12, (a[1] + b[1]) / 2 + 58, "100 mm", 14, REVIEW, 600, "mono", anchor="middle")
    c.text(nc[0], H - 28, "nadir camera", 12, GLINT, 500, "mono", anchor="middle")

    # FIX #3: Place 1U / 2U / 3U neatly on a clean right-hand index column outside the right wing!
    rx = 1218
    for zz, lab in ((57, "1U"), (170, "2U"), (284, "3U")):
        p2 = iso(50, -50, zz)
        c.text(rx, p2[1] + 5, lab, 14, INK3, 600, "mono", anchor="end")
        c.add(f'<path d="M{rx-30} {p2[1]:.1f}H{rx-62}" stroke="{LINE2}" stroke-width="1.2"/>')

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
        "An isometric drawing of a 3U CubeSat, 100 by 100 by 340.5 millimetres, with unfolding solar wings and a nadir Earth-imaging camera.",
    )


# ───────────────────────────── NEW: Interactive Ground-Station Signal Console ─────────────────────────────
def signal_console():
    W, H = 1280, 178
    c = Canvas(W, H, "signal")
    frame(c)

    c.add(f'<circle class="led" cx="56" cy="52" r="5" fill="{TIER_A}"/>')
    c.text(72, 57, "OPEN FREQUENCY   ·   TASHKENT GROUND STATION", 14, INK3, 500, "mono")
    c.text(56, 102, "Transmit a signal to my inbox", 28, INK, 700)
    c.text(56, 134, "Pick a channel below to open a pre-filled dispatch straight in this repository.", 18, INK3, 500)

    # Animated radio wave arcs on the right side (clean clearance above frequency label)
    rx, ry = 1138, 76
    c.add(f'<circle cx="{rx}" cy="{ry}" r="5" fill="{GLINT}"/>')
    for idx, rad in enumerate((16, 30, 44, 58)):
        c.add(f'<circle class="w{idx}" cx="{rx}" cy="{ry}" r="{rad}" fill="none" stroke="{GLINT}" stroke-width="1.4"/>')
    c.text(rx, 158, "145.800 MHz", 12, INK4, 500, "mono", anchor="middle")

    css = (
        ".led{animation:ld 1.8s infinite}@keyframes ld{0%,100%{opacity:1}50%{opacity:.3}}"
        ".w0{animation:wv 3.2s 0s infinite}.w1{animation:wv 3.2s .4s infinite}"
        ".w2{animation:wv 3.2s .8s infinite}.w3{animation:wv 3.2s 1.2s infinite}"
        "@keyframes wv{0%{opacity:.75}70%,100%{opacity:.08}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.w0,.w1{opacity:.45}.w2,.w3{opacity:.18}}"
    )
    c.save(
        "signal-console.svg",
        css,
        "Ground station signal console",
        "An open-frequency receiver animation inviting visitors to transmit a hello ping, suggest a satellite target, or start a hardware/AI collaboration.",
    )


def readme():
    tpl = open(os.path.join(HERE, "README.template.md"), encoding="utf-8").read()
    geo = open(os.path.join(ROOT, "assets", "src", "top-sites.geojson"), encoding="utf-8").read()
    md = tpl.replace("{{MAP}}", geo).replace("{{CUBESAT}}", cubesat_stl())

    def bust(m):
        f = os.path.join(ROOT, "assets", m.group(1))
        return f"./assets/{m.group(1)}?v=" + hashlib.md5(open(f, "rb").read()).hexdigest()[:8]

    md = re.sub(r"\./assets/([\w-]+\.svg)", bust, md)
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n").write(md)
    print("README.md", round(len(md) / 1024), "KB")


if __name__ == "__main__":
    st = stats()
    print("stats:", {k: v for k, v in st.items() if k not in ("langs", "weeks")}, "weeks_tail:", st["weeks"][-4:])
    hero(st)
    flight()
    tile_orbit()
    tile_agents()
    tile_machines()
    telemetry(st)
    cards.card_queue()
    cards.card_vibe()
    site_swipes()
    cubesat_blueprint()
    launch.build()
    signal_console()
    readme()
