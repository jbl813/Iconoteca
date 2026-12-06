#!/usr/bin/env python3
"""Folha de contato 5x5 dos 25 brinquedos (metade A), 64 px + nome,
fundo claro e escuro."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["teddy-bear", "plush-bunny", "doll", "doll-house", "robot-toy",
         "toy-car", "toy-train", "toy-plane", "toy-boat", "toy-block",
         "alphabet-blocks", "building-blocks", "wooden-blocks", "kite",
         "kite-diamond", "balloon-toy", "balloon-animal", "bubble",
         "bubble-bath", "bubble-wand", "soap-bubbles", "jump-rope-toy",
         "hula-hoop", "yo-yo", "spinning-top"]

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def render(name, size):
    data = open(os.path.join(BASE, "svg", name + ".svg"), "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=size, output_height=size))).convert("RGBA")

CELL, HDR = 130, 60
W, H = CELL * 10, HDR + CELL * 5
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — Expansão 2 — brinquedos A (25) — 64 px — esquerda: fundo claro · direita: fundo escuro",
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
out = os.path.join(BASE, "revisao-exp2-toys-a.png")
sheet.save(out)
print(out, sheet.size)
