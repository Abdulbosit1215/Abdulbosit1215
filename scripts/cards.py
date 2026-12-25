from svgkit import *


def img_uri(path, size=None):
    if path.lower().endswith(".svg"):
        # Normalize CRLF checkouts before embedding the SVG.
        with open(path, encoding="utf-8") as source:
            return "data:image/svg+xml;base64," + base64.b64encode(source.read().encode()).decode()
    im = Image.open(path).convert("RGBA")
    if size:
        im = im.resize((size, size), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def card_queue():
    """Dark COSMONOVA Ruled Validation Sheet — zero nested cards, sharp figure/table hierarchy."""
    W, H = 1280, 476
    c = Canvas(W, H, "queue")
    sheet(c, grid=True, marks=False)

    # Top title-block rule
    c.add(f'<rect x="2" y="2" width="{W-4}" height="44" fill="{PAPER2}"/>')
    c.add(f'<path d="M0 46H{W}" stroke="{BORDER}" stroke-width="1.5"/>')
    c.text(44, 30, "COSMONOVA  ·  UZSPACE CHALLENGE 2", 14, INK2, 600, "mono")
    c.text(W - 44, 30, "527 KM²  ·  SENTINEL-2 (10 M)", 14, INK3, 600, "mono", anchor="end")

    # Left editorial column (x=44..600)
    c.add(f'<rect x="44" y="72" width="66" height="66" rx="2" fill="{APERTURE}"/>')
    c.add(f'<image href="{img_uri(BRAND, 160)}" x="47" y="75" width="60" height="60"/>')
    c.text(128, 102, "Construction change", 30, INK, 700, "display", track=-14)
    c.text(128, 134, "review queue", 30, INK, 700, "display", track=-14)

    lines = [
        "Compares two Sentinel-2 scenes of New Tashkent,",
        "17 Aug 2023 and 16 Aug 2025. Every physical",
        "change a planner may need to check becomes",
        "a ranked parcel on a live map.",
    ]
    for i, l in enumerate(lines):
        c.text(44, 192 + i * 33, l, 21, INK2, 500)
    c.text(44, 344, "Python · PyTorch · FastAPI · React · Leaflet", 16, INK3, 600, "mono")

    # Single vertical architectural divider (no nested card!)
    c.add(f'<path d="M626 46V374" stroke="{BORDER}" stroke-width="1.5"/>')

    # Right validation ledger (x=664..1236)
    X, Wd = 664, 572
    c.runs(X, 98, [("1,985 sites", INK, "display", 700), ("  across 4,643.87 ha", INK3, "sans", 500)], 28)

    gap = 4
    avail = Wd - 2 * gap
    segs = [
        ("A", 597, EMERALD, "review first"),
        ("B", 577, AMBER, "mixed signals"),
        ("C", 811, "#3b475a", "review last"),
    ]
    x = X
    for k, n, col, cap in segs:
        w = avail * n / 1985
        c.add(f'<rect x="{x:.1f}" y="118" width="{w:.1f}" height="22" rx="1" fill="{col}"/>')
        c.keycap(x, 156, 26, k, k)
        c.text(x + 36, 179, f"{n}", 28, INK, 700, "display")
        c.text(x, 208, cap, 16, INK3, 500)
        x += w + gap

    c.add(f'<path d="M{X} 232H{X+Wd}" stroke="{RULE}" stroke-width="1.4"/>')
    cols = [
        (X, "14 of 20", ["top-ranked sites", "were construction"]),
        (X + 210, "0", ["false positives in", "26-point audit"]),
        (X + 394, "3", ["changes missed", "in that audit"]),
    ]
    for cx, big, cap in cols:
        c.text(cx, 286, big, 42, INK, 700, "display", track=-14)
        for i, l in enumerate(cap):
            c.text(cx, 316 + i * 23, l, 16, INK2, 500)

    # Full-width archival footnote band
    c.add(f'<path d="M0 374H{W}" stroke="{BORDER}" stroke-width="1.5"/>')
    c.add(f'<rect x="2" y="375" width="{W-4}" height="{H-377}" fill="{PAPER2}"/>')
    c.runs(
        44,
        412,
        [
            ("Every site stays ", INK2, "sans", 500),
            ("requires_review", GLINT, "mono", 600),
            (". A satellite shows physical change, never a permit.", INK2, "sans", 500),
        ],
        18,
    )
    c.text(
        44,
        444,
        "Labels come from an AI model reading 10 m imagery, not from surveyors. Twenty labels give a wide range (95%: 0.48 to 0.85).",
        16,
        INK3,
        500,
    )
    c.reg_marks(m=15, sz=4.5, col="#3b4b63")
    c.save(
        "card-review-queue.svg",
        title="Construction change review queue",
        desc="1,985 flagged sites split into tiers A 597, B 577, C 811. Top 20 precision 14 of 20, 0 false positives and 3 missed in a 26-point check.",
    )


def pen_box(c, x0, y0, x1, y1, col, sw=4.0):
    d = (
        f"M{x0-8} {y0+2}L{x1+7} {y0-3}"
        f"M{x1+1} {y0-8}L{x1+4} {y1+7}"
        f"M{x1+8} {y1+1}L{x0-7} {y1+5}"
        f"M{x0+1} {y1+9}L{x0-3} {y0-7}"
    )
    c.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def feedback_demo(compact=False):
    """Show one example of a pinned request, its CSS change and the result."""
    c = Canvas(580, 500, "feedback") if compact else Canvas(1120, 262, "feedback")
    sheet(c, grid=True, marks=False)
    if compact:
        c.add(f'<path d="M0 252H580" stroke="{BORDER}" stroke-width="2"/>')
        c.add('<g transform="translate(34 -5)">')
    else:
        c.add(f'<path d="M512 0V262" stroke="{BORDER}" stroke-width="2"/>')
    c.add('<g fill="none" stroke="#2a456b" stroke-width="2" transform="rotate(-18 256 131)">'
          '<ellipse cx="256" cy="131" rx="229" ry="73"/>'
          '<ellipse cx="256" cy="131" rx="209" ry="65" stroke-dasharray="3 11"/>'
          '<circle cx="27" cy="131" r="6" fill="#9cc3ff"/></g>')
    c.add(f'<rect class="button" x="119" y="89" width="274" height="84" rx="12" fill="{AMBER}"/>')
    c.add(f'<path d="M160 151L177 110L194 151L177 143Z" fill="{PAPER}"/>')
    c.text(213, 144, "Launch", 40, PAPER, 700, "display", track=-18)
    c.add('<g class="pin">')
    pen_box(c, 104, 74, 408, 188, SIGNAL, 5)
    pins = [(409, 74)]
    if not compact:
        pins.append((567, 56))
    for x, y in pins:
        c.add(f'<circle cx="{x}" cy="{y}" r="20" fill="{SIGNAL}"/>')
        c.text(x, y + 9, "1", 26, PAPER, 700, "display", anchor="middle")
    c.add('</g>')
    c.add(f'<path class="cursor" d="M0 0L10 39L17 27L28 44L36 39L25 22L39 20Z" '
          f'stroke="{PAPER}" stroke-width="3" stroke-linejoin="round" fill="{INK}"/>')
    if compact:
        c.add('</g><g transform="translate(-526 244)">')
        c.add(f'<g class="pin"><circle cx="567" cy="56" r="20" fill="{SIGNAL}"/>')
        c.text(567, 65, "1", 26, PAPER, 700, "display", anchor="middle")
        c.add('</g>')
    c.text(605, 67, "Make this button amber.", 32, INK, 700, "display", track=-12)
    c.text(550, 120, "button.launch", 23, INK2, 600, "mono")
    for y, color, label, class_name in (
        (155, COBALT, "- background: #9cc3ff", "before"),
        (210, AMBER, "+ background: #f0ad1c", "after"),
    ):
        c.add(f'<g class="{class_name}"><rect x="546" y="{y-23}" width="540" height="49" '
              f'fill="{color}" opacity=".09"/>')
        c.text(562, y + 11, label, 28, color, 600, "mono")
        c.add(f'<rect x="1034" y="{y-11}" width="26" height="26" rx="3" fill="{color}"/></g>')
    if compact:
        c.add('</g>')
    css = f"""
    .cursor {{transform:translate(424px,198px)}}
    @media (prefers-reduced-motion:no-preference) {{
      .cursor {{animation:point 8s ease-in-out infinite}}
      .pin {{animation:pin 8s ease-in-out infinite}}
      .after {{animation:patch 8s ease-in-out infinite}}
      .button {{animation:paint 8s ease-in-out infinite}}
    }}
    @keyframes point {{
      0%,8%,56%,100% {{transform:translate(424px,198px)}}
      25%,35% {{transform:translate(367px,103px)}}
    }}
    @keyframes pin {{0%,25%,99%,100%{{opacity:0}}30%,91%{{opacity:1}}}}
    @keyframes patch {{0%,38%,99%,100%{{opacity:0}}46%,91%{{opacity:1}}}}
    @keyframes paint {{0%,49%,100%{{fill:{COBALT}}}57%,92%{{fill:{AMBER}}}}}
    """
    c.save("feedback-compact.svg" if compact else "feedback.svg", css, "Pointing at a button in VibeStudio",
           "Illustrated feedback loop. A pin on the Launch button leads to a CSS change from blue to amber.")


def card_vibe():
    """Dark COSMONOVA Studio Spec + Pitch-Black Live MCP Terminal Inset."""
    W, H = 1280, 456
    c = Canvas(W, H, "vibe")
    sheet(c, grid=True, marks=False)

    # Top title-block rule
    c.add(f'<rect x="2" y="2" width="{W-4}" height="44" fill="{PAPER2}"/>')
    c.add(f'<path d="M0 46H{W}" stroke="{BORDER}" stroke-width="1.5"/>')
    c.text(44, 30, "VISUAL STUDIO  ·  MODEL CONTEXT PROTOCOL (MCP)", 14, INK2, 600, "mono")
    c.text(W - 44, 30, "LOCAL-FIRST  ·  BYO API KEYS", 14, INK3, 600, "mono", anchor="end")

    # Left column: identity + pitch
    c.add(f'<rect x="44" y="72" width="66" height="66" rx="2" fill="{APERTURE}"/>')
    c.add(f'<image href="{img_uri(VS_MARK)}" x="50" y="78" width="54" height="54"/>')
    c.text(128, 108, "VibeStudio", 38, INK, 700, "display", track=-16)
    c.text(128, 136, "Visual editor beside your AI coding agent", 19, INK3, 500)

    lines = [
        "Edit a live site like in Figma. Cut video and",
        "audio on a multi-track timeline. When something",
        "looks wrong, draw a red box on it and press",
        "Show my agent.",
    ]
    for i, l in enumerate(lines):
        c.text(44, 198 + i * 35, l, 22, INK2, 500)
    c.text(44, 384, "TypeScript · React · Vite · WebSocket · FFmpeg", 16, INK3, 600, "mono")

    # Vertical split rule
    c.add(f'<path d="M626 46V{H}" stroke="{BORDER}" stroke-width="1.5"/>')

    # Right column: Dark studio wireframe (left) -> Pitch-Black MCP Agent inset (right)
    px, py, pw, ph = 664, 78, 236, 224
    c.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="2" fill="{PAPER2}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.add(f'<path d="M{px} {py+30}H{px+pw}" stroke="{RULE}" stroke-width="1.4"/>')
    for i in range(3):
        c.add(f'<circle cx="{px+18+i*15}" cy="{py+15}" r="4" fill="{BORDER}"/>')
    c.add(f'<rect x="{px+22}" y="{py+54}" width="152" height="15" rx="1" fill="{BORDER}"/>')
    c.add(f'<rect x="{px+22}" y="{py+80}" width="184" height="8" rx="1" fill="{RULE}"/>')
    c.add(f'<rect x="{px+22}" y="{py+98}" width="146" height="8" rx="1" fill="{RULE}"/>')
    c.add(f'<rect x="{px+22}" y="{py+144}" width="114" height="42" rx="2" fill="#182232" stroke="{BORDER}" stroke-width="1.5"/>')
    c.add(f'<rect x="{px+44}" y="{py+161}" width="70" height="8" rx="1" fill="{INK3}"/>')

    # Bold red pen box
    pen_box(c, px + 22, py + 144, px + 136, py + 186, SIGNAL)
    c.add(f'<circle class="p_ring" cx="{px+150}" cy="{py+140}" r="13" fill="none" stroke="{SIGNAL}" stroke-width="2"/>')
    c.add(f'<circle cx="{px+150}" cy="{py+140}" r="13" fill="{SIGNAL}"/>')
    c.text(px + 150, py + 146, "1", 16, "#ffffff", 700, "display", anchor="middle")

    # Animated dashed transfer arrow
    ax = px + pw + 10
    c.add(
        f'<path class="flow" d="M{ax} {py+110}H{ax+36}" stroke="{SIGNAL}" stroke-width="2.4" stroke-dasharray="6 4"/>'
        f'<path d="M{ax+29} {py+102}L{ax+38} {py+110}L{ax+29} {py+118}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    )

    # Pitch-black optical/terminal MCP Agent aperture
    gx, gy, gw, gh = 964, 78, 274, 224
    c.add(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="2" fill="{APERTURE}" stroke="{BORDER}" stroke-width="1.6"/>')
    c.add(f'<circle class="live" cx="{gx+gw-20}" cy="{gy+22}" r="4.5" fill="{TIER_A_DARK}"/>')
    c.text(gx + 18, gy + 28, "MCP agent receives", 16, SPACE_INK, 600, "display")
    c.add(f'<path d="M{gx} {gy+40}H{gx+gw}" stroke="{SPACE_LINE}" stroke-width="1.2"/>')
    rows = [
        ("Screenshot", "red box burned in", SPACE_MUTE, "sans"),
        ("Selector", ".hero .cta", GLINT, "mono"),
        ("Styles", "padding: 12px 20px", SPACE_INK, "mono"),
    ]
    for i, (lab, val, col, f) in enumerate(rows):
        yy = gy + 54 + i * 54
        if i > 0:
            c.add(f'<path d="M{gx+18} {yy-8}H{gx+gw-18}" stroke="{SPACE_LINE}" stroke-width="1"/>')
        c.text(gx + 18, yy + 14, lab, 13, SPACE_DIM, 500)
        c.text(gx + 18, yy + 35, val, 15 if f == "mono" else 16, col, 500, f)

    # Crisp light CTA button + supported clients
    c.add(f'<rect x="{px}" y="{py+ph+28}" width="212" height="50" rx="2" fill="{INK}"/>')
    c.text(px + 106, py + ph + 60, "Show my agent", 20, "#070a0f", 700, "display", anchor="middle")
    c.text(gx, py + ph + 44, "Claude Code · Codex · Cursor", 16, INK, 600)
    c.text(gx, py + ph + 68, "Antigravity · OpenCode · Gemini CLI", 16, INK2, 500)
    c.text(gx, py + ph + 94, "Two-way live WebSocket + MCP", 14, GLINT, 600, "mono")
    c.reg_marks(m=15, sz=4.5, col="#3b4b63")

    css = (
        f".p_ring{{transform-origin:{px+150}px {py+140}px;animation:pr 2.6s infinite}}"
        "@keyframes pr{0%{transform:scale(1);opacity:.85}65%,100%{transform:scale(2.1);opacity:0}}"
        ".flow{animation:flw 1.1s linear infinite}@keyframes flw{to{stroke-dashoffset:-10}}"
        ".live{animation:lv 2s infinite}@keyframes lv{0%,100%{opacity:1}50%{opacity:.35}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.p_ring{opacity:0}}"
    )
    c.save(
        "card-vibestudio.svg",
        css,
        title="VibeStudio",
        desc="A dark COSMONOVA wireframe with a red-pen box around a button, feeding a live screenshot, CSS selector, and styles into an MCP agent.",
    )
