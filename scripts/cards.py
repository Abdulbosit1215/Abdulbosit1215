from svgkit import *


def img_uri(path, size=None):
    if path.lower().endswith(".svg"):
        return "data:image/svg+xml;base64," + base64.b64encode(open(path, "rb").read()).decode()
    im = Image.open(path).convert("RGBA")
    if size: im = im.resize((size, size), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def card_queue():
    W, H = 1280, 440
    c = Canvas(W, H, "queue"); frame(c)
    c.add(f'<image href="{img_uri(BRAND, 160)}" x="52" y="48" width="72" height="72"/>')
    c.text(144, 82, "Construction change review queue", 30, INK, 700)
    c.text(144, 114, "Team COSMONOVA at Uzspace Challenge 2", 21, INK3, 500)
    lines = ["Compares two Sentinel-2 scenes of New Tashkent,",
             "17 Aug 2023 and 16 Aug 2025, over 527 km².",
             "Each physical change a planner may need to",
             "check becomes a ranked site on a map."]
    for i, l in enumerate(lines): c.text(56, 186 + i * 36, l, 23, INK2, 500)
    c.text(56, 348, "Python, PyTorch, FastAPI, React, Leaflet.", 20, INK3, 500)

    X, Wd = 700, 524
    c.runs(X, 70, [("1,985 sites", INK, "sans", 700), ("  on 4,643.87 ha", INK3, "sans", 500)], 30)
    gap = 3; avail = Wd - 2 * gap
    segs = [("A", 597, TIER_A, "review first"), ("B", 577, REVIEW, "mixed signals"), ("C", 811, LINE2, "review last")]
    x = X
    for k, n, col, cap in segs:
        w = avail * n / 1985
        c.add(f'<rect x="{x:.1f}" y="96" width="{w:.1f}" height="26" rx="3" fill="{col}"/>')
        c.keycap(x, 142, 26, k, k)
        c.text(x + 36, 166, f"{n}", 30, INK, 700)
        c.text(x, 200, cap, 18, INK3, 500)
        x += w + gap
    c.add(f'<path d="M{X} 228H{X+Wd}" stroke="{LINE}" stroke-width="1.5"/>')
    cols = [(X, "14 of 20", ["top-ranked sites", "were construction"]),
            (X + 218, "0", ["false positives in", "the 26-point check"]),
            (X + 392, "3", ["changes missed in", "that same check"])]
    for cx, big, cap in cols:
        c.text(cx, 282, big, 46, INK, 700, track=-10)
        for i, l in enumerate(cap): c.text(cx, 314 + i * 24, l, 18, INK3, 500)
    c.runs(56, 394, [("Every site stays ", INK3, "sans", 500), ("requires_review", INK2, "mono", 500),
                     (". A satellite shows physical change, never a permit.", INK3, "sans", 500)], 18)
    c.text(56, 420, "Labels come from an AI model reading 10 m imagery, not from surveyors. Twenty labels give a wide range (95%: 0.48 to 0.85).", 18, INK3, 500)
    c.save("card-review-queue.svg", title="Construction change review queue",
           desc="1,985 flagged sites split into tiers A 597, B 577, C 811. Top 20 precision 14 of 20, 0 false positives and 3 missed in a 26-point check.")

# ───────────────────────────── CARD: VibeStudio ─────────────────────────────
def pen_box(c, x0, y0, x1, y1, col, sw=3.6):
    # four strokes that overshoot their corners, like a red pen
    d = (f"M{x0-7} {y0+2}L{x1+6} {y0-3}"
         f"M{x1+1} {y0-8}L{x1+4} {y1+6}"
         f"M{x1+8} {y1+1}L{x0-6} {y1+5}"
         f"M{x0+1} {y1+9}L{x0-3} {y0-6}")
    c.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')

def card_vibe():
    W, H = 1280, 440
    c = Canvas(W, H, "vibe"); frame(c)
    c.add(f'<image href="{img_uri(VS_MARK)}" x="52" y="48" width="72" height="72"/>')
    c.text(144, 82, "VibeStudio", 30, INK, 700)
    c.text(144, 114, "A visual studio beside your AI coding agent", 21, INK3, 500)
    lines = ["Edit a live site like in Figma. Cut video and",
             "audio on a multi-track timeline. When something",
             "looks wrong, draw a red box on it and press",
             "Show my agent."]
    for i, l in enumerate(lines): c.text(56, 186 + i * 36, l, 23, INK2, 500)
    c.text(56, 348, "TypeScript, React and MCP. Local-first;", 20, INK3, 500)
    c.text(56, 376, "you bring your own API keys.", 20, INK3, 500)

    # page wireframe
    px, py, pw, ph = 700, 56, 232, 214
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<path d="M{px} {py+30}H{px+pw}" stroke="{LINE2}" stroke-width="1.5"/>')
    for i in range(3): c.add(f'<circle cx="{px+18+i*16}" cy="{py+15}" r="4.5" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+56}" width="150" height="14" rx="3" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+80}" width="184" height="8" rx="3" fill="{LINE}"/>')
    c.add(f'<rect x="{px+24}" y="{py+98}" width="150" height="8" rx="3" fill="{LINE}"/>')
    c.add(f'<rect x="{px+24}" y="{py+142}" width="104" height="38" rx="9" fill="{RAISED2}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<rect x="{px+44}" y="{py+157}" width="64" height="8" rx="3" fill="{INK4}"/>')
    pen_box(c, px + 24, py + 142, px + 128, py + 180, DANGER)
    c.add(f'<circle cx="{px+142}" cy="{py+138}" r="11" fill="{DANGER}"/>')
    c.text(px + 142, py + 144, "1", 16, "#ffffff", 800, anchor="middle")

    # arrow
    ax = px + pw + 8
    c.add(f'<path d="M{ax} {py+105}H{ax+30}M{ax+23} {py+98}L{ax+31} {py+105}L{ax+23} {py+112}" fill="none" stroke="{INK3}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')

    # agent window
    gx, gy, gw, gh = 978, 56, 246, 214
    c.add(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="10" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.text(gx + 20, gy + 30, "Your agent receives", 18, INK2, 600)
    rows = [("Screenshot", "red box burned in", INK2, "sans"), ("Selector", ".hero .cta", INK, "mono"), ("Styles", "padding: 12px 20px", INK, "mono")]
    for i, (lab, val, col, f) in enumerate(rows):
        yy = gy + 52 + i * 52
        c.add(f'<rect x="{gx+14}" y="{yy}" width="{gw-28}" height="44" rx="8" fill="{RAISED}" stroke="{LINE}" stroke-width="1.2"/>')
        c.text(gx + 26, yy + 18, lab, 15, INK3, 500)
        c.text(gx + 26, yy + 37, val, 15 if f == "mono" else 16, col, 500, f)

    # the one action
    c.add(f'<rect x="{px}" y="{py+ph+26}" width="196" height="46" rx="10" fill="{INK}"/>')
    c.text(px + 98, py + ph + 56, "Show my agent", 20, "#0c0f13", 700, anchor="middle")
    c.text(gx, py + ph + 40, "Claude Code, Codex, Cursor,", 18, INK3, 500)
    c.text(gx, py + ph + 64, "Antigravity, OpenCode,", 18, INK3, 500)
    c.text(gx, py + ph + 88, "Gemini CLI. Over MCP.", 18, INK3, 500)
    c.save("card-vibestudio.svg", title="VibeStudio",
           desc="A page wireframe with a red pen box around a button. Pressing Show my agent sends the agent a screenshot, the CSS selector and the computed styles.")

