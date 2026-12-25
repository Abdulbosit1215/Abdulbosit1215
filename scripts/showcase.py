"""Script-free illustrations for the satellite quiz, the video project and the launch game."""
import base64
from pathlib import Path
import random

from svgkit import Canvas, INK, INK2, OUT, sheet


def targets(sites):
    """Preserve the original pixels and change outlines in all three 2025 images."""
    c = Canvas(1024, 400, "targets")
    sheet(c, marks=False)
    for n, site in enumerate(sites):
        x = 20 + n * 334
        crop = Path(OUT) / "src" / "sites" / f"{site}-2025.jpg"
        data = base64.b64encode(crop.read_bytes()).decode("ascii")
        c.add(f'<g transform="translate({x} 20)">'
              f'<image href="data:image/jpeg;base64,{data}" width="316" height="316"/>'
              '<path d="M0 22V0H22M294 0H316V22M316 294V316H294M22 316H0V294" '
              'fill="none" stroke="#fbf9ee" stroke-width="4"/>')
        c.text(1, 363, "ABC"[n], 40, INK, 700, "display")
        c.add('<path d="M48 350H140" stroke="#536681" stroke-width="2" stroke-dasharray="2 7"/>')
        c.text(316, 361, site, 30, INK2, 600, "mono", anchor="end")
        c.add('</g>')
    c.save("spot-the-stadium.svg", title="Can you spot the stadium?",
           desc="Three sites in New Tashkent. A has dark roofs, B has a green field inside a white oval, "
                "and C is a city block. Contains modified Copernicus Sentinel data (2025).")


def layers(compact=False):
    """Reuse each layer in the composite, keeping the letters vector-sharp throughout."""
    c = Canvas(794, 690, "layers") if compact else Canvas(1200, 312, "layers")
    sheet(c, marks=False)
    c.add_def("""
    <clipPath id="frame"><rect width="346" height="204"/></clipPath>
    <pattern id="alpha" width="32" height="32" patternUnits="userSpaceOnUse">
      <rect width="32" height="32" fill="#18253a"/>
      <path d="M0 0h16v16H0zM16 16h16v16H16z" fill="#23334a"/>
    </pattern>
    <linearGradient id="sky" x2=".2" y2="1">
      <stop stop-color="#040b23"/><stop offset=".45" stop-color="#2c326f"/>
      <stop offset=".72" stop-color="#ae567d"/><stop offset="1" stop-color="#ffd68e"/>
    </linearGradient>
    <radialGradient id="sun">
      <stop stop-color="#fffbdc"/><stop offset=".29" stop-color="#ffcf6c"/>
      <stop offset="1" stop-color="#fa7674" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ice" x2=".9" y2=".6">
      <stop stop-color="#f4c0a6"/><stop offset="1" stop-color="#9477ad"/>
    </linearGradient>""")
    rng = random.Random(60)
    stars = "".join(f"M{rng.randrange(346)} {rng.randrange(90)}h.1" for _ in range(88))
    c.add_def(f"""
    <g id="land">
      <rect width="346" height="204" fill="url(#sky)"/>
      <path d="{stars}" stroke="#f0f9ff" stroke-width="1.7" stroke-linecap="round" opacity=".7"/>
      <circle cx="251" cy="156" r="79" fill="url(#sun)"/>
      <circle cx="251" cy="156" r="31" fill="#fff5c4"/>
      <path d="M-24 132L8 100L22 113L31 109L60 134L80 129L116 158L149 139L157 142L182 119L222 154
               L267 166L309 114L317 118L355 80V210H-24Z" fill="#534375"/>
      <path d="M0 108L8 100L22 113L31 109L60 134L39 125L35 130L29 119L22 121L9 107L0 116Z
               M159 141L182 119L222 154L196 142L199 152L179 127L178 136L173 132Z
               M267 166L309 114L317 118L355 80L331 125L328 116L298 145L307 125Z" fill="url(#ice)"/>
      <path d="M0 137L51 150L77 141L128 168L201 156L230 169L287 146L314 147L346 120V211H0Z" fill="#302e5d"/>
      <path d="M0 170H346V204H0Z" fill="#715785"/>
      <path d="M225 171H269L239 174H262L229 176H252L204 179H268" fill="none" stroke="#ee977d" stroke-width="2"/>
      <path class="ridge" d="M-32 124L-3 125L32 146L44 145L94 166L130 174L155 184L188 188L240 181
               L273 168L294 165L335 149L392 136V210H-32Z" fill="#101832"/>
      <path class="pass" d="M-24 36L39 12" fill="none" stroke="#ffe5ae" stroke-width="2"/>
    </g>""")
    c.add('<defs><g id="type"><g class="title">')
    c.text(174, 115, "ORBIT", 66, "#ffffff", 700, "display", track=80, anchor="middle",
           halo="#16203b")
    c.add('</g></g></defs>')
    for i, label in enumerate(("SVG motion", "Type at 60 fps", "Final frame")):
        x = 21 + i * 406
        transform = f"translate({x} 21)"
        cx, baseline = x + 173, 278
        if compact and i == 2:
            transform = "translate(146.15 315) scale(1.45)"
            cx, baseline = 397, 662
        c.add(f'<g transform="{transform}"><g clip-path="url(#frame)">')
        if i == 1:
            c.add('<rect width="346" height="204" fill="url(#alpha)"/>')
        else:
            c.add('<use href="#land"/>')
        if i > 0:
            c.add('<use href="#type"/>')
        c.add('</g><rect width="346" height="204" fill="none" stroke="#455774" stroke-width="2"/></g>')
        c.text(cx, baseline, label, 33, INK, 700, "display", track=-14, anchor="middle")
    operators = "M381 123H413M397 107V139" + ("" if compact else "M788 116H818M788 130H818")
    c.add(f'<path d="{operators}" '
          'stroke="#ffc172" stroke-width="6" stroke-linecap="round"/>')
    css = """
    @media (prefers-reduced-motion:no-preference) {
      .ridge {animation:pan 10s ease-in-out infinite}
      .title {animation:move 10s ease-in-out infinite}
      .pass {animation:pass 10s ease-out infinite}
    }
    @keyframes pan {0%,100%{transform:translateX(-24px)}50%{transform:translateX(26px)}}
    @keyframes move {0%,100%{transform:translateY(10px)}50%{transform:translateY(-22px)}}
    @keyframes pass {
      0%,20%{opacity:0;transform:translate(306px,-20px)}
      24%{opacity:.88}
      32%,100%{opacity:0;transform:translate(25px,88px)}
    }
    @media (prefers-reduced-motion:reduce) {.pass{opacity:0}}
    """
    c.save("layers-compact.svg" if compact else "layers.svg", css, "Two layers, one frame",
           "Illustration of the workflow. The same landscape and independent title combine in the final frame.")


