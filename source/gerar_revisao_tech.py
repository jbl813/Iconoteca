#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones tech (64 px + nome), fundo claro
e fundo escuro. Renderiza PNG 128 via cairosvg."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
SVG = os.path.join(BASE, "svg")
# Só os 50 da lista tech, em ordem alfabética (o svg/ é compartilhado
# com outras categorias da ICONOTECA).
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "icons_tech", os.path.join(BASE, "icons_tech.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
NAMES = sorted(n for n, _ in _mod.ICONS)

def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)

def render(name, size=128):
    with open(os.path.join(SVG, name + ".svg"), "rb") as f:
        data = f.read()
    return Image.open(io.BytesIO(
        cairosvg.svg2png(bytestring=data, output_width=size,
                         output_height=size))).convert("RGBA")

def make(bg, fg, label_col, out):
    CELL_W, CELL_H, HDR = 150, 100, 60
    W, H = 5 * CELL_W, HDR + 10 * CELL_H
    sheet = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(sheet)
    d.text((16, 14), "ICONOTECA — Tecnologia — 50 ícones · 64 px",
           fill=fg, font=font(24, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * CELL_W, HDR + r * CELL_H
        im = render(n).resize((64, 64), Image.LANCZOS)
        cell = Image.new("RGBA", (CELL_W, CELL_H), bg + (255,))
        cell.alpha_composite(im, ((CELL_W - 64) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        tw = d2.textlength(n, font=font(13))
        d2.text((x + (CELL_W - tw) / 2, y + 72), n, fill=label_col, font=font(13))
    sheet.save(os.path.join(BASE, out))
    print(out, sheet.size)

make((255, 255, 255), (20, 25, 40), (90, 95, 105), "revisao-tech.png")
make((43, 45, 49), (255, 255, 255), (150, 155, 165), "revisao-tech-escuro.png")
