#!/usr/bin/env python3
"""Folhas de contato da Iconoteca: grade 15xN, 64 px + nome, por estilo.
Fundo escuro #2B2D31 para flat-white, outline-white e neon; claro para os
demais, com versão escura extra para os estilos claros.
Uso: python3 gerar_contato.py [estilo ...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
STYLES = ["lineal-color", "flat-black", "flat-white", "outline-black",
          "outline-white", "flat-color", "neon", "pastel", "duotone", "gradient"]
DARK = {"flat-white", "outline-white", "neon"}
LIGHT_BG = (255, 255, 255)
DARK_BG = (43, 45, 49)
COLS, CELL, ICON = 15, 112, 64
ROW_H = 98

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/TTF/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def sheet(slug, bg, out):
    names = []  # (nome, caminho-relativo-em-png/)
    png_root = os.path.join(BASE, slug, "png")
    for dirpath, _dirs, files in os.walk(png_root):
        for f in sorted(files):
            if f.endswith(".png"):
                names.append((f[:-4], os.path.relpath(os.path.join(dirpath, f), png_root)))
    names.sort()
    rows = (len(names) + COLS - 1) // COLS
    W, H = COLS * CELL, 64 + rows * ROW_H
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    fg = (255, 255, 255) if bg == DARK_BG else (27, 36, 51)
    sub = (180, 180, 180) if bg == DARK_BG else (90, 100, 120)
    f_big, f_small = font(30), font(13)
    title = f"FOLHA DE CONTATO — {slug} — {len(names)} ícones · 64 px"
    d.text((16, 14), title, fill=fg, font=f_big)
    for i, (name, rel) in enumerate(names):
        r, c = divmod(i, COLS)
        x, y = c * CELL, 64 + r * ROW_H
        im = Image.open(os.path.join(BASE, slug, "png", rel)).resize((ICON, ICON))
        img.paste(im, (x + (CELL - ICON) // 2, y), im)
        label = name if len(name) <= 15 else name[:14] + "…"
        tw = d.textlength(label, font=f_small)
        d.text((x + (CELL - tw) / 2, y + ICON + 8), label, fill=sub, font=f_small)
    img.save(out)
    print(out, img.size)

if __name__ == "__main__":
    targets = sys.argv[1:] or STYLES
    for slug in targets:
        bg = DARK_BG if slug in DARK else LIGHT_BG
        sheet(slug, bg, os.path.join(BASE, slug, "folha-de-contato.png"))
        if slug not in DARK:
            sheet(slug, DARK_BG, os.path.join(BASE, slug, "folha-de-contato-escura.png"))
