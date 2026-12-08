"""Builds the profile SVGs. All text is converted to outlines (Plus Jakarta Sans, JetBrains Mono)
so the artwork looks identical on every machine.

Elevated COSMONOVA Obsidian surface system with WCAG-AA contrast and subtle aerospace framing.
"""
import io
import base64
import random
import sys
import os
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

# Elevated COSMONOVA Obsidian Palette (crisp WCAG-AA contrast on dark surfaces)
VOID, PANEL, RAISED, RAISED2 = "#070a0f", "#0d121a", "#131923", "#1a2230"
LINE, LINE2 = "#232d3b", "#364458"
INK, INK2, INK3, INK4 = "#f2f5f9", "#cbd5e1", "#94a3b8", "#74849a"
GLINT = "#9cc3ff"
REVIEW, TIER_A, DANGER = "#f0ad1c", "#3fb96b", "#ef5350"

_cache = {}


def load(font, wght):
    key = (font, wght)
    if key not in _cache:
        tt = TTFont(FONT_FILES[font])
        tt.flavor = None
        tt = instancer.instantiateVariableFont(tt, {"wght": wght}, inplace=False)
        buf = io.BytesIO()
        tt.save(buf)
        data = buf.getvalue()
        tt = TTFont(io.BytesIO(data))
        face = hb.Face(data)
        hbfont = hb.Font(face)
        _cache[key] = (tt, hbfont, tt["head"].unitsPerEm)
    return _cache[key]


class Canvas:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.defs, self.glyph_ids, self.body = [], set(), []

    def add(self, s):
        self.body.append(s)

    def add_def(self, s):
        self.defs.append(s)

    def _shape(self, txt, font, wght, track):
        tt, hbfont, upem = load(font, wght)
        b = hb.Buffer()
        b.add_str(txt)
        b.guess_segment_properties()
        hb.shape(hbfont, b, {"kern": True, "liga": False})
        gs = tt.getGlyphSet()
        out = []
        x = 0
        for info, pos in zip(b.glyph_infos, b.glyph_positions):
            name = tt.getGlyphName(info.codepoint)
            gid = f"{font[0]}{wght}_{info.codepoint}"
            if gid not in self.glyph_ids:
                self.glyph_ids.add(gid)
                pen = SVGPathPen(gs, ntos=lambda v: ("%d" % round(v)))
                gs[name].draw(pen)
                d = pen.getCommands()
                if d:
                    self.defs.append(f'<path id="{gid}" d="{d}"/>')
                else:
                    self.glyph_ids.discard(gid)
                    self.glyph_ids.add(gid + "_e")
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
        if anchor == "end":
            x -= adv * k
        elif anchor == "middle":
            x -= adv * k / 2
        uses = "".join(f'<use href="#{g}" x="{ox:.0f}"/>' for g, ox in glyphs if g)
        if halo:
            self.add(
                f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" fill="{halo}" stroke="{halo}" '
                f'stroke-width="{8.5 / k * 0.5:.1f}" stroke-linejoin="round">{uses}</g>'
            )
        self.add(f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" fill="{fill}">{uses}</g>')
        return adv * k

    def runs(self, x, y, parts, size, track=0):
        for txt, fill, font, wght in parts:
            x += self.text(x, y, txt, size, fill, wght, font, track)
        return x

    def pill(self, x, y, txt, col, bg="#111824", size=14, font="mono", anchor="start"):
        tw = self.width(txt, size, 600, font)
        pad_x, h = 12, size + 12
        pw = tw + pad_x * 2
        px = x if anchor == "start" else (x - pw if anchor == "end" else x - pw / 2)
        py = y - h + 6
        self.add(
            f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{h:.1f}" rx="{h/2:.1f}" '
            f'fill="{bg}" stroke="{col}" stroke-opacity=".45" stroke-width="1.2"/>'
        )
        self.text(px + pw / 2, py + h * 0.70, txt, size, col, 600, font, anchor="middle")
        return pw

    def keycap(self, x, y, s, letter, kind):
        if kind == "C":
            self.add(
                f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.24:.1f}" fill="{RAISED}" stroke="{INK3}" stroke-width="1.6"/>'
            )
            col = INK2
        else:
            col = TIER_A if kind == "A" else REVIEW
            self.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{s*0.24:.1f}" fill="{col}"/>')
            col = "#070a0f"
        self.text(x + s / 2, y + s * 0.74, letter, s * 0.62, col, 800, "sans", anchor="middle")

    def save(self, name, style="", title="", desc=""):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<defs>{"".join(self.defs)}</defs>{"<style>" + style + "</style>" if style else ""}'
            f'{"".join(self.body)}</svg>'
        )
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print(name, round(len(svg) / 1024), "KB")


def frame(c, rx=16, grid=False, accent=GLINT):
    """Unified refined obsidian panel with subtle top specular rim & optional engineering dot-grid."""
    c.add_def(
        '<linearGradient id="bg_plate" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#070a10"/>'
        '<stop offset="55%" stop-color="#0b1018"/>'
        '<stop offset="100%" stop-color="#0e1520"/>'
        "</linearGradient>"
    )
    c.add_def(
        f'<linearGradient id="rim_top" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{accent}" stop-opacity="0"/>'
        f'<stop offset="50%" stop-color="{accent}" stop-opacity=".28"/>'
        f'<stop offset="100%" stop-color="{accent}" stop-opacity="0"/>'
        "</linearGradient>"
    )
    c.add_def(f'<clipPath id="outer_clip"><rect width="{c.w}" height="{c.h}" rx="{rx}"/></clipPath>')
    c.add(f'<g clip-path="url(#outer_clip)">')
    c.add(f'<rect width="{c.w}" height="{c.h}" fill="url(#bg_plate)"/>')
    if grid:
        c.add_def(
            '<pattern id="dot_grid" width="28" height="28" patternUnits="userSpaceOnUse">'
            '<circle cx="14" cy="14" r="1" fill="#273447" fill-opacity=".55"/>'
            "</pattern>"
        )
        c.add(f'<rect width="{c.w}" height="{c.h}" fill="url(#dot_grid)"/>')
    c.add(f'<rect x="{rx}" y="0.5" width="{c.w - 2*rx}" height="1.5" fill="url(#rim_top)"/>')
    c.add("</g>")
    c.add(f'<rect x=".75" y=".75" width="{c.w-1.5}" height="{c.h-1.5}" rx="{rx}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')


def hexc(r, g, b):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v))) for v in (r, g, b))