def patch():
    """A keepsake for anyone who completes the simulated flight."""
    c = Canvas(512, 512, "patch")
    c.add_def("""
    <clipPath id="port"><circle cx="256" cy="256" r="164"/></clipPath>
    <path id="star" d="M0 -17L4 -4L15 0L4 4L0 17L-4 4L-15 0L-4 -4Z"/>
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#101c46"/><stop offset=".4" stop-color="#205597"/>
      <stop offset=".69" stop-color="#56bacc"/><stop offset="1" stop-color="#ffcf72"/>
    </linearGradient>
    """)
    c.add("""
    <g transform="translate(256 256)" stroke="#ffc26d">
      <circle r="246" fill="#081b38" stroke-width="10"/>
      <circle r="245" fill="none" stroke="#a85527" stroke-width="10" stroke-dasharray="1.6 4" opacity=".75"/>
      <circle r="231" fill="none" stroke-width="2" stroke-dasharray="5 5"/>
      <circle r="170" fill="none" stroke-width="4"/>
    </g>
    <g clip-path="url(#port)">
      <rect x="88" y="88" width="336" height="336" fill="url(#sky)"/>
      <circle cx="268" cy="321" r="90" fill="#ffd079"/>
      <path d="M146 280H391M107 297H395M120 312H388" stroke="#f78350" stroke-width="7"/>
      <path d="M54 328L142 269L198 301L226 292L243 306L298 273L321 283L388 251L452 312V423H54Z" fill="#285082"/>
      <path d="M279 286L298 273L321 283L382 254L354 286L355 278L325 292L299 282Z" fill="#ffd896"/>
      <path d="M93 315L219 344L297 319L372 295L449 309V436H93Z" fill="#12325a"/>
      <path d="M342 421Q401 332 315 192Q362 351 268 421Z" fill="#fa7650"/>
      <path d="M315 192Q383 328 306 424H277Q365 326 315 192Z" fill="#ffd688"/>
      <g transform="translate(302 170) rotate(-31)">
        <path d="M-7 27L0 69L7 27Z" fill="#fff4bd"/>
        <path d="M-9 28V-8Q-9 -28 0 -41Q9 -28 9 -8V28Z" fill="#fff5dd"/>
        <path d="M-9 3L-22 29L-9 22M9 3L22 29L9 22" fill="#fa7650"/>
        <circle cy="-9" r="5" fill="#15325c"/>
      </g>
      <path d="M119 399L149 350L171 358L189 342L260 364L276 349L310 368L291 432H151Z" fill="#081b38"/>
      <path d="M207 201L214 303L253 396H235L216 339V398H198V339L179 398H161L200 303Z" fill="#081b38"/>
      <path d="M207 200V250" stroke="#081b38" stroke-width="5"/>
      <path d="M196 241H218L215 255H199ZM183 274H231L224 291H190Z" fill="#081b38"/>
      <path d="M188 279H226M198 247H216" stroke="#ffd88d" stroke-width="4" stroke-dasharray="4 3"/>
      <circle cx="207" cy="201" r="5" fill="#ff8059"/>
      <g fill="#fff3d9">
        <use href="#star" transform="translate(173 183) scale(.56)"/>
        <use href="#star" transform="translate(231 147) scale(.82)"/>
        <use href="#star" transform="translate(145 232) scale(.35)"/>
        <use href="#star" transform="translate(352 209) scale(.43)"/>
        <use href="#star" transform="translate(255 211) scale(.31)"/>
      </g>
    </g>
    <use href="#star" transform="translate(56 256) scale(1.14)" fill="#ffbb67"/>
    <use href="#star" transform="translate(456 256) scale(1.14)" fill="#ffbb67"/>
    """)
    for name, step, radius in (("FIRST LIGHT", 9.3, -200), ("TASHKENT", -10.8, 200)):
        for i, ch in enumerate(name):
            angle = step * (i - (len(name) - 1) / 2)
            c.add(f'<g transform="translate(256 256) rotate({angle:.2f}) translate(0 {radius})">')
            c.text(0, 13, ch, 36, "#fff1d2", 700, "display", anchor="middle")
            c.add("</g>")
    c.save("first-light.svg", title="First light · Tashkent",
           desc="A souvenir patch from the simulated mission. A rocket arcs above the Tashkent TV tower at sunrise.")


