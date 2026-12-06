#!/usr/bin/env python3
"""Validador próprio da metade B de energia/sustentabilidade (Expansão 2):
parse XML, viewBox, tags permitidas, atributos proibidos, cores só da paleta
do kit, tamanho <= 8 KB, todo <line> com fill="none", bbox rasterizada
(conteúdo em 5..123, objeto 96-116 nas duas dimensões)."""
import os, re, sys, io
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
sys.path.insert(0, os.path.dirname(__file__))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
from icons_energy_b import ICONS

BASE = os.path.dirname(__file__)
# nome do conceito -> nome do arquivo gravado (colisões com -energy)
FILES = {}
for n, _ in ICONS:
    FILES[n] = n + "-energy" if n in ("radiation", "compost-bin") else n
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}

def bbox(p):
    data = open(p, "rb").read()
    img = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=256, output_height=256))).convert("RGBA")
    a = img.getchannel("A")
    bb = a.getbbox()
    if not bb:
        return None
    x0, y0, x1, y1 = bb
    return x0 / 2, y0 / 2, x1 / 2, y1 / 2

errs, bboxes = [], {}
for n, _ in ICONS:
    fn = FILES[n]
    p = os.path.join(BASE, "svg", fn + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando ({fn}.svg)"); continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as e:
        errs.append(f"{n}: XML inválido: {e}"); continue
    if root.tag.split("}")[-1] != "svg" or root.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox inválido")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append(f"{n}: tem width/height")
    for el in root.iter():
        t = el.tag.split("}")[-1]
        if t not in OK_TAGS:
            errs.append(f"{n}: tag proibida <{t}>")
        for a in el.attrib:
            if a in BAD_ATTRS or "href" in a or a == "style" or a == "transform":
                errs.append(f"{n}: atributo proibido {a}")
        for k in ("fill", "stroke"):
            c = (el.get(k) or "").strip().upper()
            if c in ("", "NONE", "TRANSPARENT"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c):
                errs.append(f"{n}: cor inválida em {k}: {c}")
            elif c not in PALETTE:
                errs.append(f"{n}: cor fora da paleta ({k}): {c}")
        if t == "line" and el.get("fill") != "none":
            errs.append(f"{n}: <line> sem fill=\"none\"")
    bb = bbox(p)
    if bb:
        bboxes[n] = bb
        x0, y0, x1, y1 = bb
        if x0 < 5 or y0 < 5 or x1 > 123 or y1 > 123:
            errs.append(f"{n}: conteúdo fora de 8..120 (bbox {x0:.0f},{y0:.0f}..{x1:.0f},{y1:.0f})")
        w, h = x1 - x0, y1 - y0
        if not (96 <= w <= 116 and 96 <= h <= 116):
            errs.append(f"{n}: objeto fora de 100-112 (bbox {w:.0f}x{h:.0f})")
print(f"energy-b: {len(ICONS)}/25 SVG | {len(errs)} erro(s)")
for n, _ in ICONS:
    bb = bboxes.get(n)
    if bb:
        print(f"  {FILES[n]}: bbox {bb[0]:.0f},{bb[1]:.0f}..{bb[2]:.0f},{bb[3]:.0f} "
              f"({bb[2]-bb[0]:.0f}x{bb[3]-bb[1]:.0f})")
for e in errs:
    print("ERRO", e)
sys.exit(1 if errs else 0)
