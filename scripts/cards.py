from svgkit import *


def img_uri(path, size=None):
    if path.lower().endswith(".svg"):
        return "data:image/svg+xml;base64," + base64.b64encode(open(path, "rb").read()).decode()
    im = Image.open(path).convert("RGBA")
    if size:
        im = im.resize((size, size), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def card_queue():
    W, H = 1280, 480
    c = Canvas(W, H, "queue")
    frame(c, grid=True, accent=TIER_A)
    c.add(f'<image href="{img_uri(BRAND, 160)}" x="52" y="46" width="76" height="76"/>')
    c.text(144, 78, "Construction change review queue", 26, INK, 700)
    c.text(144, 110, "Team COSMONOVA at Uzspace Challenge 2", 19, INK3, 500)
    lines = [
        "Compares two Sentinel-2 scenes of New Tashkent,",
        "17 Aug 2023 and 16 Aug 2025, over 527 km².",
        "Each physical change a planner may need to",
        "check becomes a ranked site on a map.",
    ]
    for i, l in enumerate(lines):
        c.text(56, 186 + i * 36, l, 22, INK2, 500)
    c.text(56, 348, "Python · PyTorch · FastAPI · React · Leaflet", 19, INK3, 500)

    X, Wd = 668, 556
    c.add(f'<rect x="{X-22}" y="42" width="{Wd+44}" height="316" rx="14" fill="{PANEL}" stroke="{LINE}" stroke-width="1.2"/>')
    c.runs(X, 82, [("1,985 sites", INK, "sans", 700), ("  across 4,643.87 ha", INK3, "sans", 500)], 28)
    gap = 4
    avail = Wd - 2 * gap
    segs = [
        ("A", 597, TIER_A, "review first"),
        ("B", 577, REVIEW, "mixed signals"),
        ("C", 811, LINE2, "review last"),
    ]
    x = X
    for k, n, col, cap in segs:
        w = avail * n / 1985
        c.add(f'<rect x="{x:.1f}" y="106" width="{w:.1f}" height="24" rx="4" fill="{col}"/>')
        c.keycap(x, 148, 28, k, k)
        c.text(x + 38, 173, f"{n}", 29, INK, 700)
        c.text(x, 204, cap, 17, INK3, 500)
        x += w + gap

    c.add(f'<path d="M{X} 230H{X+Wd}" stroke="{LINE}" stroke-width="1.4"/>')
    cols = [
        (X, "14 of 20", ["top-ranked sites", "were construction"]),
        (X + 206, "0", ["false positives in", "26-point audit"]),
        (X + 388, "3", ["changes missed", "in that audit"]),
    ]
    for cx, big, cap in cols:
        c.text(cx, 284, big, 42, INK, 700, track=-10)
        for i, l in enumerate(cap):
            c.text(cx, 314 + i * 23, l, 17, INK3, 500)

    c.add(f'<path d="M56 388H{W-56}" stroke="{LINE}" stroke-width="1.2"/>')
    c.runs(
        56,
        420,
        [
            ("Every site stays ", INK3, "sans", 500),
            ("requires_review", INK, "mono", 500),
            (". A satellite shows physical change, never a permit.", INK3, "sans", 500),
        ],
        18,
    )
    c.text(
        56,
        450,
        "Labels come from an AI model reading 10 m imagery, not from surveyors. Twenty labels give a wide range (95%: 0.48 to 0.85).",
        17,
        INK4,
        500,
    )
    c.save(
        "card-review-queue.svg",
        title="Construction change review queue",
        desc="1,985 flagged sites split into tiers A 597, B 577, C 811. Top 20 precision 14 of 20, 0 false positives and 3 missed in a 26-point check.",
    )


def pen_box(c, x0, y0, x1, y1, col, sw=3.8):
    d = (
        f"M{x0-7} {y0+2}L{x1+6} {y0-3}"
        f"M{x1+1} {y0-8}L{x1+4} {y1+6}"
        f"M{x1+8} {y1+1}L{x0-6} {y1+5}"
        f"M{x0+1} {y1+9}L{x0-3} {y0-6}"
    )
    c.add(
        f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def card_vibe():
    W, H = 1280, 456
    c = Canvas(W, H, "vibe")
    frame(c, grid=True, accent=DANGER)
    c.add(f'<image href="{img_uri(VS_MARK)}" x="52" y="48" width="76" height="76"/>')
    c.text(146, 82, "VibeStudio", 32, INK, 700)
    c.text(146, 115, "A visual studio beside your AI coding agent", 21, INK3, 500)
    lines = [
        "Edit a live site like in Figma. Cut video and",
        "audio on a multi-track timeline. When something",
        "looks wrong, draw a red box on it and press",
        "Show my agent.",
    ]
    for i, l in enumerate(lines):
        c.text(56, 188 + i * 36, l, 22, INK2, 500)
    c.text(56, 354, "TypeScript · React · MCP · Local-first", 19, INK3, 500)
    c.text(56, 384, "You bring your own API keys.", 19, INK4, 500)

    # page wireframe
    px, py, pw, ph = 678, 52, 240, 220
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.6"/>')
    c.add(f'<path d="M{px} {py+32}H{px+pw}" stroke="{LINE}" stroke-width="1.5"/>')
    for i in range(3):
        c.add(f'<circle cx="{px+18+i*16}" cy="{py+16}" r="4.5" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+58}" width="154" height="15" rx="4" fill="{LINE2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+84}" width="188" height="9" rx="4" fill="{RAISED2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+102}" width="152" height="9" rx="4" fill="{RAISED2}"/>')
    c.add(f'<rect x="{px+24}" y="{py+144}" width="110" height="40" rx="10" fill="{RAISED2}" stroke="{LINE2}" stroke-width="1.5"/>')
    c.add(f'<rect x="{px+44}" y="{py+160}" width="70" height="8" rx="4" fill="{INK3}"/>')
    pen_box(c, px + 24, py + 144, px + 134, py + 184, DANGER)
    c.add(f'<circle class="p_ring" cx="{px+148}" cy="{py+140}" r="12" fill="none" stroke="{DANGER}" stroke-width="2"/>')
    c.add(f'<circle cx="{px+148}" cy="{py+140}" r="12" fill="{DANGER}"/>')
    c.text(px + 148, py + 146, "1", 16, "#ffffff", 800, anchor="middle")

    # animated MCP data arrow
    ax = px + pw + 10
    c.add(
        f'<path class="flow" d="M{ax} {py+108}H{ax+32}" stroke="{DANGER}" stroke-width="2.2" stroke-dasharray="5 4"/>'
        f'<path d="M{ax+25} {py+100}L{ax+34} {py+108}L{ax+25} {py+116}" fill="none" stroke="{INK2}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    )

    # agent panel
    gx, gy, gw, gh = 972, 52, 256, 220
    c.add(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="12" fill="{PANEL}" stroke="{LINE2}" stroke-width="1.6"/>')
    c.add(f'<circle class="live" cx="{gx+gw-20}" cy="{gy+22}" r="4.5" fill="{TIER_A}"/>')
    c.text(gx + 20, gy + 30, "Your agent receives", 18, INK, 600)
    rows = [
        ("Screenshot", "red box burned in", INK2, "sans"),
        ("Selector", ".hero .cta", INK, "mono"),
        ("Styles", "padding: 12px 20px", INK, "mono"),
    ]
    for i, (lab, val, col, f) in enumerate(rows):
        yy = gy + 50 + i * 54
        c.add(f'<rect x="{gx+14}" y="{yy}" width="{gw-28}" height="46" rx="8" fill="{RAISED}" stroke="{LINE}" stroke-width="1.2"/>')
        c.text(gx + 26, yy + 18, lab, 14, INK3, 500)
        c.text(gx + 26, yy + 38, val, 15 if f == "mono" else 16, col, 500, f)

    # primary CTA + MCP clients
    c.add(f'<rect x="{px}" y="{py+ph+26}" width="206" height="48" rx="10" fill="{INK}"/>')
    c.text(px + 103, py + ph + 57, "Show my agent", 20, "#070a0f", 700, anchor="middle")
    c.text(gx, py + ph + 40, "Claude Code · Codex · Cursor", 16, INK2, 500)
    c.text(gx, py + ph + 64, "Antigravity · OpenCode · Gemini CLI", 16, INK3, 500)
    c.text(gx, py + ph + 88, "Connected live over MCP.", 16, GLINT, 500)

    css = (
        f".p_ring{{transform-origin:{px+148}px {py+140}px;animation:pr 2.6s infinite}}"
        "@keyframes pr{0%{transform:scale(1);opacity:.85}65%,100%{transform:scale(2.1);opacity:0}}"
        ".flow{animation:flw 1.1s linear infinite}@keyframes flw{to{stroke-dashoffset:-9}}"
        ".live{animation:lv 2s infinite}@keyframes lv{0%,100%{opacity:1}50%{opacity:.35}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.p_ring{opacity:0}}"
    )
    c.save(
        "card-vibestudio.svg",
        css,
        title="VibeStudio",
        desc="A page wireframe with a red pen box around a button. Pressing Show my agent sends the agent a screenshot, the CSS selector and the computed styles.",
    )
