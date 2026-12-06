#!/usr/bin/env python3
"""Folha de contato 5x10 dos 50 ícones sociais (Expansão 2), 96 px + nome,
fundo claro à esquerda e escuro à direita. outbox usa outbox-social.svg."""
import os, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)
NAMES = ["like-heart", "dislike", "share", "share-arrow", "share-nodes",
         "follow", "follow-plus", "unfollow", "subscribe", "subscribe-bell",
         "comment", "comment-bubble", "comment-dots", "reply", "reply-all",
         "forward", "forward-arrow", "mention", "mention-at", "tag-social",
         "trending", "trending-up", "viral", "fire-trend", "story",
         "story-ring", "reel", "post", "post-add", "feed", "feed-grid",
         "dm", "dm-open", "inbox-zero", "outbox", "send-plane",
         "send-message", "message-check", "message-read", "message-unread",
         "chat-group", "chat-video", "chat-voice", "voice-message",
         "voice-note", "call", "call-incoming", "call-outgoing",
         "call-missed", "call-end"]
FILES = {n: (n + "-social" if n == "outbox" else n) for n in NAMES}

def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def render(name, size):
    data = open(os.path.join(BASE, "svg", FILES[name] + ".svg"), "rb").read()
    return Image.open(io.BytesIO(cairosvg.svg2png(
        bytestring=data, output_width=size, output_height=size))).convert("RGBA")

CELL, HDR, SIZE = 150, 60, 96
W, H = CELL * 10, HDR + CELL * 10
sheet = Image.new("RGB", (W, H), (238, 240, 244))
d = ImageDraw.Draw(sheet)
d.text((16, 14), "ICONOTECA — redes sociais e comunicação (50) — 96 px — "
       "esquerda: fundo claro · direita: fundo escuro",
       fill=(20, 25, 40), font=font(22, True))
for i, n in enumerate(NAMES):
    r, c = divmod(i, 5)
    y = HDR + r * CELL
    for j, bg in enumerate([(255, 255, 255), (43, 45, 49)]):
        x = (c + j * 5) * CELL
        cell = Image.new("RGBA", (CELL, CELL), bg + (255,))
        cell.alpha_composite(render(n, SIZE), ((CELL - SIZE) // 2, 6))
        sheet.paste(cell.convert("RGB"), (x, y))
        d2 = ImageDraw.Draw(sheet)
        fg = (90, 95, 105) if j == 0 else (150, 155, 165)
        tw = d2.textlength(n, font=font(15))
        d2.text((x + (CELL - tw) / 2, y + CELL - 24), n, fill=fg, font=font(15))
out = os.path.join(BASE, "revisao-exp2-social.png")
sheet.save(out)
print(out, sheet.size)
