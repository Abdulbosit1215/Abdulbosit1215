"""Builds the profile SVGs. All text is converted to outlines (Plus Jakarta Sans, JetBrains Mono)
so the artwork looks identical on every machine. Run with the tools-venv python."""
import io, base64, random, sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
import uharfbuzz as hb
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")

FONT_FILES = {
    "sans": os.path.join(HERE, "fonts", "PlusJakartaSans.woff2"),
    "mono": os.path.join(HERE, "fonts", "JetBrainsMono.woff2"),
}
BRAND = os.path.join(HERE, "..", "assets", "src", "cosmonova-mark.png")
VS_MARK = os.path.join(HERE, "..", "assets", "src", "vibestudio-mark.svg")

# Palette: taken from the COSMONOVA design system (DESIGN.md)
VOID, PANEL, RAISED, RAISED2 = "#000000", "#0c0f13", "#12161b", "#181d23"
LINE, LINE2 = "#222830", "#323a45"
INK, INK2, INK3, INK4 = "#eceef1", "#b9c0c9", "#838d99", "#5b6571"
GLINT = "#9cc3ff"
REVIEW, TIER_A, DANGER = "#e5a00d", "#3fb96b", "#e5484d"

_cache = {}
def load(font, wght):
    key = (font, wght)
    if key not in _cache:
        tt = TTFont(FONT_FILES[font])
        tt.flavor = None
        tt = instancer.instantiateVariableFont(tt, {"wght": wght}, inplace=False)
        buf = io.BytesIO(); tt.save(buf); data = buf.getvalue()
        tt = TTFont(io.BytesIO(data))
        face = hb.Face(data); hbfont = hb.Font(face)
        _cache[key] = (tt, hbfont, tt["head"].unitsPerEm)
    return _cache[key]


class Canvas:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.defs, self.glyph_ids, self.body = [], set(), []

    def add(self, s): self.body.append(s)

    def _shape(self, txt, font, wght, track):
        tt, hbfont, upem = load(font, wght)
        b = hb.Buffer(); b.add_str(txt); b.guess_segment_properties()
        hb.shape(hbfont, b, {"kern": True, "liga": False})
        gs = tt.getGlyphSet(); out = []; x = 0
        for info, pos in zip(b.glyph_infos, b.glyph_positions):
            name = tt.getGlyphName(info.codepoint)
            gid = f"{font[0]}{wght}_{info.codepoint}"
            if gid not in self.glyph_ids:
                self.glyph_ids.add(gid)
                pen = SVGPathPen(gs, ntos=lambda v: ("%d" % round(v)))
                gs[name].draw(pen); d = pen.getCommands()
                if d: self.defs.append(f'<path id="{gid}" d="{d}"/>')
                else: self.glyph_ids.discard(gid); self.glyph_ids.add(gid + "_e")
            has = (gid in self.glyph_ids) and not (gid + "_e") in self.glyph_ids
            out.append((gid if has else None, x + pos.x_offset))
            x += pos.x_advance + track * upem / 1000
        return out, x, upem

    def width(self, txt, size, wght=500, font="sans", track=0):
        _, x, upem = self._shape(txt, font, wght, track)
        return x * size / upem

    def text(self, x, y, txt, size, fill=INK, wght=500, font="sans", track=0, anchor="start", halo=None):
        glyphs, adv, upem = self._shape(txt, font, wght, track)
        k = size / upem
        if anchor == "end": x -= adv * k
        elif anchor == "middle": x -= adv * k / 2
        uses = "".join(f'<use href="#{g}" x="{ox:.0f}"/>' for g, ox in glyphs if g)
        if halo:
            self.add(f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" fill="{halo}" stroke="{halo}" '
                     f'stroke-width="{7 / k * 0.5:.1f}" stroke-linejoin="round">{uses}</g>')
        self.add(f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" fill="{fill}">{uses}</g>')
        return adv * k

    def runs(self, x, y, parts, size, track=0):
        """parts: list of (text, fill, font, wght). Draws them one after another."""
        for txt, fill, font, wght in parts:
            x += self.text(x, y, txt, size, fill, wght, font, track)
        return x

    def keycap(self, x, y, s, letter, kind):
        if kind == "C":
            self.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.22:.1f}" fill="none" stroke="{INK3}" stroke-width="1.6"/>')
            col = INK3
        else:
            col = TIER_A if kind == "A" else REVIEW
            self.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.22:.1f}" fill="{col}"/>')
            col = "#0c0f13"
        self.text(x + s / 2, y + s * 0.74, letter, s * 0.62, col, 800, "sans", anchor="middle")

    def save(self, name, style="", title="", desc=""):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>'
               f'<defs>{"".join(self.defs)}</defs>{"<style>" + style + "</style>" if style else ""}'
               f'{"".join(self.body)}</svg>')
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(svg)
        print(name, round(len(svg) / 1024), "KB")


def frame(c, rx=16):
    c.add(f'<rect width="{c.w}" height="{c.h}" rx="{rx}" fill="{VOID}"/>')
    c.add(f'<rect x=".75" y=".75" width="{c.w-1.5}" height="{c.h-1.5}" rx="{rx}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')

def hexc(r, g, b):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v))) for v in (r, g, b))

