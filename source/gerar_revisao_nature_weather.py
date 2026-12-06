#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones-fonte de Natureza e Clima:
metade superior sobre fundo claro, metade inferior sobre fundo escuro,
ícone 128 px + nome. Saída: revisao-nature-weather.png"""
import os, io, sys
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from icons_nature_weather import ICONS

NAMES = [n for n, _ in ICONS]

def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)

def render(name):
    with open(os.path.join(BASE, "svg", name + ".svg"), "rb") as f:
        data = f.read()
    out = cairosvg.svg2png(bytestring=data, output_width=128, output_height=128)
    return Image.open(io.BytesIO(out)).convert("RGBA")

CELL, HDR, GAP = 150, 100, 36
W = 5 * CELL
H = HDR + 20 * CELL + GAP
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 12), "ICONOTECA — Natureza e Clima — 50 ícones-fonte",
       fill=(20, 25, 40), font=font(22, True))
d.text((16, 66), "fundo claro", fill=(80, 85, 95), font=font(18, True))
d.text((16, HDR + 10 * CELL + 6), "fundo escuro #2B2D31",
       fill=(80, 85, 95), font=font(18, True))
for half, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
    y0 = HDR + half * (10 * CELL + GAP)
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * CELL, y0 + r * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n), ((CELL - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d.text((x + 8, y + CELL - 20), n,
               fill=(90, 95, 105) if half == 0 else (170, 175, 185), font=font(14))

out = os.path.join(BASE, "revisao-nature-weather.png")
sheet.save(out)
print(out, sheet.size)
