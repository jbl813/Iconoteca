#!/usr/bin/env python3
"""Validador próprio dos 50 ícones de mídia/streaming (Expansão 2):
parse XML, viewBox, tags permitidas, atributos proibidos, cores só da
paleta do kit, tamanho <= 8 KB, todo <line> com fill="none",
coordenadas de formas dentro de 8-120."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
from icons_media import MEDIA

BASE = os.path.dirname(__file__)
NAMES = [n for n, _ in MEDIA]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}
COORD_ATTRS = {"x", "y", "cx", "cy", "x1", "y1", "x2", "y2"}

errs = []
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando"); continue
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
    nlines = 0
    for el in root.iter():
        t = el.tag.split("}")[-1]
        if t not in OK_TAGS:
            errs.append(f"{n}: tag proibida <{t}>")
        for a in el.attrib:
            if a in BAD_ATTRS or "href" in a or a == "style":
                errs.append(f"{n}: atributo proibido {a}")
        for k in ("fill", "stroke"):
            c = (el.get(k) or "").strip().upper()
            if c in ("", "NONE", "TRANSPARENT"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c):
                errs.append(f"{n}: cor inválida em {k}: {c}")
            elif c not in PALETTE:
                errs.append(f"{n}: cor fora da paleta ({k}): {c}")
        if t == "line":
            nlines += 1
            if el.get("fill") != "none":
                errs.append(f"{n}: <line> sem fill=\"none\"")
        for a in COORD_ATTRS:
            if a in el.attrib:
                v = float(el.get(a))
                if not (8 <= v <= 120):
                    errs.append(f"{n}: coordenada {a}={v} fora de 8-120")
        if t == "rect":
            x, y = float(el.get("x", 0)), float(el.get("y", 0))
            w, h = float(el.get("width", 0)), float(el.get("height", 0))
            if not (8 <= x and x + w <= 120 and 8 <= y and y + h <= 120):
                errs.append(f"{n}: rect fora de 8-120: x={x} y={y} w={w} h={h}")
        if t == "circle":
            cx, cy, r = float(el.get("cx", 0)), float(el.get("cy", 0)), float(el.get("r", 0))
            if not (8 <= cx - r and cx + r <= 120 and 8 <= cy - r and cy + r <= 120):
                errs.append(f"{n}: circle fora de 8-120: cx={cx} cy={cy} r={r}")
        if t == "polygon":
            nums = [float(v) for v in el.get("points", "").replace(",", " ").split()]
            if nums and (min(nums) < 8 or max(nums) > 120):
                errs.append(f"{n}: polygon fora de 8-120: {el.get('points')}")
    if nlines == 0 and n not in ("play-button",):
        pass
print(f"media: {len(NAMES)}/50 SVG | {len(errs)} erro(s)")
for e in errs:
    print("ERRO", e)
sys.exit(1 if errs else 0)
