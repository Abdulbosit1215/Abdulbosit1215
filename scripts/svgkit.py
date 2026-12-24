"""Builds the profile SVGs in the Dark COSMONOVA Architectural Flight Folio system.

Combines Abdulbosit's signature dark COSMONOVA obsidian palette with Space Grotesk display
typography, sharp 3px engineering title-blocks, corner registration marks, and pitch-black
optical aperture cutouts (zero rounded SaaS card stacks, zero eyebrows above headings).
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
    "display": os.path.join(HERE, "fonts", "SpaceGrotesk.woff2"),
    "sans": os.path.join(HERE, "fonts", "PlusJakartaSans.woff2"),
    "mono": os.path.join(HERE, "fonts", "JetBrainsMono.woff2"),
}
BRAND = os.path.join(HERE, "..", "assets", "src", "cosmonova-mark.png")
VS_MARK = os.path.join(HERE, "..", "assets", "src", "vibestudio-mark.svg")

# Dark COSMONOVA Architectural Palette (WCAG-AA verified)
PAPER, PAPER2, RULE, BORDER = "#0b0f15", "#111722", "#222c3c", "#324054"
INK, INK2, INK3 = "#f1f5f9", "#bfd0e2", "#8395ab"

# Pitch-black optical aperture interior tokens (radar / space / Sentinel-2 / CAD)
APERTURE, SPACE_PANEL, SPACE_LINE, SPACE_LINE2 = "#020306", "#090d14", "#1d2635", "#324054"
SPACE_INK, SPACE_MUTE, SPACE_DIM = "#f3f6fa", "#b9c5d4", "#8395ab"

# COSMONOVA Signal Palette
SIGNAL = "#ef4d4d"        # VibeStudio pen / alert red
COBALT = "#9cc3ff"        # COSMONOVA orbital glint blue
EMERALD = "#3fb96b"       # Tier A / live nominal green
TIER_A_DARK = "#3fb96b"
AMBER = "#f0ad1c"         # Launch flame / hardware / dimensions amber
AMBER_DARK = "#f0ad1c"
GLINT = "#9cc3ff"

_cache = {}


def load(font, wght):
    key = (font, wght)
    if key not in _cache:
        tt = TTFont(FONT_FILES[font])
        tt.flavor = None
        w = min(wght, 700) if font == "display" else wght
        tt = instancer.instantiateVariableFont(tt, {"wght": w}, inplace=False)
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

    def tag(self, x, y, txt, fg=INK, border=BORDER, bg="#0d131d", size=13, font="mono", anchor="start"):
        tw = self.width(txt, size, 600, font)
        pad_x, h = 10, size + 11
        pw = tw + pad_x * 2
        px = x if anchor == "start" else (x - pw if anchor == "end" else x - pw / 2)
        py = y - h + 5
        self.add(
            f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{h:.1f}" rx="2" '
            f'fill="{bg}" stroke="{border}" stroke-opacity=".75" stroke-width="1.2"/>'
        )
        self.text(px + pw / 2, py + h * 0.72, txt, size, fg, 600, font, anchor="middle")
        return pw

    def keycap(self, x, y, s, letter, kind):
        if kind == "C":
            self.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="{PAPER2}" stroke="{INK3}" stroke-width="1.5"/>')
            col = INK2
        else:
            col = EMERALD if kind == "A" else AMBER
            self.add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="2" fill="{col}"/>')
            col = "#06080c"
        self.text(x + s / 2, y + s * 0.74, letter, s * 0.62, col, 700, "display", anchor="middle")

    def reg_marks(self, m=15, sz=4.5, col="#3b4b63"):
        pts = [(m, m), (self.w - m, m), (m, self.h - m), (self.w - m, self.h - m)]
        d = "".join(f"M{x-sz} {y}H{x+sz}M{x} {y-sz}V{y+sz}" for x, y in pts)
        self.add(f'<path d="{d}" stroke="{col}" stroke-width="1.1"/>')

    def save(self, name, style="", title="", desc=""):
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>'
            f'<defs>{"".join(self.defs)}</defs>{"<style>" + style + "</style>" if style else ""}'
            f'{"".join(self.body)}</svg>'
        )
        # build.py hashes the on-disk SVG for the README URL. Match Git's line endings.
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
        print(name, round(len(svg) / 1024), "KB")


def sheet(c, rx=3, grid=False, marks=True):
    """Dark COSMONOVA architectural drafting plate — sharp 3px frame, fine technical grid, zero rounded SaaS fluff."""
    c.add_def(f'<clipPath id="sheet_clip"><rect width="{c.w}" height="{c.h}" rx="{rx}"/></clipPath>')
    c.add('<g clip-path="url(#sheet_clip)">')
    c.add(f'<rect width="{c.w}" height="{c.h}" fill="{PAPER}"/>')
    if grid:
        c.add_def(
            '<pattern id="draft_grid" width="32" height="32" patternUnits="userSpaceOnUse">'
            f'<path d="M 32 0 L 0 0 0 32" fill="none" stroke="{RULE}" stroke-opacity=".42" stroke-width="0.75"/>'
            "</pattern>"
        )
        c.add(f'<rect width="{c.w}" height="{c.h}" fill="url(#draft_grid)"/>')
    c.add("</g>")
    if marks:
        c.reg_marks(m=15, sz=4.5, col="#3b4b63")
    c.add(f'<rect x="1" y="1" width="{c.w-2}" height="{c.h-2}" rx="{rx}" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')


def hexc(r, g, b):
    return "#%02x%02x%02x" % tuple(max(0, min(255, int(v))) for v in (r, g, b))
