"""An animated postcard for the profile. All geometry lives in this SVG."""
import random

from svgkit import Canvas, INK

WIDTH, HEIGHT = 1280, 408


def sky(c):
    c.add_def("""
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#050e23"/><stop offset=".38" stop-color="#103363"/>
      <stop offset=".65" stop-color="#386ca2"/><stop offset=".9" stop-color="#ed9d88"/>
    </linearGradient>
    <radialGradient id="dusk" cx=".7" cy=".85" r=".59" gradientTransform="translate(0 -1.7) scale(1 3)">
      <stop stop-color="#ffb87f"/><stop offset=".26" stop-color="#ea8271" stop-opacity=".57"/>
      <stop offset=".68" stop-color="#655285" stop-opacity=".16"/><stop offset="1" stop-color="#11183d" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="shade" cx=".18" cy=".22" r=".61">
      <stop stop-color="#030c21" stop-opacity=".94"/><stop offset="1" stop-color="#030c21" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aura">
      <stop stop-color="#fff7aa"/><stop offset=".4" stop-color="#ffb270" stop-opacity=".77"/>
      <stop offset="1" stop-color="#ff8c5e" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sun" x2="0" y2="1">
      <stop stop-color="#fff8ce"/><stop offset="1" stop-color="#ff9454"/>
    </linearGradient>
    <linearGradient id="arc">
      <stop stop-color="#c6e6ff" stop-opacity="0"/><stop offset=".7" stop-color="#c6e6ff"/>
      <stop offset="1" stop-color="#c6e6ff" stop-opacity=".28"/>
    </linearGradient>
    <path id="spark" d="M0 -9L1.6 -1.6L8 0L1.6 1.6L0 9L-1.6 1.6L-8 0L-1.6 -1.6Z"/>
    """.strip())
    for layer in ("sky", "dusk", "shade"):
        c.add(f'<rect width="{WIDTH}" height="{HEIGHT}" fill="url(#{layer})"/>')

    rng = random.Random(1215)
    for size, count, alpha in [(1, 170, .42), (1.8, 85, .72), (2.7, 22, .94)]:
        stars = []
        for _ in range(count):
            x, y = rng.randrange(WIDTH), rng.randrange(260)
            if not (50 < x < 666 and 66 < y < 238):
                stars.append(f"M{x} {y}h.01")
        c.add(f'<path d="{"".join(stars)}" stroke="#d7f4ff" stroke-width="{size}" '
              f'stroke-linecap="round" opacity="{alpha}"/>')
    for x, y, s in [(82, 52, .62), (516, 45, .54), (705, 90, 1.1), (1184, 52, .7), (1243, 214, .82)]:
        c.add(f'<use href="#spark" transform="translate({x} {y}) scale({s})" fill="#cef5ff"/>')

    c.add("""
    <circle cx="896" cy="320" r="184" fill="url(#aura)"/>
    <circle cx="896" cy="320" r="62" fill="url(#sun)"/>
    <path d="M548 304Q886 68 1300 109" stroke="url(#arc)" stroke-width="1.5" fill="none"/>
    <path d="M550 310Q888 74 1302 115" stroke="url(#arc)" stroke-dasharray="2 9" fill="none"/>
    <path class="meteor" d="M0 0l78 -29" stroke="url(#arc)" stroke-width="2.5" transform="translate(580 70)"/>
    """.strip())


