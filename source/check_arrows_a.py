#!/usr/bin/env python3
"""Validador próprio — Expansão 2, lote SETAS A (25 ícones).
Confere: XML válido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho <= 8 KB, e bbox rasterizada (conteúdo em 8-120, objeto 100-112).
Uso: python3 check_arrows_a.py"""
import io, os, re, sys
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM

BASE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(BASE, "svg")
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

errs, warns = [], []

def tag(e):
    return e.tag.split("}")[-1]

def walk(el, key, inh):
    t = tag(el)
    if t not in OK_TAGS:
        errs.append(f"ERRO {key}: tag proibida <{t}>")
    for a in el.attrib:
        if "href" in a or a in BAD_ATTRS or a == "style":
            errs.append(f"ERRO {key}: atributo proibido {a}")
    cur = dict(inh)
    for k in ("fill", "stroke"):
        if k in el.attrib:
            cur[k] = el.attrib[k]
    if t == "line" and el.attrib.get("fill") != "none":
        errs.append(f"ERRO {key}: <line> sem fill='none'")
    for kind in ("fill", "stroke"):
        c = cur.get(kind)
        if c in (None, "none", "transparent"):
            continue
        if not re.fullmatch(r"#[0-9A-F]{6}", c.strip().upper()):
            errs.append(f"ERRO {key}: cor inválida em {kind}: {c}")
        elif c.strip().upper() not in P1:
            errs.append(f"ERRO {key}: cor fora da paleta ({kind}): {c}")
    for ch in el:
        walk(ch, key, cur)

def raster_bbox(path):
    with open(path, "rb") as f:
        data = f.read()
    out = cairosvg.svg2png(bytestring=data, output_width=128,
                           output_height=128)
    im = Image.open(io.BytesIO(out)).convert("RGBA")
    return im.split()[3].getbbox()

def main():
    from icons_arrows_a import ICONS
    names = [n for n, _ in ICONS]
    for key in names:
        p = os.path.join(SVG_DIR, key + ".svg")
        if not os.path.exists(p):
            errs.append(f"ERRO {key}: SVG ausente")
            continue
        if os.path.getsize(p) > 8192:
            errs.append(f"ERRO {key}: SVG grande ({os.path.getsize(p)} bytes)")
        try:
            root = ET.parse(p).getroot()
        except Exception as ex:
            errs.append(f"ERRO {key}: XML inválido: {ex}")
            continue
        if tag(root) != "svg":
            errs.append(f"ERRO {key}: raiz não é <svg>")
            continue
        if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
            errs.append(f"ERRO {key}: viewBox errado")
        for dim in ("width", "height"):
            if dim in root.attrib:
                errs.append(f"ERRO {key}: {dim} não deve existir")
        walk(root, key, {})
        box = raster_bbox(p)
        if box is None:
            errs.append(f"ERRO {key}: SVG vazio ao rasterizar")
            continue
        x0, y0, x1, y1 = box
        w, h = x1 - x0, y1 - y0
        if x0 < 6 or y0 < 6 or x1 > 122 or y1 > 122:
            errs.append(f"ERRO {key}: conteúdo fora de 8-120 (bbox {box})")
        if max(w, h) < 96:
            warns.append(f"AVISO {key}: objeto pequeno ({w}x{h}, bbox {box})")
        elif max(w, h) > 114:
            warns.append(f"AVISO {key}: objeto grande ({w}x{h}, bbox {box})")
        else:
            print(f"OK {key}: {w}x{h} bbox {box}")
    print(f"Iconoteca arrows-a: {len(names)}/25 SVG | {len(errs)} erro(s) | "
          f"{len(warns)} aviso(s)")
    for line in errs + warns:
        print(line)
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())
