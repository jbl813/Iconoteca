#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 jogos, 128 px + nome, fundo claro e escuro."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["game-controller","controller-pro","controller-wireless","arcade",
"arcade-stick","arcade-machine","maze-game","blocks-game","puzzle","puzzle-piece",
"chess-board","chess-pawn","chess-queen","chess-king","chess-rook","chess-bishop",
"card-ace","card-king","card-queen","card-jack","card-joker","cards-deck",
"cards-hand","poker-chip","poker-table","roulette","roulette-wheel","bingo",
"bingo-ball","lottery","lottery-ball","target-game","dartboard","bowling-pin",
"bowling-ball","pool-ball","pool-eight","billiard","joystick-pro","vr-headset",
"vr-controller","console","console-handheld","game-cartridge","game-disc",
"save-game","trophy-game","leaderboard","leaderboard-crown","xp-badge"]

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def render(name, size):
    data = open(os.path.join(BASE, "svg", name + ".svg"), "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=size, output_height=size))).convert("RGBA")

# folha única: 10 colunas (5 claras + 5 escuras) x 10 linhas, ícone 128 px.
CELL, HDR = 150, 60
W, H = CELL * 10, HDR + CELL * 10
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — jogos e videogame, Expansão 2 (50) — 128 px — esquerda: fundo claro · direita: fundo escuro",
       fill=(20, 25, 40), font=font(22, True))
for i, n in enumerate(NAMES):
    r, c = divmod(i, 5)
    y = HDR + r * CELL
    for j, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
        x = (c + j * 5) * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n, 128), ((CELL - 128) // 2, 4))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        fg = (90, 95, 105) if j == 0 else (150, 155, 165)
        tw = d2.textlength(n, font=font(13))
        d2.text((x + (CELL - tw) / 2, y + CELL - 20), n, fill=fg, font=font(13))
out = os.path.join(BASE, "revisao-exp2-games.png")
sheet.save(out)
print(out, sheet.size)