def demo_previews():
    """Three small GitHub links that preview the controls on the portfolio."""
    def frame(name):
        c = Canvas(400, 224, name)
        c.add('<rect width="400" height="224" rx="18" fill="#0c192c"/>')
        return c

    def finish(c, name, caption, title, desc, css):
        c.add('<path fill="#11243e" d="M0 161H400V206Q400 224 382 224H18Q0 224 0 206Z"/>')
        c.text(20, 204, caption, 32, "#f4f8ff", 650, "display")
        c.add('<path d="M349 205l24 -24m-22 0h22v22" fill="none" stroke="#ffc17a" '
              'stroke-linecap="round" stroke-linejoin="round" stroke-width="4"/>')
        c.save("demo-" + name + ".svg",
               css + '@media(prefers-reduced-motion:reduce){*{animation:none!important}}',
               title, desc)

    c = frame("pin")
    c.add('<path stroke="#293e58" d="' +
          ''.join(f'M{x} 0v161' for x in range(8, 400, 24)) +
          ''.join(f'M0 {y}h400' for y in range(8, 161, 24)) + '"/>'
          '<rect x="79" y="40" width="242" height="86" rx="20" fill="none" stroke="#ff707c" stroke-width="3"/>'
          '<rect class="fill" x="87" y="48" width="226" height="70" rx="14" fill="#9cc3ff"/>')
    c.text(198, 96, "Launch", 37, "#0a1931", 700, "display", anchor="middle")
    c.add('<circle cx="318" cy="42" r="22" fill="#c7324b"/>')
    c.text(318, 51, "1", 26, "#fff", 700, "mono", anchor="middle")
    c.add('<path d="M272 102l4 44 12-13 8 14 9-5-8-14 17-2Z" fill="#fff" stroke="#0b172c" stroke-width="3"/>')
    finish(c, "pin", "Pin a change", "Try a feedback pin", "A feedback pin turns a blue Launch button amber.",
           ".fill{animation:color 6s infinite}@keyframes color{0%,30%,100%{fill:#9cc3ff}45%,86%{fill:#ffc17a}}")

    c = frame("compare")
    for i, year in enumerate((2023, 2025)):
        content = (Path(OUT) / "src" / "sites" / f"CHG-0009-{year}.jpg").read_bytes()
        image = base64.b64encode(content).decode("ascii")
        c.add(f'<svg x="{i*200}" y="0" width="200" height="161" viewBox="{i*150} 90 150 121">'
              f'<image href="data:image/jpeg;base64,{image}" width="300" height="300"/></svg>')
    c.add('<path d="M200 0V161" stroke="white" stroke-width="4"/>'
          '<circle class="handle" cx="200" cy="81" r="25" fill="#fff"/>'
          '<path d="M195 73l-8 8 8 8m10-16 8 8-8 8" fill="none" stroke-width="4" stroke="#10213b"/>')
    finish(c, "compare", "Compare years", "Compare years in COSMONOVA",
           "The divider between August 2023 and August 2025. Contains modified Copernicus Sentinel data.",
           ".handle{animation:pulse 4s infinite}@keyframes pulse{0%,100%{r:25px}50%{r:28px}}")

    c = frame("type")
    c.add('<circle cx="314" cy="59" r="39" fill="#ffc17a"/>'
          '<path d="M0 90L64 57 135 116 196 74 266 108 353 67 400 97V161H0Z" fill="#765f92"/>'
          '<path d="M0 115L53 100 143 135 203 102 268 131 350 115 400 89V161H0Z" fill="#433c73"/>')
    c.add('<g class="letters">')
    c.text(200, 111, "ORBIT", 81, "#ffffff", 700, "display", anchor="middle")
    c.add('</g><circle cx="284" cy="85" r="47" fill="none" stroke="#ffc17a" stroke-width="6"/>'
          '<path d="M318 119L348 147" stroke="#ffc17a" stroke-linecap="round" stroke-width="12"/>')
    finish(c, "type", "Inspect type", "Inspect rendered type", "Illustration of an independent moving type layer.",
           ".letters{animation:drift 6s infinite ease-in-out}@keyframes drift{0%,100%{transform:translateX(-8px)}50%{transform:translateX(8px)}}")
