#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones de cozinha, 128 px + nome,
metade superior sobre fundo claro e metade inferior sobre fundo escuro
(os 50 repetidos), num único PNG."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
SVG_DIR = os.path.join(BASE, "svg")

NAMES = ["frying-pan", "saucepan", "pot", "wok", "kettle", "teapot",
         "coffee-maker", "blender", "mixer", "toaster", "oven",
         "microwave", "refrigerator", "freezer", "dishwasher", "stove",
         "cutting-board", "knife", "fork", "spoon", "chopsticks",
         "spatula", "ladle", "whisk", "peeler", "grater", "colander",
         "strainer", "measuring-cup", "rolling-pin", "apron", "oven-mitt",
         "pot-holder", "dish-towel", "dish-soap", "scrub-brush", "plate",
         "bowl", "cup", "mug", "glass", "tumbler", "jar", "canister",
         "lunchbox", "thermos", "ice-cube-tray", "bottle-opener",
         "can-opener", "corkscrew"]


def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)


def render(name):
    with open(os.path.join(SVG_DIR, name + ".svg"), "rb") as f:
        data = f.read()
    return Image.open(io.BytesIO(
        cairosvg.svg2png(bytestring=data, output_width=128,
                         output_height=128))).convert("RGBA")


def block(sheet, y0, bg, fg, label_color, title):
    cell_w, cell_h = 160, 168
    d = ImageDraw.Draw(sheet)
    d.text((16, y0 + 14), title, fill=fg, font=font(26, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * cell_w, y0 + 64 + r * cell_h
        cell = Image.new("RGBA", (cell_w, cell_h), bg + (255,))
        cell.alpha_composite(render(n), ((cell_w - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        tw = d2.textlength(n, font=font(16))
        d2.text((x + (cell_w - tw) / 2, y + 140), n, fill=label_color,
                font=font(16))


cell_w, cell_h, hdr = 160, 168, 64
half = hdr + 10 * cell_h
sheet = Image.new("RGB", (5 * cell_w, 2 * half), (255, 255, 255))
block(sheet, 0, (255, 255, 255), (20, 25, 40), (90, 95, 105),
      "ICONOTECA — Cozinha e Utensílios — 50 ícones · fundo claro")
block(sheet, half, (43, 45, 49), (255, 255, 255), (170, 175, 185),
      "ICONOTECA — Cozinha e Utensílios — 50 ícones · fundo escuro")
out = os.path.join(BASE, "revisao-kitchen.png")
sheet.save(out)
print(out, sheet.size)
