#!/usr/bin/env python3
"""Validador próprio — veículos de trabalho (Expansão 2).
Confere: XML válido, viewBox, tags permitidas, atributos proibidos,
cores na paleta fechada de kit.py, tamanho ≤ 8 KB, e (via renderização)
caixa delimitadora: conteúdo em 8..120, dimensão maior 100..112,
centro próximo de (64,64)."""
import io, os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(BASE, "..", "..", "emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
from icons_work_vehicles import WORK_VEHICLES

PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK}
for t in FAM.values():
    PALETTE.update(t)
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

import cairosvg
from PIL import Image

def tag(e):
    return e.tag.split("}")[-1]

def resolve(name):
    p = os.path.join(BASE, "svg", name + "-workvehicles.svg")
    if not os.path.exists(p):
        p = os.path.join(BASE, "svg", name + ".svg")
    return p

def bbox(name):
    p = resolve(name)
    data = open(p, "rb").read()
    img = Image.open(io.BytesIO(cairosvg.svg2png(
        bytestring=data, output_width=128, output_height=128))).convert("RGBA")
    box = img.getchannel("A").getbbox()
    return box  # (x0, y0, x1, y1) em px 128

errs, warns = [], []
for name, _fn in WORK_VEHICLES:
    p = resolve(name)
    if not os.path.exists(p):
        errs.append(f"ERRO {name}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"ERRO {name}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"ERRO {name}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"ERRO {name}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"ERRO {name}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"ERRO {name}: atributo {dim} presente")
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append(f"ERRO {name}: tag proibida <{t}>")
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS or a == "style":
                errs.append(f"ERRO {name}: atributo proibido {a}")
            if a in ("fill", "stroke"):
                c = el.attrib[a].strip().upper()
                if c in ("NONE", "TRANSPARENT"):
                    continue
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"ERRO {name}: cor inválida em {a}: {c}")
                elif c not in PALETTE:
                    errs.append(f"ERRO {name}: cor fora da paleta ({a}): {c}")
        if t == "line" and el.attrib.get("fill", "").lower() != "none":
            errs.append(f"ERRO {name}: <line> sem fill=\"none\"")
    box = bbox(name)
    if box is None:
        errs.append(f"ERRO {name}: render vazio")
        continue
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
        warns.append(f"AVISO {name}: fora de 8..120 (bbox {box})")
    if not (100 <= max(w, h) <= 112):
        warns.append(f"AVISO {name}: dimensão maior {max(w, h)} fora de 100..112 (w={w} h={h})")
    if abs(cx - 64) > 8 or abs(cy - 64) > 14:
        warns.append(f"AVISO {name}: centro ({cx:.0f},{cy:.0f}) longe de (64,64)")
    print(f"{name:16s} bbox=({x0},{y0})-({x1},{y1}) w={w} h={h} centro=({cx:.0f},{cy:.0f})")

print(f"\nVeículos de trabalho: {len(WORK_VEHICLES)} ícones | "
      f"{len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs + warns:
    print(line)
sys.exit(1 if errs else 0)
