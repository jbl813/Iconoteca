#!/usr/bin/env python3
"""Validador próprio da Expansão 2 — LIVROS (icons_books.py).
Confere: XML válido, viewBox 0 0 128 128, sem width/height, tags e
atributos proibidos, cores na paleta fechada de kit.py, tamanho ≤ 8 KB,
1 <title> e presença de faísca (path de estrela amarela #FFE59A)."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
SVG = os.path.join(BASE, "svg")
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
          {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
FORBIDDEN = {"style", "defs", "use", "filter", "mask", "clipPath",
             "linearGradient", "radialGradient", "image", "text"}

def tag(e):
    return e.tag.split("}")[-1]

from icons_books import ICONS
names = [n for n, _ in ICONS]
errs, warns = [], []
for n in names:
    p = os.path.join(SVG, n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"{n}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"{n}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"{n}: atributo {dim} presente")
    titles = [e for e in root if tag(e) == "title"]
    if len(titles) != 1:
        errs.append(f"{n}: {len(titles)} <title>")
    raw = open(p, encoding="utf-8").read()
    if "#FFE59A" not in raw:
        warns.append(f"{n}: sem faísca amarela #FFE59A?")
    for el in root.iter():
        t = tag(el)
        if t in FORBIDDEN or t not in OK_TAGS:
            errs.append(f"{n}: tag proibida <{t}>")
        for a in el.attrib:
            if a in ("filter", "mask", "clip-path", "opacity",
                     "fill-opacity", "stroke-opacity", "style") or "href" in a:
                errs.append(f"{n}: atributo proibido {a}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"{n}: <line> sem fill=\"none\"")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c and c not in ("none", "transparent"):
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"{n}: cor inválida em {kind}: {c}")
                elif c not in PALETTE:
                    errs.append(f"{n}: cor fora da paleta ({kind}): {c}")
print(f"ICONOTECA exp2-books: {len(names)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print("ERRO ", line)
for line in warns:
    print("AVISO", line)
sys.exit(1 if errs else 0)