def mountains(c):
    # Each ridge has a shadow face and a broken edge of snow on the sunlit side.
    c.add("""
    <path fill="#55608a" d="M0 273L64 300L92 288L151 315L223 290L235 295L289 276L312 288L350 275
      L389 301L420 295L500 322L559 294L600 298L659 270L689 280L720 265L794 304L822 297
      L871 316L930 310L986 274L998 278L1038 255L1056 256L1120 214L1145 241L1161 238L1197 268
      L1231 244L1241 246L1280 208V408H0Z"/>
    <path fill="#d1b3bb" d="M220 292l69 -16 23 12 38 -13 -25 18 -10 -2 -16 6 -10 -10 -20 3Z
      M622 293L659 270L689 280L720 265L739 276L720 273L701 289L707 278L682 290L659 278Z
      M946 302L986 274L998 278L1038 255L1056 256L1120 214L1095 248L1099 237L1065 269L1073 253
      L1049 265L1040 263L1018 283L1022 274L991 288L988 283Z
      M1121 256L1145 241L1161 238L1170 246L1150 246L1148 254L1140 252Z
      M1183 279L1231 244L1241 246L1280 208V229L1258 244L1260 237L1239 258L1234 251Z"/>
    <path fill="#374c76" d="M0 258L44 273L60 269L147 314L188 304L239 323L285 314L307 299L333 306L359 292L409 317
      L490 293L530 304L598 271L647 301L671 295L699 307L763 291L817 322L853 325L887 337
      L964 310L982 311L1040 275L1073 291L1109 265L1122 270L1141 258L1187 286L1213 279L1280 248V408H0Z"/>
    <path fill="#1f3760" d="M0 294L36 300L97 287L168 323L282 332L388 311L466 324L546 307L609 315L681 304
      L719 323L761 314L844 337L947 330L1010 316L1060 294L1089 302L1190 276L1231 288L1280 276V408H0Z"/>
    """.strip())


def skyline(c):
    rng = random.Random(41)
    # Merge hundreds of windows into three paths instead of individual elements.
    for base, limit, fill in [(360, 36, "#182d50"), (385, 54, "#0e2041"), (415, 44, "#060f23")]:
        blocks, windows = [], [[], [], []]
        x = -3
        while x < WIDTH:
            w, y = rng.randint(12, 43), base - rng.randint(9, limit)
            blocks.append(f"M{x} {base}V{y}h{w}V{base}Z")
            if rng.random() < .36:
                blocks.append(f"M{x+4} {y}v-4h6v4Z")
            for row in range(y + 6, base - 1, 7):
                for col in range(x + 4, x + w - 4, 7):
                    if rng.random() < .35:
                        windows[rng.choice([0, 1, 1, 2])].append(f"M{col} {row}h3")
            x += w
        c.add(f'<path fill="{fill}" d="{"".join(blocks)}"/>')
        for color, lights in zip(("#ffc07c", "#5586bc", "#99c9ee"), windows):
            c.add(f'<path d="{"".join(lights)}" stroke="{color}" stroke-width="2"/>')
        if base == 360:
            landmarks(c)


