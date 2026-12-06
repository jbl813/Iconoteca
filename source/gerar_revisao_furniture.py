#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones de móveis e decoração, 128 px + nome,
sobre fundo claro e sobre fundo escuro."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
SVG_DIR = os.path.join(BASE, "svg")

NAMES = ["armchair", "recliner", "loveseat", "ottoman", "side-table",
         "coffee-table", "dining-table", "nightstand", "dresser", "wardrobe",
         "closet", "chest", "trunk", "cabinet", "hutch", "sideboard",
         "credenza", "bookcase", "shelf", "wall-shelf", "floor-lamp",
         "table-lamp", "chandelier", "sconce", "candle-holder", "vase",
         "planter", "picture-frame", "poster", "wall-clock",
         "grandfather-clock", "cuckoo-clock", "rug", "carpet", "curtain",
         "blinds", "pillow", "cushion", "blanket", "throw", "mattress",
         "headboard", "bed-frame", "bunk-bed", "crib", "rocking-chair",
         "hammock", "swing", "bench", "stool"]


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


def make(bg, fg, label_color, out):
    cell_w, cell_h, hdr = 160, 168, 64
    sheet = Image.new("RGB", (5 * cell_w, hdr + 10 * cell_h), bg)
    d = ImageDraw.Draw(sheet)
    d.text((16, 14), "ICONOTECA — Móveis e Decoração — 50 ícones · 128 px",
           fill=fg, font=font(26, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * cell_w, hdr + r * cell_h
        cell = Image.new("RGBA", (cell_w, cell_h), bg + (255,))
        cell.alpha_composite(render(n), ((cell_w - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        tw = d2.textlength(n, font=font(16))
        d2.text((x + (cell_w - tw) / 2, y + 140), n, fill=label_color,
                font=font(16))
    sheet.save(os.path.join(BASE, out))
    print(out, sheet.size)


make((255, 255, 255), (20, 25, 40), (90, 95, 105), "revisao-furniture.png")
make((43, 45, 49), (255, 255, 255), (170, 175, 185),
     "revisao-furniture-escuro.png")
