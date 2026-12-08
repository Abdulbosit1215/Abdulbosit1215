"""Builds every graphic in assets/ and writes README.md from README.template.md.

    python scripts/build.py            # uses GITHUB_TOKEN or `gh auth token` for live stats

Needs: fonttools, brotli, uharfbuzz, pillow.
"""
import datetime as dt
import json
import math
import os
import subprocess
import urllib.request

from svgkit import *          # Canvas, frame, palette, OUT, HERE
import cards
import launch

USER = "Abdulbosit1215"
TODAY = dt.date.today()
FIRST_COMMIT = dt.date(2022, 8, 1)        # account created
ORBIT, AGENT, MACHINE = GLINT, DANGER, REVIEW   # one colour per pillar
ROOT = os.path.join(HERE, "..")


def fmt(n): return f"{n:,}"

def pt(cx, cy, r, bearing):
    a = math.radians(bearing)
    return cx + r * math.sin(a), cy - r * math.cos(a)


# ───────────────────────────── live stats ─────────────────────────────
def stats():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        try: token = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
        except OSError: token = ""
    q = """query($l:String!){user(login:$l){followers{totalCount}
      contributionsCollection{contributionCalendar{totalContributions}}
      repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount
        nodes{languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}"""
    s = {"repos": 20, "contrib": 161, "followers": 14,
         "langs": [("TypeScript", 0.6, "#3178c6"), ("Python", 0.25, "#3572A5"), ("Other", 0.15, "#5b6571")]}
    if token:
        req = urllib.request.Request("https://api.github.com/graphql",
                                     data=json.dumps({"query": q, "variables": {"l": USER}}).encode(),
                                     headers={"Authorization": f"bearer {token}", "User-Agent": "profile-build"})
        try:
            u = json.load(urllib.request.urlopen(req, timeout=20))["data"]["user"]
            tot = {}
            for n in u["repositories"]["nodes"]:
                for e in n["languages"]["edges"]:
                    k = e["node"]["name"]; tot.setdefault(k, [0, e["node"]["color"] or INK4]); tot[k][0] += e["size"]
            allb = sum(v[0] for v in tot.values()) or 1
            top = sorted(tot.items(), key=lambda kv: -kv[1][0])[:5]
            langs = [(k, v[0] / allb, v[1]) for k, v in top]
            rest = 1 - sum(x[1] for x in langs)
            if rest > 0.005: langs.append(("Other", rest, INK4))
            s = {"repos": u["repositories"]["totalCount"], "followers": u["followers"]["totalCount"],
                 "contrib": u["contributionsCollection"]["contributionCalendar"]["totalContributions"], "langs": langs}
        except Exception as e:  # keep building with the fallback numbers
            print("stats fallback:", e)
    s["days"] = (TODAY - FIRST_COMMIT).days
    return s


# ───────────────────────────── hero: radar ─────────────────────────────
BLIPS = [  # label, bearing, range, pillar colour, ambition?
    ("Review queue", 52, 50, ORBIT, False),
    ("VibeStudio", 162, 56, AGENT, False),
    ("Eco-marathon car", 262, 58, MACHINE, False),
    ("CV research", 22, 128, ORBIT, True),
    ("VibeStudio v1", 98, 136, AGENT, True),
    ("Hardware startup", 222, 136, MACHINE, True),
    ("CubeSat in orbit", 318, 196, ORBIT, True),
]