def landmarks(c):
    c.add_def("""
    <linearGradient id="glass" x2="1" y2=".15">
      <stop stop-color="#132d56"/><stop offset=".76" stop-color="#365785"/>
      <stop offset=".78" stop-color="#ef9c6a"/><stop offset="1" stop-color="#a3656b"/>
    </linearGradient>
    <pattern id="floors" width="7" height="6" patternUnits="userSpaceOnUse">
      <path d="M0 0H7M0 0V6" stroke="#102344" stroke-width="2"/>
    </pattern>
    """.strip())
    for x, y, w in [(415, 284, 39), (463, 255, 45), (518, 307, 29), (1102, 312, 32), (1141, 287, 41)]:
        d = f"M{x} 373V{y+9}l{w} -9V373Z"
        c.add(f'<path d="{d}" fill="url(#glass)"/><path d="{d}" fill="url(#floors)"/>'
              f'<path d="M{x} {y+9}l{w} -9" stroke="#ffd6a6" stroke-width="2"/>')
    # Tashkent TV Tower: splayed supports, observation deck and striped antenna.
    c.add("""
    <g transform="translate(763 0)">
      <path fill="#0b1934" d="M-56 376L-6 254H6L56 376H42L7 276L11 376H-11L-7 276L-42 376Z"/>
      <path d="M-36 343L-5 262M0 264V372M6 263L44 363" stroke="#ee956b" stroke-width="2.5"/>
      <path d="M-5 256L-2 188H2L5 256Z" fill="#0a1932" stroke="#152446" stroke-width="2"/>
      <path d="M0 192V141" stroke="#132344" stroke-width="3"/>
      <path d="M0 192V141" stroke="#ffb494" stroke-width="3" stroke-dasharray="7 8"/>
      <path d="M0 197V239" stroke="#f7c5a0" stroke-width="2" stroke-dasharray="2 6"/>
      <path d="M-10 213H10L6 221H-6ZM-18 237H18L14 247H-14ZM-23 249H23L17 264H-17Z" fill="#081634"/>
      <path d="M-10 214H10M-15 242H15M-21 253H21M-17 263H17" stroke="#ffce8d" stroke-width="2.5"/>
      <path d="M-20 258H20M0 279V351" stroke="#8dd8ff" stroke-width="3" stroke-dasharray="3 3"/>
      <circle class="beacon" cy="141" r="12" fill="#ff8561" opacity=".23"/>
      <circle cy="141" r="3.8" fill="#ffb080"/>
    </g>
    <path d="M138 371V328H151Q151 303 181 291Q211 303 211 328H224V371Z" fill="#0f2440"/>
    <path d="M151 328Q151 303 181 291Q211 303 211 328Z" fill="#216293"/>
    <path d="M181 291Q199 308 199 328M181 291Q159 308 159 328M181 291V278M145 329H217" fill="none" stroke="#88bde4" stroke-width="2"/>
    <path d="M154 340H208" stroke="#ffba73" stroke-width="10" stroke-dasharray="5 7"/>
    """.strip())
    for x in (122, 240):
        c.add(f'<g transform="translate({x} 275)"><path fill="#0d1e39" d="M-6 95L-4 28L-8 19H-4L0 0L4 19H8L4 28L6 95Z"/>'
              '<path d="M-7 21H7M-4 26H4" stroke="#ffbd7d" stroke-width="2"/></g>')

def satellite(c):
    c.add_def("""
    <linearGradient id="cells" x2=".2" y2="1">
      <stop stop-color="#1c65a8"/><stop offset=".52" stop-color="#174586"/><stop offset="1" stop-color="#10204f"/>
    </linearGradient>
    <linearGradient id="foil" x2="1" y2=".5">
      <stop stop-color="#fff3c0"/><stop offset=".3" stop-color="#ee9933"/>
      <stop offset=".66" stop-color="#fdc457"/><stop offset="1" stop-color="#c16221"/>
    </linearGradient>
    <linearGradient id="shine">
      <stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".48"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="wingClip"><rect width="126" height="64"/></clipPath>
    <g id="wing" stroke-linejoin="round">
      <rect x="-17" y="24" width="24" height="12" fill="#7894b6" stroke="#ebf4ff" stroke-width="2"/>
      <rect y="4" width="126" height="64" fill="#081637" stroke="#092042" stroke-width="4"/>
      <rect width="126" height="64" fill="url(#cells)" stroke="#c9e5ff" stroke-width="3"/>
      <path d="M0 16H126M0 32H126M0 48H126M21 0V64M42 0V64M84 0V64M105 0V64" stroke="#91c3ff" stroke-width="1.4"/>
      <path d="M63 0V64" stroke="#deefff" stroke-width="4"/>
      <g clip-path="url(#wingClip)">
        <path class="shine" d="M-62 0H-2L-32 64H-92Z" fill="url(#shine)"/>
      </g>
    </g>
    """.strip())
    c.add("""
    <path d="M966 160L763 141" stroke="#ffe2ac" stroke-width="1.6" stroke-dasharray="4 8" opacity=".8"/>
    <path class="packet" d="M966 160L763 141" stroke="#ffefad" stroke-width="4" stroke-linecap="round"
      stroke-dasharray="16 260" stroke-dashoffset="18"/>
    <g transform="translate(1031 117) rotate(17)">
      <g class="craft">
        <use href="#wing" transform="translate(-51 -36) scale(-1 1) skewX(-12)"/>
        <use href="#wing" transform="translate(51 -36) skewX(-12)"/>
        <path d="M-12 -42L-25 -81M11 -40L34 -80M-15 -34L-55 -60M15 -34L52 -58"
          stroke="#c8e7ff" stroke-width="2.5" fill="none"/>
        <path d="M-46 -34L-24 -55H43L21 -34Z" fill="#dae9ff" stroke="#0c203e" stroke-width="2"/>
        <path d="M-39 -37L-24 -50H31L16 -37Z" fill="#314467"/>
        <path d="M-45 -32H22V39H-45Z" fill="url(#foil)" stroke="#ffecc5" stroke-width="3"/>
        <path d="M-45 -32L-14 -11L21 -32L-12 12L21 39L-21 24L-45 39L-22 -1Z" fill="#94421e" opacity=".36"/>
        <path d="M-40 -26H17V33H-40ZM-40 2H17M-12 -26V34" fill="none" stroke="#754629" stroke-width="2.2"/>
        <path d="M21 -34L43 -55V16L21 39Z" fill="#253554" stroke="#c2d3e1" stroke-width="2.8"/>
        <path d="M24 -20L41 -36M24 -3L41 -19M24 14L41 -2" stroke="#91b2d8" stroke-width="2.3"/>
        <path d="M-42 40H19L11 47H-37Z" fill="#142341"/>
        <path d="M-31 38H6V55H-31Z" fill="#324865" stroke="#dde8ed" stroke-width="2"/>
        <rect x="-36" y="51" width="46" height="7" fill="#0d1b36" stroke="#a1bcdc" stroke-width="2"/>
        <circle cx="-19" cy="5" r="23" fill="#0d1c36" stroke="#ffefcb" stroke-width="3"/>
        <circle cx="-19" cy="5" r="16" fill="#183b60" stroke="#7188a5" stroke-width="2.5"/>
        <circle cx="-19" cy="5" r="11" fill="#051225"/>
        <circle cx="-23" cy="1" r="5" fill="#9adfff"/>
        <path d="M-10 6Q-11 13 -18 14" fill="none" stroke="#4ca5ef" stroke-width="2.5"/>
        <use href="#spark" fill="#fffbe1" transform="translate(43 -55) scale(1.35)"/>
      </g>
    </g>
    """.strip())


