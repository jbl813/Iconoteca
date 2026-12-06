#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 icones (profissoes restantes):
metade superior sobre fundo claro, metade inferior sobre fundo escuro,
icone 128 px + nome. Saida: revisao-professions.png"""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["astronomer", "geologist", "archaeologist", "historian",
         "librarian", "archivist", "curator", "photographer",
         "videographer", "designer", "architect", "carpenter",
         "electrician", "plumber", "mechanic", "blacksmith",
         "jeweler", "tailor", "barber", "hairdresser",
         "makeup-artist", "nail-technician", "masseuse", "physiotherapist",
         "pharmacist", "dentist", "optometrist", "veterinarian",
         "zoologist", "botanist", "marine-biologist", "meteorologist",
         "co-pilot", "flight-attendant", "captain", "fisherman",
         "hunter", "ranger", "lifeguard", "security-guard",
         "detective", "spy", "lawyer", "notary",
         "accountant", "banker", "cashier", "shopkeeper",
         "florist", "baker"]

def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)

def render(name):
    with open(os.path.join(BASE, "svg", name + ".svg"), "rb") as f:
        data = f.read()
    out = cairosvg.svg2png(bytestring=data, output_width=128, output_height=128)
    return Image.open(io.BytesIO(out)).convert("RGBA")

CELL, HDR = 150, 90
ROWS = 10  # 50 icones em grade 5x10 por metade
HALF_H = HDR + ROWS * CELL
W = 5 * CELL
H = 2 * HALF_H
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — Profissoes restantes — 50 icones · 128 px",
       fill=(20, 25, 40), font=font(24, True))
for half, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
    label = "fundo claro" if half == 0 else "fundo escuro #2B2D31"
    d.text((16, half * HALF_H + 56), label,
           fill=(80, 85, 95), font=font(18, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * CELL, half * HALF_H + HDR + r * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n), ((CELL - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d.text((x + 8, y + CELL - 20), n,
               fill=(90, 95, 105) if half == 0 else (170, 175, 185), font=font(14))

out = os.path.join(BASE, "revisao-professions.png")
sheet.save(out)
print(out, sheet.size)
