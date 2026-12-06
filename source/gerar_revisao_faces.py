#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 rostos (Expansão 2), 128 px + nome,
fundo claro e escuro (dois blocos lado a lado)."""
import os, io, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
sys.path.insert(0, BASE)
from icons_faces import FACES
NAMES = [n for n, _ in FACES]

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def svg_path(name):
    p2 = os.path.join(BASE, "svg", name + "-faces.svg")
    return p2 if os.path.exists(p2) else os.path.join(BASE, "svg", name + ".svg")

def render(name, size):
    data = open(svg_path(name), "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=size, output_height=size))).convert("RGBA")

CELL, HDR, ICON = 150, 60, 128
W, H = CELL * 10, HDR + CELL * 10
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — rostos e emoções, Expansão 2 (50) — 128 px — esquerda: fundo claro · direita: fundo escuro",
       fill=(20, 25, 40), font=font(22, True))
for i, n in enumerate(NAMES):
    r, c = divmod(i, 5)
    y = HDR + r * CELL
    for j, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
        x = (c + j * 5) * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n, ICON), ((CELL - ICON) // 2, 2))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        fg = (90, 95, 105) if j == 0 else (150, 155, 165)
        tw = d2.textlength(n, font=font(15))
        d2.text((x + (CELL - tw) / 2, y + CELL - 22), n, fill=fg, font=font(15))
out = os.path.join(BASE, "revisao-exp2-faces.png")
sheet.save(out)
print(out, sheet.size)
