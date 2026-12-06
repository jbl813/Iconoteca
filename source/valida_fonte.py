#!/usr/bin/env python3
"""Validador próprio da fonte ICONOTECA (não usar valida.py do Discord:
ele tem KEYS fixas). Confere: XML válido, viewBox, tags e atributos
proibidos, cores na paleta fechada de kit.py, tamanho ≤ 8 KB."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
SVG = os.path.join(BASE, "svg")
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
          {c for t in FAM.values() for c in t}  # kit.FAM já traz '#' no valor
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
FORBIDDEN = {"style", "defs", "use", "filter", "mask", "clipPath",
             "linearGradient", "radialGradient", "image", "text"}

def tag(e):
    return e.tag.split("}")[-1]

errs, warns = [], []
# só os 50 desta fonte (o svg/ é compartilhado com outras categorias)
from icons_nature_weather import ICONS
names = [n for n, _ in ICONS]
for n in names:
    if not os.path.exists(os.path.join(SVG, n + ".svg")):
        errs.append(f"{n}: SVG faltando")
for name in names:
    p = os.path.join(SVG, name + ".svg")
    if os.path.getsize(p) > 8192:
        errs.append(f"{name}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"{name}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"{name}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{name}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"{name}: atributo {dim} presente")
    for el in root.iter():
        t = tag(el)
        if t in FORBIDDEN or t not in OK_TAGS:
            errs.append(f"{name}: tag proibida <{t}>")
        for a in el.attrib:
            if a in ("filter", "mask", "clip-path", "opacity",
                     "fill-opacity", "stroke-opacity", "style") or "href" in a:
                errs.append(f"{name}: atributo proibido {a}")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c and c not in ("none", "transparent"):
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"{name}: cor inválida em {kind}: {c}")
                elif c not in PALETTE:
                    errs.append(f"{name}: cor fora da paleta ({kind}): {c}")
print(f"ICONOTECA fonte: {len(names)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print("ERRO ", line)
sys.exit(1 if errs else 0)
