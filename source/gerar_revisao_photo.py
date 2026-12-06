#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 de fotografia e cinema (Expansão 2),
128 px + nome, fundo claro e escuro."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["photo","photo-frame","photo-album","photo-print","polaroid","polaroid-camera","camera-lens","camera-flash","camera-tripod","tripod","lens","lens-cap","aperture","shutter","focus","focus-ring","zoom","zoom-lens","selfie","selfie-stick","portrait","portrait-frame","landscape-photo","night-photo","panorama","timelapse","darkroom","photo-studio","studio-light","softbox","reflector","drone-camera","action-camera","helmet-camera","dashcam","security-camera","cctv","cinema","cinema-screen","cinema-seat","projector","projector-screen","popcorn-bucket","ticket-cinema","film-reel","film-strip","film-director","film-crew","award-statue","red-carpet"]

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def render(name, size):
    data = open(os.path.join(BASE, "svg", name + ".svg"), "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=size, output_height=size))).convert("RGBA")

# folha única: 10 colunas (5 claras + 5 escuras) x 10 linhas, ícone 128 px
CELL, HDR, ICON = 160, 60, 128
W, H = CELL * 10, HDR + CELL * 10
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — fotografia e cinema (Expansão 2, 50) — 128 px — esquerda: fundo claro · direita: fundo escuro",
       fill=(20, 25, 40), font=font(22, True))
for i, n in enumerate(NAMES):
    r, c = divmod(i, 5)
    y = HDR + r * CELL
    for j, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
        x = (c + j * 5) * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n, ICON), ((CELL - ICON) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        fg = (90, 95, 105) if j == 0 else (150, 155, 165)
        tw = d2.textlength(n, font=font(15))
        d2.text((x + (CELL - tw) / 2, y + CELL - 24), n, fill=fg, font=font(15))
out = os.path.join(BASE, "revisao-exp2-photo.png")
sheet.save(out)
print(out, sheet.size)