def hero(s):
    W, H = 1280, 610
    c = Canvas(W, H, "hero"); frame(c)
    T = 8  # sweep period, seconds
    css = []

    # top bar
    c.text(36, 31, "Ground station, Tashkent     41.31° N   69.28° E", 15, INK3, 500, "mono")
    c.add(f'<circle class="led" cx="1066" cy="26" r="5" fill="{TIER_A}"/>')
    c.text(1080, 31, "Live", 16, INK2, 600)
    c.text(1244, 31, f"T+ {fmt(s['days'])} days", 15, GLINT, 500, "mono", anchor="end")
    c.add(f'<path d="M0 50H{W}" stroke="{LINE}" stroke-width="1.5"/>')

    # left column
    size = 108
    while c.width("Abdulbosit", size, 700, track=-18) > 560: size -= 2
    c.text(50, 166, "Abdulbosit", size, INK, 700, track=-18)
    c.text(56, 226, "Software for satellites and AI agents.", 26, INK2, 500)
    c.text(56, 262, "Hardware for the road, the workshop and, next, orbit.", 26, INK3, 500)

    rows = [("Orbit", "Change detection over New Tashkent", "tracking", ORBIT),
            ("Agents", "VibeStudio, a studio beside coding agents", "building", AGENT),
            ("Machines", "Carbon-fibre car shell, CNC, 3D printers", "on the bench", MACHINE)]
    y0 = 320
    for i, (name, desc, status, col) in enumerate(rows):
        y = y0 + i * 70
        c.add(f'<path d="M56 {y-14}H600" stroke="{LINE}" stroke-width="1.2"/>')
        c.add(f'<circle class="p{i}" cx="64" cy="{y+16}" r="5.5" fill="{col}"/>')
        c.text(84, y + 15, name, 22, INK, 700)
        c.text(84, y + 42, desc, 18, INK3, 500)
        c.text(600, y + 15, status, 15, col, 500, "mono", anchor="end")
        css.append(f".p{i}{{animation:led 2.4s {i*0.8:.1f}s infinite}}")
    c.add(f'<path d="M56 {y0+196}H600" stroke="{LINE}" stroke-width="1.2"/>')
    c.text(56, 578, "Uzbekistan. Team lead at COSMONOVA.", 18, INK3, 500)

    # radar
    cx, cy, R = 968, 322, 210
    c.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{PANEL}"/>')
    for r in (R / 3, 2 * R / 3, R):
        c.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{LINE2 if r == R else LINE}" stroke-width="1.3"/>')
    c.add(f'<path d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}" stroke="{LINE}" stroke-width="1"/>')
    ticks = []
    for a in range(0, 360, 5):
        r2 = R + (12 if a % 30 == 0 else 6)
        x1, y1 = pt(cx, cy, R, a); x2, y2 = pt(cx, cy, r2, a)
        ticks.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
    c.add(f'<path d="{"".join(ticks)}" stroke="{INK4}" stroke-width="1.2"/>')
    for a in range(0, 360, 30):
        x, y = pt(cx, cy, R + 27, a)
        c.text(x, y + 5, f"{a:03d}", 12, INK4, 500, "mono", anchor="middle")
    for r, lab in ((R / 3, "now"), (2 * R / 3, "next"), (R, "target")):
        c.text(cx + 6, cy + r - 6, lab, 13, INK3, 500, "mono")

    # sweep (trailing wedges, then the beam)
    wedges = []
    for a1, a2, op in ((-40, -26, .04), (-26, -14, .07), (-14, -5, .12), (-5, 0, .2)):
        x1, y1 = pt(cx, cy, R, a1); x2, y2 = pt(cx, cy, R, a2)
        wedges.append(f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}Z" fill="{GLINT}" fill-opacity="{op}"/>')
    c.add(f'<g class="sweep">{"".join(wedges)}<path d="M{cx} {cy}V{cy-R}" stroke="{GLINT}" stroke-width="2" stroke-opacity=".9"/></g>')
    css.append(f".sweep{{transform-origin:{cx}px {cy}px;animation:spin {T}s linear infinite}}")

    for i, (lab, b, r, col, amb) in enumerate(BLIPS):
        x, y = pt(cx, cy, r, b)
        delay = -(T - b / 360 * T)
        c.add(f'<circle class="r{i}" cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{col}" stroke-width="2"/>')
        css.append(f".r{i}{{transform-origin:{x:.1f}px {y:.1f}px;animation:burst {T}s {delay:.2f}s linear infinite}}")
        if amb:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{PANEL}" stroke="{col}" stroke-width="2.2" stroke-dasharray="3.2 2.4"/>')
        else:
            c.add(f'<circle class="b{i}" cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{col}"/>')
        css.append(f".b{i}{{animation:blip {T}s {delay:.2f}s linear infinite}}")
        right = b < 180
        big = lab == "CubeSat in orbit"
        c.text(x + (14 if right else -14), y + 5, lab, 17 if big else 15, INK if big else INK2, 700 if big else 500,
               anchor="start" if right else "end", halo=PANEL)

    # legend
    c.add(f'<circle cx="{cx+52}" cy="{H-38}" r="6" fill="{INK2}"/>')
    c.text(cx + 66, H - 32, "built or running", 15, INK3, 500)
    c.add(f'<circle cx="{cx+212}" cy="{H-38}" r="6" fill="none" stroke="{INK2}" stroke-width="2" stroke-dasharray="3.2 2.4"/>')
    c.text(cx + 226, H - 32, "ambition", 15, INK3, 500)

    css += ["@keyframes spin{to{transform:rotate(360deg)}}",
            "@keyframes blip{0%{opacity:1}55%{opacity:.4}100%{opacity:.4}}",
            "@keyframes burst{0%{transform:scale(1);opacity:.9}28%{transform:scale(3.4);opacity:0}100%{opacity:0}}",
            "@keyframes led{0%,100%{opacity:1}50%{opacity:.3}}",
            ".led{animation:led 1.6s infinite}",
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"]
    c.save("hero.svg", "".join(css), "Abdulbosit",
           "A radar sweeps over my projects. Inner ring: the review queue, VibeStudio and an eco-marathon car. "
           "Outer rings: CV research, VibeStudio v1, a hardware startup and, at the edge, a CubeSat in orbit.")


# ───────────────────────────── flight plan ─────────────────────────────
EVENTS = [  # s along trajectory, event, lines, side
    (0.00, "Liftoff, 2022", ["First repositories:", "Telegram bots in Uzbek"], "right"),
    (0.15, "Max-Q", ["Computer vision: YOLO,", "licence-plate reading"], "right"),
    (0.31, "Stage separation", ["Carbon-fibre shell for a", "Shell Eco-marathon car"], "right"),
    (0.48, "Now", ["Team lead at COSMONOVA,", "building VibeStudio"], "above"),
    (0.65, "Orbit insertion", ["VibeStudio v1, used by", "real teams"], "below"),
    (0.81, "Transfer burn", ["A hardware company:", "printers, CNC, robots"], "below"),
    (0.985, "Target orbit", ["A CubeSat from Uzbekistan", "imaging the Earth"], "above-end"),
]

def flight():
    W, H = 1280, 560
    c = Canvas(W, H, "flight"); frame(c)
    c.text(56, 64, "Flight plan", 26, INK, 700)
    c.text(56, 94, "From first commit to orbit", 18, INK3, 500)
    c.add(f'<path d="M980 {H-34}H1020" stroke="{INK}" stroke-width="2.5"/>')
    c.text(1030, H - 28, "flown", 16, INK3, 500)
    c.add(f'<path d="M1100 {H-34}H1140" stroke="{REVIEW}" stroke-width="2.5" stroke-dasharray="7 6"/>')
    c.text(1150, H - 28, "planned", 16, INK3, 500)

    # Earth limb
    ER, ecx, ecy = 4200, 640, 486 + 4200
    c.add(f'<clipPath id="fc"><rect width="{W}" height="{H}" rx="16"/></clipPath><g clip-path="url(#fc)">')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER}" fill="{PANEL}" stroke="{GLINT}" stroke-opacity=".55" stroke-width="1.5"/>')
    c.add(f'<circle cx="{ecx}" cy="{ecy}" r="{ER+10}" fill="none" stroke="{GLINT}" stroke-opacity=".12" stroke-width="1"/>')
    for y in (150, 230, 310, 390):
        c.add(f'<path d="M40 {y}H{W-40}" stroke="{RAISED2}" stroke-width="1" stroke-dasharray="2 6"/>')
    c.add('</g>')

    gx = lambda x: ecy - math.sqrt(ER ** 2 - (x - ecx) ** 2)
    x0 = 112; y0 = gx(x0); top = 126
    def traj(s):
        return x0 + 1105 * s ** 1.6, y0 - (y0 - top) * (1 - (1 - s) ** 3)
    N = 240
    pts = [traj(i / N) for i in range(N + 1)]
    now_i = int(0.48 * N)
    d_flown = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[:now_i + 1])
    d_plan = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts[now_i:])
    c.add(f'<path d="{d_plan}" fill="none" stroke="{REVIEW}" stroke-width="2.5" stroke-dasharray="7 6" class="march"/>')
    c.add(f'<path d="{d_flown}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    # launch pad
    c.add(f'<path d="M{x0-16} {y0}H{x0+16}M{x0-9} {y0}L{x0} {y0-8}L{x0+9} {y0}" stroke="{INK3}" stroke-width="2" fill="none"/>')

    for s, ev, lines, side in EVENTS:
        x, y = traj(s)
        future = s > 0.5
        if ev == "Now":
            c.add(f'<circle class="nowring" cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="{GLINT}" stroke-width="2"/>')
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{GLINT}"/>')
        elif future:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{VOID}" stroke="{REVIEW}" stroke-width="2.5"/>')
        else:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/>')
        evcol = GLINT if ev == "Now" else (REVIEW if future else INK3)
        if side == "right":
            lx, ly, anc = x + 22, y + 4, "start"
            if s == 0: ly = y - 66
        elif side == "above":
            lx, ly, anc = x - 20, y - 86, "start"
        elif side == "below":
            lx, ly, anc = x - 10, y + 46, "start"
        else:
            lx, ly, anc = x + 10, y - 86, "end"
        c.text(lx, ly, ev, 15, evcol, 600, "mono", anchor=anc)
        for k, l in enumerate(lines):
            c.text(lx, ly + 26 + k * 24, l, 18, INK if ev in ("Now", "Target orbit") else INK2, 600 if ev == "Target orbit" else 500, anchor=anc)

    # rocket flying the flown part, then holding at "now"
    rocket = (f'<g><path d="M-14 -5L6 -5L16 0L6 5L-14 5Z" fill="{INK}"/>'
              f'<path d="M-14 -5L-20 -10L-16 -4ZM-14 5L-20 10L-16 4Z" fill="{INK3}"/>'
              f'<path class="flame" d="M-15 -3L-30 0L-15 3Z" fill="{REVIEW}"/>'
              f'<animateMotion dur="9s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;0.75;1" '
              f'calcMode="spline" keySplines=".45 0 .55 1;0 0 1 1" path="{d_flown}"/></g>')
    c.add(rocket)
    css = (f".march{{animation:march 1.4s linear infinite}}@keyframes march{{to{{stroke-dashoffset:-13}}}}"
           f".nowring{{transform-origin:{traj(.48)[0]:.1f}px {traj(.48)[1]:.1f}px;animation:ring 2.2s infinite}}"
           "@keyframes ring{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}"
           ".flame{transform-origin:-15px 0;animation:fl .18s infinite alternate}@keyframes fl{to{transform:scaleX(.6)}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    c.save("flight-plan.svg", css, "Flight plan",
           "A launch trajectory. Flown: first repositories in 2022, computer vision, a carbon-fibre Shell Eco-marathon car shell, "
           "now team lead at COSMONOVA building VibeStudio. Planned: VibeStudio v1, a hardware company, and a CubeSat from Uzbekistan.")


# ───────────────────────────── pillar tiles ─────────────────────────────
def tile_base(name, sub, col):
    c = Canvas(600, 460, name); frame(c, 18)
    c.add(f'<circle cx="46" cy="370" r="7" fill="{col}"/>')
    c.text(64, 384, name, 46, INK, 700)
    c.text(40, 428, sub, 24, INK3, 500)
    return c

def tile_orbit():
    c = tile_base("Orbit", "Watching the ground change", ORBIT)
    rnd = random.Random(5); CS = 20; X0, Y0, C, R = 40, 36, 26, 14
    patch = {(c_, r) for r in range(4, 9) for c_ in range(9, 16) if not (r in (4, 8) and c_ in (9, 15))}
    spots = {(3, 10), (4, 10), (20, 3), (21, 3), (21, 4), (19, 11), (20, 11)}
    def layer(after):
        o = []
        for r in range(R):
            for cc in range(C):
                L = 22 + ((cc // 5 + r // 4) % 3) * 6 + rnd.randint(-2, 2)
                col = hexc(L - 2, L, L + 3)
                if after and (cc, r) in patch: v = rnd.randint(120, 160); col = hexc(v + 3, v + 1, v)
                if after and (cc, r) in spots: v = rnd.randint(196, 212); col = hexc(v, v + 2, v + 4)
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
    c.add(f'<g transform="translate({X0} {Y0})"><g clip-path="url(#oc)"><g>{layer(False)}</g><g class="scan">{layer(True)}'
          f'<path d="{outline(patch)}{outline({(3,10),(4,10)})}{outline({(20,3),(21,3),(21,4)})}{outline({(19,11),(20,11)})}" '
          f'fill="none" stroke="{REVIEW}" stroke-width="2.2" stroke-linecap="square"/></g>'
          f'<g class="beam"><rect x="0" y="-26" width="{PW}" height="26" fill="{GLINT}" fill-opacity=".1"/>'
          f'<rect x="0" y="-1" width="{PW}" height="2" fill="{GLINT}"/></g></g>'
          f'<rect x=".5" y=".5" width="{PW-1}" height="{PH-1}" rx="8" fill="none" stroke="{LINE2}"/></g>')
    css = (".scan{clip-path:inset(0 0 100% 0);animation:sc 7s -4s infinite}"
                      f".beam{{animation:bm 7s -4s infinite}}@keyframes bm{{0%,6%{{transform:translateY(0);opacity:1}}52%{{transform:translateY({PH}px);opacity:1}}"
           f"56%,100%{{transform:translateY({PH}px);opacity:0}}}}"
           ".scan,.beam{animation-timing-function:cubic-bezier(.45,0,.55,1)}"
           "@media (prefers-reduced-motion:reduce){.scan{animation:none;clip-path:none}.beam{animation:none;opacity:0}}")
    # fade the after-layer out at the end of the loop so the next pass starts clean
    css += "@keyframes sc{0%,6%{clip-path:inset(0 0 100% 0);opacity:1}52%,86%{clip-path:inset(0 0 0 0);opacity:1}100%{clip-path:inset(0 0 0 0);opacity:0}}"
    c.save("tile-orbit.svg", css, "Orbit", "A satellite scan line passes over a pixel grid and reveals new construction outlined in amber.")

def tile_agents():
    c = tile_base("Agents", "Showing the agent what's wrong", AGENT)
    px, py, pw, ph = 40, 36, 330, 280
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<path d="M{px} {py+34}H{px+pw}" stroke="{LINE2}" stroke-width="1.5"/>')
    for i in range(3): c.add(f'<circle cx="{px+20+i*18}" cy="{py+17}" r="5" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+28}" y="{py+64}" width="200" height="18" rx="4" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+28}" y="{py+96}" width="260" height="10" rx="4" fill="{LINE}"/>')
    c.add(f'<rect x="{px+28}" y="{py+116}" width="210" height="10" rx="4" fill="{LINE}"/>')
    bx, by, bw, bh = px + 28, py + 170, 140, 48
    c.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{RAISED2}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<rect x="{bx+30}" y="{by+20}" width="80" height="9" rx="4" fill="{INK4}"/>')
    box = (f"M{bx-9} {by+2}L{bx+bw+8} {by-4}L{bx+bw+5} {by+bh+7}L{bx-7} {by+bh+5}Z")
    c.add(f'<path class="pen" d="{box}" pathLength="1" fill="none" stroke="{DANGER}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    c.add(f'<g class="pin"><circle cx="{bx+bw+8}" cy="{by-6}" r="13" fill="{DANGER}"/></g>')
    c.text(bx + bw + 8, by + 1, "1", 17, "#ffffff", 800, anchor="middle")
    # agent panel and the brief flying into it
    ax = 400
    c.add(f'<rect x="{ax}" y="{py}" width="160" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.text(ax + 18, py + 32, "Agent", 18, INK2, 600)
    for i, (lab, w) in enumerate((("PNG", 90), ("selector", 110), ("styles", 100))):
        yy = py + 58 + i * 52
        c.add(f'<g class="chip c{i}"><rect x="{ax+14}" y="{yy}" width="132" height="40" rx="8" fill="{RAISED}" stroke="{LINE}" stroke-width="1.2"/>'
              f'<rect x="{ax+28}" y="{yy+16}" width="{w-30}" height="8" rx="3" fill="{INK3 if i else DANGER}"/></g>')
    # cursor
    cur = (f'<g><path d="M0 0L0 22L6 16L10 26L14 24L10 15L18 15Z" fill="{INK}" stroke="{VOID}" stroke-width="1.5"/>'
           f'<animateMotion dur="7s" begin="-4.6s" repeatCount="indefinite" keyTimes="0;0.18;0.42;0.55;1" keyPoints="0;0.33;0.66;1;1" calcMode="linear" '
           f'path="M300 290L{bx-9} {by+2}L{bx+bw+8} {by+bh+6}L520 140"/></g>')
    c.add(cur)
    css = (".pen{stroke-dasharray:1;stroke-dashoffset:1;animation:pen 7s -4.6s infinite}"
           "@keyframes pen{0%,18%{stroke-dashoffset:1;opacity:1}42%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
           ".pin{opacity:0;animation:pop 7s -4.6s infinite}@keyframes pop{0%,42%{opacity:0}46%,92%{opacity:1}100%{opacity:0}}"
           ".chip{opacity:0;animation:chip 7s -4.6s infinite}"
           "@keyframes chip{0%,55%{opacity:0;transform:translateX(-40px)}62%,92%{opacity:1;transform:translateX(0)}100%{opacity:0}}"
           ".c1{animation-delay:-4.35s}.c2{animation-delay:-4.1s}"
           "@media (prefers-reduced-motion:reduce){.pen{animation:none;stroke-dashoffset:0}.pin,.chip{animation:none;opacity:1}}")
    c.save("tile-agents.svg", css, "Agents", "A cursor draws a red box around a button; a screenshot, selector and styles slide into the agent panel.")

def tile_machines():
    c = tile_base("Machines", "Shells, toolpaths and wheels", MACHINE)
    # build plate grid
    g = "".join(f"M{x} 300V310" for x in range(60, 560, 20))
    c.add(f'<path d="M40 300H560" stroke="{LINE2}" stroke-width="2"/><path d="{g}" stroke="{LINE}" stroke-width="1.2"/>')
    # eco-marathon shell side profile, printed in layers
    shell = "M70 280C90 200 170 130 300 118C420 110 520 170 540 262L540 280Z"
    layers = []
    for i, off in enumerate((0, 10, 20)):
        layers.append(f'<path class="ly l{i}" d="{shell}" transform="translate(0 {off*0}) scale(1)" pathLength="1" fill="none" '
                      f'stroke="{MACHINE if i == 0 else INK3}" stroke-opacity="{1 if i == 0 else .5}" stroke-width="{3 if i == 0 else 1.5}" '
                      f'stroke-linejoin="round" style="transform-origin:300px 280px;transform:scale({1 - off/200:.3f})"/>')
    c.add(f'<path d="{shell}" fill="{PANEL}" stroke="{LINE2}" stroke-width="2"/>')
    c.add("".join(layers[::-1]))
    c.add(f'<path class="win" d="M250 150C300 132 360 132 410 148L396 176C350 166 300 166 262 178Z" fill="{RAISED2}" stroke="{INK3}" stroke-width="1.5"/>')
    for wx in (150, 450):
        c.add(f'<g class="wheel"><circle cx="{wx}" cy="282" r="24" fill="{VOID}" stroke="{INK2}" stroke-width="3"/>'
              f'<circle cx="{wx}" cy="282" r="6" fill="{INK2}"/></g>')
    # nozzle following the outer pass
    c.add(f'<g><path d="M-9 -26H9L4 -8L0 0L-4 -8Z" fill="{INK}"/><rect x="-16" y="-40" width="32" height="14" rx="3" fill="{INK3}"/>'
          f'<animateMotion dur="8s" begin="-5.2s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;0.6;1" calcMode="linear" path="{shell}"/></g>')
    c.text(560, 66, "carbon fibre", 15, INK3, 500, "mono", anchor="end")
    css = (".ly{stroke-dasharray:1;stroke-dashoffset:1;animation:ly 8s -5.2s infinite linear}"
           "@keyframes ly{0%{stroke-dashoffset:1;opacity:1}60%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
           ".l1{animation-delay:-4.95s}.l2{animation-delay:-4.7s}"
           
           "@media (prefers-reduced-motion:reduce){.ly{animation:none;stroke-dashoffset:0}}")
    c.save("tile-machines.svg", css, "Machines", "A toolhead traces the side profile of an eco-marathon car shell, then the windscreen and wheels appear.")


# ───────────────────────────── telemetry strip ─────────────────────────────
def telemetry(s):
    W, H = 1280, 230
    c = Canvas(W, H, "telemetry"); frame(c)
    cols = [("Public repositories", fmt(s["repos"])), ("Contributions, last 12 months", fmt(s["contrib"])),
            ("Followers", fmt(s["followers"])), ("Mission elapsed", f"T+ {fmt(s['days'])} d")]
    for i, (lab, val) in enumerate(cols):
        x = 56 + i * 300
        c.text(x, 58, lab, 17, INK3, 500)
        c.text(x, 108, val, 44, INK, 700, track=-10)
        if i: c.add(f'<path d="M{x-28} 34V118" stroke="{LINE}" stroke-width="1.2"/>')
    x = 56; Wd = W - 112; y = 146
    for name, frac, col in s["langs"]:
        w = Wd * frac
        c.add(f'<rect x="{x:.1f}" y="{y}" width="{max(w-3, 1):.1f}" height="12" rx="3" fill="{col}"/>')
        x += w
    x = 56
    for name, frac, col in s["langs"]:
        c.add(f'<circle cx="{x+6}" cy="{y+44}" r="6" fill="{col}"/>')
        x += 18 + c.text(x + 18, y + 50, f"{name} {frac*100:.0f}%", 17, INK2, 500) + 30
    c.text(W - 56, y + 50, f"Updated {TODAY.day} {TODAY.strftime('%b %Y')}", 15, INK4, 500, "mono", anchor="end")
    c.save("telemetry.svg", "", "Telemetry",
           f"{s['repos']} public repositories, {s['contrib']} contributions in the last year, {s['followers']} followers.")


# ───────────────────────────── 3D CubeSat (ASCII STL for GitHub's viewer) ─────────────────────────────
def cubesat_stl():
    tris = []
    def box(x0, y0, z0, x1, y1, z1):
        v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        for a, b, cc, n in ((0, 2, 1, (0, 0, -1)), (0, 3, 2, (0, 0, -1)), (4, 5, 6, (0, 0, 1)), (4, 6, 7, (0, 0, 1)),
                            (0, 1, 5, (0, -1, 0)), (0, 5, 4, (0, -1, 0)), (3, 7, 6, (0, 1, 0)), (3, 6, 2, (0, 1, 0)),
                            (0, 4, 7, (-1, 0, 0)), (0, 7, 3, (-1, 0, 0)), (1, 2, 6, (1, 0, 0)), (1, 6, 5, (1, 0, 0))):
            tris.append((n, v[a], v[b], v[cc]))
    def cyl(cx, cy, z0, z1, r, n=24):
        for i in range(n):
            a1, a2 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1)); p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
            nm = (math.cos((a1 + a2) / 2), math.sin((a1 + a2) / 2), 0)
            tris.append((nm, (*p1, z0), (*p2, z0), (*p2, z1))); tris.append((nm, (*p1, z0), (*p2, z1), (*p1, z1)))
            tris.append(((0, 0, -1), (cx, cy, z0), (*p2, z0), (*p1, z0)))
    # 3U body, 100 x 100 x 340.5 mm, with corner rails
    box(-46, -46, 0, 46, 46, 340.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(sx * 50 - (8.5 if sx > 0 else 0), sy * 50 - (8.5 if sy > 0 else 0), -7, sx * 50 + (0 if sx > 0 else 8.5), sy * 50 + (0 if sy > 0 else 8.5), 347.5)
    # deployed solar wings, two panels each side
    for sx in (-1, 1):
        for k in range(2):
            a = 56 + k * 104
            box(min(sx * a, sx * (a + 100)), -1.5, 20, max(sx * a, sx * (a + 100)), 1.5, 320)
        box(min(sx * 50, sx * 56), -3, 160, max(sx * 50, sx * 56), 3, 180)  # hinge
    # camera on the nadir face, antennas on top
    cyl(0, 0, -30, 0, 34)
    for ang in (0, 90, 180, 270):
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        box(min(0, dx * 170) - 1.5, min(0, dy * 170) - 1.5, 341, max(0, dx * 170) + 1.5, max(0, dy * 170) + 1.5, 344)
    out = ["solid cubesat"]
    for n, a, b, cc in tris:
        out.append(f"facet normal {n[0]:.3g} {n[1]:.3g} {n[2]:.3g}\nouter loop\nvertex {a[0]:.1f} {a[1]:.1f} {a[2]:.1f}\n"
                   f"vertex {b[0]:.1f} {b[1]:.1f} {b[2]:.1f}\nvertex {cc[0]:.1f} {cc[1]:.1f} {cc[2]:.1f}\nendloop\nendfacet")
    out.append("endsolid cubesat")
    return "\n".join(out)


def readme():
    import hashlib, re
    tpl = open(os.path.join(HERE, "README.template.md"), encoding="utf-8").read()
    geo = open(os.path.join(ROOT, "assets", "src", "top-sites.geojson"), encoding="utf-8").read()
    md = tpl.replace("{{MAP}}", geo).replace("{{CUBESAT}}", cubesat_stl())
    def bust(m):  # GitHub's image proxy caches by URL, so every change gets a new URL
        f = os.path.join(ROOT, "assets", m.group(1))
        return f"./assets/{m.group(1)}?v=" + hashlib.md5(open(f, "rb").read()).hexdigest()[:8]
    md = re.sub(r"\./assets/([\w-]+\.svg)", bust, md)
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n").write(md)
    print("README.md", round(len(md) / 1024), "KB")


# ───────────────────────────── map of the top sites ─────────────────────────────
def site_map():
    W, H = 1280, 600
    c = Canvas(W, H, "map"); frame(c)
    geo = json.load(open(os.path.join(ROOT, "assets", "src", "top-sites.geojson"), encoding="utf-8"))
    pts = [p for f in geo["features"] for poly in f["geometry"]["coordinates"] for ring in poly for p in ring]
    lo0, lo1 = min(p[0] for p in pts), max(p[0] for p in pts)
    la0, la1 = min(p[1] for p in pts), max(p[1] for p in pts)
    kx = math.cos(math.radians((la0 + la1) / 2))
    MX0, MY0, MW, MH = 56, 120, W - 112, H - 196
    padf = 0.08
    sw, sh = (lo1 - lo0) * kx, (la1 - la0)
    k = min(MW / (sw * (1 + 2 * padf)), MH / (sh * (1 + 2 * padf)))
    ox = MX0 + (MW - sw * k) / 2; oy = MY0 + (MH - sh * k) / 2
    P = lambda lo, la: (ox + (lo - lo0) * kx * k, oy + (la1 - la) * k)
    c.text(56, 64, "Top 12 of 1,985 sites", 26, INK, 700)
    c.text(56, 94, "New Tashkent, ranked by review priority", 18, INK3, 500)
    c.add(f'<rect x="{MX0}" y="{MY0}" width="{MW}" height="{MH}" rx="10" fill="{PANEL}" stroke="{LINE}" stroke-width="1.2"/>')
    grid_at = len(c.body)
    # graticule every 0.02 degrees
    g = []; step = 0.02
    lo = math.ceil(lo0 / step) * step - step * 3
    while lo < lo1 + step * 3:
        x, _ = P(lo, la0)
        if MX0 < x < MX0 + MW:
            g.append(f"M{x:.1f} {MY0}V{MY0+MH}")
            c.text(x + 4, MY0 + MH - 8, f"{lo:.2f}° E", 12, INK4, 500, "mono")
        lo += step
    la = math.ceil(la0 / step) * step - step * 3
    while la < la1 + step * 3:
        _, y = P(lo0, la)
        if MY0 < y < MY0 + MH:
            g.append(f"M{MX0} {y:.1f}H{MX0+MW}")
            c.text(MX0 + 8, y - 6, f"{la:.2f}° N", 12, INK4, 500, "mono")
        la += step
    c.body.insert(grid_at, f'<path d="{"".join(g)}" stroke="{LINE}" stroke-width="1" stroke-dasharray="2 5"/>')
    css = []
    for i, f in enumerate(geo["features"]):
        pr = f["properties"]; col = pr["stroke"]
        d = "".join("M" + "L".join(f"{P(*q)[0]:.1f} {P(*q)[1]:.1f}" for q in ring) + "Z"
                    for poly in f["geometry"]["coordinates"] for ring in poly)
        ring_pts = [P(*q) for poly in f["geometry"]["coordinates"] for ring in poly for q in ring]
        cx = sum(p[0] for p in ring_pts) / len(ring_pts); cy = sum(p[1] for p in ring_pts) / len(ring_pts)
        c.add(f'<circle class="s{i}" cx="{cx:.1f}" cy="{cy:.1f}" r="14" fill="none" stroke="{col}" stroke-width="2"/>')
        css.append(f".s{i}{{transform-origin:{cx:.1f}px {cy:.1f}px;animation:ping 12s {i - 12}s infinite}}")
        c.add(f'<path d="{d}" fill="{col}" fill-opacity=".35" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
        c.text(cx + 14, cy - 10, f"{pr['rank']}", 15, INK, 700, halo=PANEL)
    # scale bar, 1 km
    km = k / 110.95  # pixels per km along a meridian
    bx, by = MX0 + MW - 24 - km, MY0 + MH - 22
    c.add(f'<path d="M{bx:.1f} {by}H{bx+km:.1f}M{bx:.1f} {by-6}V{by+6}M{bx+km:.1f} {by-6}V{by+6}" stroke="{INK3}" stroke-width="1.5"/>')
    c.text(bx, by - 12, "1 km", 13, INK3, 500)
    # legend
    c.add(f'<rect x="56" y="{H-50}" width="16" height="16" rx="4" fill="{TIER_A}" fill-opacity=".35" stroke="{TIER_A}" stroke-width="2"/>')
    c.text(82, H - 37, "Tier A, review first", 16, INK3, 500)
    c.runs(300, H - 37, [("Every site: ", INK3, "sans", 500), ("requires_review", INK2, "mono", 500)], 16)
    c.text(W - 56, H - 37, "Sentinel-2, Aug 2023 to Aug 2025", 16, INK3, 500, anchor="end")
    css += ["@keyframes ping{0%{transform:scale(.6);opacity:0}2%{opacity:1}10%{transform:scale(2.4);opacity:0}100%{opacity:0}}",
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"]
    c.save("site-map.svg", "".join(css), "Top 12 review sites",
           "Map of the 12 highest-priority construction change sites in New Tashkent, all tier A, each pinging in rank order.")


# ───────────────────────────── real before/after crops ─────────────────────────────
SITES = [("CHG-0012", "2.57 ha"), ("CHG-0010", "3.80 ha"), ("CHG-0009", "4.85 ha"), ("CHG-0003", "13.03 ha")]

def site_swipes():
    W, H = 1280, 530
    c = Canvas(W, H, "sites"); frame(c)
    c.text(56, 64, "Built between August 2023 and August 2025", 26, INK, 700)
    c.text(56, 94, "Real Sentinel-2 crops of sites the pipeline flagged. The red line is the outline it drew.", 18, INK3, 500)
    T, S, css = 9, 280, []
    for i, (sid, area) in enumerate(SITES):
        x, y = 56 + i * (S + 16), 120
        b = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2023.jpg"))
        a = img_uri_jpg(os.path.join(ROOT, "assets", "src", "sites", f"{sid}-2025.jpg"))
        c.add(f'<clipPath id="k{i}"><rect width="{S}" height="{S}" rx="10"/></clipPath>')
        c.add(f'<g transform="translate({x} {y})"><g clip-path="url(#k{i})">'
              f'<image href="{b}" width="{S}" height="{S}"/>'
              f'<g class="a{i}"><image href="{a}" width="{S}" height="{S}"/></g></g>'
              f'<g class="d{i}"><rect x="-1" width="2" height="{S}" fill="{INK}"/></g>'
              f'<rect x=".5" y=".5" width="{S-1}" height="{S-1}" rx="10" fill="none" stroke="{LINE2}"/></g>')
        dl = -5 + i * 0.5
        css.append(f".a{i}{{animation:sw{i} {T}s {dl:.1f}s infinite cubic-bezier(.45,0,.55,1)}}"
                   f".d{i}{{animation:dv{i} {T}s {dl:.1f}s infinite cubic-bezier(.45,0,.55,1)}}"
                   f"@keyframes sw{i}{{0%,22%{{clip-path:inset(0 0 0 0)}}48%,68%{{clip-path:inset(0 0 0 100%)}}94%,100%{{clip-path:inset(0 0 0 0)}}}}"
                   f"@keyframes dv{i}{{0%,22%{{transform:translateX(0);opacity:0}}24%{{opacity:1}}48%,68%{{transform:translateX({S}px);opacity:1}}"
                   f"70%{{opacity:1}}94%{{transform:translateX(0);opacity:1}}100%{{transform:translateX(0);opacity:0}}}}")
        c.text(x, y + S + 30, "2023", 14, INK3, 500, "mono")
        c.text(x + S, y + S + 30, "2025", 14, INK2, 500, "mono", anchor="end")
        c.runs(x, y + S + 60, [(sid, INK, "mono", 500), (f"   {area}", INK3, "sans", 500)], 16)
    c.text(56, H - 30, "Contains modified Copernicus Sentinel data, 2023 to 2025.", 15, INK4, 500)
    css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    c.save("site-swipes.svg", "".join(css), "Built between August 2023 and August 2025",
           "Four real Sentinel-2 crops that swipe between 2023 and 2025, showing new construction outlined in red.")

def img_uri_jpg(path):
    return "data:image/jpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()


# ───────────────────────────── CubeSat blueprint ─────────────────────────────
def cubesat_blueprint():
    W, H = 1280, 560
    c = Canvas(W, H, "cubesat"); frame(c)
    c.text(56, 92, "Next stop: orbit", 34, INK, 700)
    for i, l in enumerate(["A 3U CubeSat: 10 × 10 × 34 cm, up to 4 kg,",
                           "with deployable solar wings and a camera",
                           "on the face that points at the Earth.",
                           "It's the class of satellite I want to build",
                           "and launch from Uzbekistan."]):
        c.text(56, 150 + i * 36, l, 22, INK2 if i < 3 else INK, 500 if i < 3 else 600)
    c.text(56, 360, "1U = 10 cm cube. Three of them stacked.", 18, INK3, 500)
    c.text(56, 388, "Open the 3D model below to rotate it.", 18, INK3, 500)

    s, cx, cy = 0.82, 905, 446
    def iso(x, y, z): return (cx + (x - y) * 0.866 * s, cy + (x + y) * 0.5 * s - z * s)
    def poly(ptsl): return "M" + "L".join(f"{iso(*q)[0]:.1f} {iso(*q)[1]:.1f}" for q in ptsl) + "Z"
    def wing(sx):
        out = []
        for kk in range(2):
            xa, xb = sx * (56 + 104 * kk), sx * (156 + 104 * kk)
            out.append(f'<path d="{poly([(xa,0,20),(xb,0,20),(xb,0,320),(xa,0,320)])}" fill="#0d1a2c" stroke="{GLINT}" stroke-width="1.6"/>')
            grid = []
            for j in range(1, 3):
                xx = xa + (xb - xa) * j / 3
                a, b = iso(xx, 0, 20), iso(xx, 0, 320); grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            for j in range(1, 6):
                zz = 20 + 300 * j / 6
                a, b = iso(xa, 0, zz), iso(xb, 0, zz); grid.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
            out.append(f'<path d="{"".join(grid)}" stroke="{GLINT}" stroke-opacity=".35" stroke-width="1"/>')
        out.append(f'<path d="{poly([(sx*50,0,160),(sx*56,0,160),(sx*56,0,180),(sx*50,0,180)])}" fill="{INK3}"/>')
        hx, hy = iso(sx * 50, 0, 170)
        return f'<g class="w{"r" if sx > 0 else "l"}" style="transform-origin:{hx:.1f}px {hy:.1f}px">{"".join(out)}</g>'
    c.add(wing(-1))
    top = [(-50,-50,340.5),(50,-50,340.5),(50,50,340.5),(-50,50,340.5)]
    fx = [(50,-50,0),(50,50,0),(50,50,340.5),(50,-50,340.5)]
    fy = [(-50,50,0),(50,50,0),(50,50,340.5),(-50,50,340.5)]
    c.add(f'<path d="{poly(fy)}" fill="{PANEL}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(fx)}" fill="{RAISED}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')
    c.add(f'<path d="{poly(top)}" fill="{RAISED2}" stroke="{INK2}" stroke-width="1.6" stroke-linejoin="round"/>')
    seams = []
    for zz in (113.5, 227):
        for a3, b3 in (((-50, 50, zz), (50, 50, zz)), ((50, 50, zz), (50, -50, zz))):
            a, b = iso(*a3), iso(*b3); seams.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(seams)}" stroke="{LINE2}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    # camera aperture on the front face, antennas on top
    ax, ay = iso(0, 50, 60)
    c.add(f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="22" ry="26" transform="rotate(-30 {ax:.1f} {ay:.1f})" fill="{VOID}" stroke="{INK3}" stroke-width="1.5"/>')
    ant = []
    for d3 in ((170, 0), (-170, 0), (0, 170), (0, -170)):
        a, b = iso(0, 0, 342), iso(d3[0], d3[1], 342); ant.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
    c.add(f'<path d="{"".join(ant)}" stroke="{INK3}" stroke-width="1.6"/>')
    c.add(wing(1))
    # dimensions
    a, b = iso(-50, 50, 0), iso(-50, 50, 340.5)
    dx = a[0] - 34
    c.add(f'<path d="M{dx:.1f} {a[1]:.1f}V{b[1]:.1f}M{dx-6:.1f} {a[1]:.1f}H{dx+6:.1f}M{dx-6:.1f} {b[1]:.1f}H{dx+6:.1f}" stroke="{REVIEW}" stroke-width="1.4"/>')
    c.add(f'<g transform="rotate(-90 {dx-10:.1f} {(a[1]+b[1])/2:.1f})">')
    c.text(dx - 10, (a[1] + b[1]) / 2 - 2, "340.5 mm", 15, REVIEW, 500, "mono", anchor="middle")
    c.add('</g>')
    a, b = iso(-50, 50, 0), iso(50, 50, 0)
    c.add(f'<path d="M{a[0]:.1f} {a[1]+26:.1f}L{b[0]:.1f} {b[1]+26:.1f}" stroke="{REVIEW}" stroke-width="1.4"/>')
    c.text((a[0] + b[0]) / 2 - 8, (a[1] + b[1]) / 2 + 52, "100 mm", 15, REVIEW, 500, "mono", anchor="middle")
    for zz, lab in ((57, "1U"), (170, "2U"), (284, "3U")):
        p2 = iso(50, -50, zz)
        c.text(p2[0] + 12, p2[1] + 5, lab, 14, INK3, 500, "mono")
    css = (".wr,.wl{animation:dep 9s -5s infinite cubic-bezier(.45,0,.55,1)}"
           "@keyframes dep{0%,12%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}34%,88%{transform:rotate(30deg) scaleX(1) rotate(-30deg)}"
           "100%{transform:rotate(30deg) scaleX(.04) rotate(-30deg)}}"
           "@media (prefers-reduced-motion:reduce){.wr,.wl{animation:none}}")
    c.save("cubesat.svg", css, "3U CubeSat",
           "An isometric drawing of a 3U CubeSat, 100 by 100 by 340.5 millimetres, whose solar wings unfold and fold.")


if __name__ == "__main__":
    st = stats()
    print("stats:", {k: v for k, v in st.items() if k != "langs"}, [(n, round(f, 3)) for n, f, _ in st["langs"]])
    hero(st); flight(); tile_orbit(); tile_agents(); tile_machines(); telemetry(st)
    cards.card_queue(); cards.card_vibe(); site_swipes(); cubesat_blueprint(); launch.build()
    readme()
