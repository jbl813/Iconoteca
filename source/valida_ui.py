#!/usr/bin/env python3
"""Validador próprio dos 50 ícones UI (Expansão 2): parse XML, viewBox,
tags permitidas, atributos proibidos, cores só da paleta do kit,
tamanho <= 8 KB, todo <line> com fill="none", bbox aproximada em 8-120."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
sys.path.insert(0, os.path.dirname(__file__))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
from icons_ui import ICONS, filename

BASE = os.path.dirname(__file__)
NAMES = [filename(n) for n, _ in ICONS]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}

def nums(s):
    return [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?", s or "")]

errs, warns = [], []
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
    # bbox aproximada (rect/circle/ellipse/line/polyline/polygon; paths fora)
    xs, ys = [], []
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
        if t == "line" and el.get("fill") != "none":
            errs.append(f"{n}: <line> sem fill=\"none\"")
        if t == "rect":
            x, y = float(el.get("x", 0)), float(el.get("y", 0))
            xs += [x, x + float(el.get("width", 0))]
            ys += [y, y + float(el.get("height", 0))]
        elif t in ("circle",):
            cx, cy, r = float(el.get("cx", 0)), float(el.get("cy", 0)), float(el.get("r", 0))
            xs += [cx - r, cx + r]; ys += [cy - r, cy + r]
        elif t == "ellipse":
            cx, cy = float(el.get("cx", 0)), float(el.get("cy", 0))
            xs += [cx - float(el.get("rx", 0)), cx + float(el.get("rx", 0))]
            ys += [cy - float(el.get("ry", 0)), cy + float(el.get("ry", 0))]
        elif t == "line":
            xs += [float(el.get("x1", 0)), float(el.get("x2", 0))]
            ys += [float(el.get("y1", 0)), float(el.get("y2", 0))]
        elif t in ("polyline", "polygon"):
            v = nums(el.get("points", ""))
            xs += v[0::2]; ys += v[1::2]
    if xs and (min(xs) < 8 or max(xs) > 120 or min(ys) < 8 or max(ys) > 120):
        warns.append(f"{n}: bbox parcial fora de 8-120 "
                     f"(x {min(xs):.0f}-{max(xs):.0f}, y {min(ys):.0f}-{max(ys):.0f})")
print(f"ui: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
