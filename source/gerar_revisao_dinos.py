#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones de DINOSSAUROS E EXTINTOS:
metade superior sobre fundo claro, metade inferior sobre fundo escuro,
ícone 128 px + nome. Saída: revisao-dinos.png"""
import os, io, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["t-rex", "triceratops", "stegosaurus", "brontosaurus",
         "velociraptor", "pterodactyl", "ankylosaurus", "brachiosaurus",
         "diplodocus", "spinosaurus", "allosaurus", "iguanodon",
         "parasaurolophus", "pachycephalosaurus", "dilophosaurus",
         "gallimimus", "compsognathus", "archaeopteryx", "microraptor",
         "oviraptor", "protoceratops", "corythosaurus", "maiasaura",
         "edmontosaurus", "camarasaurus", "apatosaurus", "argentinosaurus",
         "giganotosaurus", "carnotaurus", "baryonyx", "suchomimus",
         "therizinosaurus", "deinonychus", "troodon", "coelophysis",
         "herrerasaurus", "eoraptor", "plateosaurus", "lesothosaurus",
         "heterodontosaurus", "psittacosaurus", "stegoceras",
         "styracosaurus", "chasmosaurus", "pentaceratops", "centrosaurus",
         "euoplocephalus", "sauropelta", "nodosaurus", "minmi"]

def font(sz, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, sz)

def render(name):
    with open(os.path.join(BASE, "svg", name + ".svg"), "rb") as f:
        data = f.read()
    out = cairosvg.svg2png(bytestring=data, output_width=128, output_height=128)
    return Image.open(io.BytesIO(out)).convert("RGBA")

CELL, HDR, GAP = 150, 90, 40
W = 5 * CELL
H = HDR + 20 * CELL + GAP
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — Dinossauros e Extintos — 50 ícones · 128 px",
       fill=(20, 25, 40), font=font(24, True))
d.text((16, 48), "fundo claro #FFFFFF", fill=(80, 85, 95), font=font(18, True))
for half, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
    y0 = HDR + half * (10 * CELL + GAP)
    if half == 1:
        d.rectangle([0, y0 - GAP + 4, W, y0 - 4], fill=(43, 45, 49))
        d.text((16, y0 - GAP + 10), "fundo escuro #2B2D31",
               fill=(220, 225, 235), font=font(18, True))
    for i, n in enumerate(NAMES):
        r, c = divmod(i, 5)
        x, y = c * CELL, y0 + r * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n), ((CELL - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d.text((x + 8, y + CELL - 20), n,
               fill=(90, 95, 105) if half == 0 else (170, 175, 185), font=font(14))

out = os.path.join(BASE, "revisao-dinos.png")
sheet.save(out)
print(out, sheet.size)