MOTION = """
@media (prefers-reduced-motion:no-preference) {
  .craft {animation:drift 9s ease-in-out infinite;transform-origin:0 0}
  .packet {animation:radio 4.5s linear infinite}
  .beacon {animation:receive 4.5s ease-out infinite;transform-origin:0 141px}
  .shine {animation:glint 9s linear infinite}
  .meteor {animation:streak 12s ease-out infinite}
}
@keyframes drift {50%{transform:translate(4px,-6px) rotate(-2deg)}}
@keyframes radio {0%{stroke-dashoffset:18}38%,100%{stroke-dashoffset:-210}}
@keyframes receive {0%,34%{opacity:0;transform:scale(.5)}36%{opacity:.8}60%,100%{opacity:0;transform:scale(2.8)}}
@keyframes glint {0%,63%{transform:translateX(0)}83%,100%{transform:translateX(225px)}}
@keyframes streak {
  0%,72%{opacity:0;transform:translate(685px,0)}
  74%{opacity:.68}
  80%,100%{opacity:0;transform:translate(420px,98px)}
}
"""


def tashkent():
    c = Canvas(WIDTH, HEIGHT, "tashkent")
    sky(c)
    mountains(c)
    skyline(c)
    satellite(c)
    c.text(60, 172, "Abdulbosit", 128, INK, 700, "display", track=-34)
    c.add('<g transform="translate(79 220)" stroke="#ffbd7a" stroke-width="3" fill="none">'
          '<circle r="12"/><path d="M-18 0H-8M8 0H18M0 -18V-8M0 8V18"/></g>')
    c.text(112, 229, "TASHKENT, UZBEKISTAN", 26, "#dbedff", 600, "mono", track=74)
    c.save(
        "tashkent.svg", MOTION, "Abdulbosit · Tashkent, Uzbekistan",
        "An imagined CubeSat sends a signal to the Tashkent TV Tower at sunset.",
    )
