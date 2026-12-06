#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones de transporte+esporte.
Gera revisao-transport-sports.png (fundo claro) e
revisao-transport-sports-escuro.png (fundo escuro #2B2D31)."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["car", "bus", "bicycle", "airplane", "train", "boat", "truck",
         "motorcycle", "rocket", "helicopter", "tram", "taxi", "ambulance",
         "fire-truck", "tractor", "scooter", "skateboard", "sailboat",
         "submarine", "hot-air-balloon", "soccer-ball", "basketball",
         "tennis-ball", "baseball", "volleyball", "golf-ball", "trophy",
         "medal", "whistle", "dumbbell", "running-shoe", "swimming",
         "surfboard", "ski", "snowboard", "bowling", "dart-target",
         "boxing-glove", "yoga-mat", "jump-rope", "stopwatch", "scoreboard",
         "goal", "tennis-racket", "baseball-bat", "american-football",
         "rugby-ball", "shuttlecock", "chess-knight", "dice"]

def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)

def render(name):
    with open(os.path.join(BASE, "svg", name + ".svg"), "rb") as f:
        data = f.read()
    out = cairosvg.svg2png(bytestring=data, output_width=128, output_height=128)
    return Image.open(io.BytesIO(out)).convert("RGBA")

CELL, HDR = 150, 64
W, H = 5 * CELL, HDR + 10 * CELL

def make(bg, label_col, out):
    sheet = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(sheet)
    d.text((16, 14), "ICONOTECA — Transporte + Esporte — 50 ícones · 128 px",
           fill=label_col, font=font(26, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * CELL, HDR + r * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n), ((CELL - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        tw = d2.textlength(n, font=font(13))
        sub = (150, 155, 165) if bg == (43, 45, 49) else (90, 95, 105)
        d2.text((x + (CELL - tw) / 2, y + CELL - 20), n, fill=sub, font=font(13))
    sheet.save(os.path.join(BASE, out))
    print(out, sheet.size)

make((255, 255, 255), (20, 25, 40), "revisao-transport-sports.png")
make((43, 45, 49), (255, 255, 255), "revisao-transport-sports-escuro.png")
