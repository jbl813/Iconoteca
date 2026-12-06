#!/usr/bin/env python3
"""Folha de contato 5x10 das 50 formas/símbolos (Expansão 2), 64 px + nome,
fundo claro e escuro (padrão gerar_revisao_animals.py)."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["circle","circle-outline","square","square-outline","triangle","triangle-outline",
"diamond","diamond-outline","pentagon","hexagon","octagon","oval","rectangle","star-four",
"star-five","star-six","star-eight","sparkle-four","crescent","half-moon","semicircle",
"quarter-circle","heart-outline","cross","cross-outline","plus-circle","minus-square",
"check-mark","check-box","x-mark","x-box","asterisk","pound-sign","at-sign","percent-sign",
"dollar-sign","euro-sign","yen-sign","copyright","registered","trademark","infinity",
"pi-symbol","omega-symbol","alpha-symbol","peace-symbol","yin-yang","ankh","om-symbol",
"star-of-david"]

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def render(name, size):
    p = os.path.join(BASE, "svg", name + "-shapes.svg")
    if not os.path.exists(p):
        p = os.path.join(BASE, "svg", name + ".svg")
    data = open(p, "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=size, output_height=size))).convert("RGBA")

CELL, HDR = 130, 60
W, H = CELL * 10, HDR + CELL * 10
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — Expansão 2 — formas e símbolos (50) — 64 px — esquerda: fundo claro · direita: fundo escuro",
       fill=(20, 25, 40), font=font(20, True))
for i, n in enumerate(NAMES):
    r, c = divmod(i, 5)
    y = HDR + r * CELL
    for j, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
        x = (c + j * 5) * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n, 64), ((CELL - 64) // 2, 6))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        fg = (90, 95, 105) if j == 0 else (150, 155, 165)
        tw = d2.textlength(n, font=font(15))
        d2.text((x + (CELL - tw) / 2, y + CELL - 24), n, fill=fg, font=font(15))
out = os.path.join(BASE, "revisao-exp2-shapes.png")
sheet.save(out)
print(out, sheet.size)
