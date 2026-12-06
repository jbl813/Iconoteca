#!/usr/bin/env python3
"""Validador próprio das 50 formas/símbolos (Expansão 2): parse XML, viewBox,
tags permitidas, atributos proibidos, cores só da paleta do kit, tamanho <= 8 KB,
e bbox real (render 128 px via cairosvg) dentro de 8..120 (erro fora de 7..121),
com maior dimensão >= 80. Respeita o sufixo -shapes dos arquivos com colisão."""
import os, re, sys, io
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
import cairosvg
from PIL import Image

BASE = os.path.dirname(__file__)
NAMES = ["circle","circle-outline","square","square-outline","triangle","triangle-outline",
"diamond","diamond-outline","pentagon","hexagon","octagon","oval","rectangle","star-four",
"star-five","star-six","star-eight","sparkle-four","crescent","half-moon","semicircle",
"quarter-circle","heart-outline","cross","cross-outline","plus-circle","minus-square",
"check-mark","check-box","x-mark","x-box","asterisk","pound-sign","at-sign","percent-sign",
"dollar-sign","euro-sign","yen-sign","copyright","registered","trademark","infinity",
"pi-symbol","omega-symbol","alpha-symbol","peace-symbol","yin-yang","ankh","om-symbol",
"star-of-david"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}

errs, warns, bboxes = [], [], {}
def resolve(n):
    # respeita a regra de colisão de icons_shapes.save(): se o nome base já
    # existia e o nosso foi gravado com sufixo -shapes, valida o nosso.
    if os.path.exists(os.path.join(BASE, "svg", n + "-shapes.svg")):
        return os.path.join(BASE, "svg", n + "-shapes.svg")
    return os.path.join(BASE, "svg", n + ".svg")

for n in NAMES:
    p = resolve(n)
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
    for el in root.iter():
        t = el.tag.split("}")[-1]
        if t not in OK_TAGS:
            errs.append(f"{n}: tag proibida <{t}>")
        for a in el.attrib:
            if a in BAD_ATTRS or "href" in a or a == "style":
                errs.append(f"{n}: atributo proibido {a}")
            if a == "fill" and el.get(a) == "none" and t == "line":
                pass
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
    # bbox real via render
    try:
        data = open(p, "rb").read()
        img = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=128, output_height=128))).convert("RGBA")
        alpha = img.split()[3]
        bb = alpha.getbbox()
        bboxes[n] = bb
        if bb is None:
            errs.append(f"{n}: render vazio")
        else:
            x0, y0, x1, y1 = bb
            if x0 < 7 or y0 < 7 or x1 > 121 or y1 > 121:
                errs.append(f"{n}: bbox fora de 7..121: {bb}")
            elif x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
                warns.append(f"{n}: bbox encostando fora de 8..120: {bb}")
            if max(x1 - x0, y1 - y0) < 80:
                errs.append(f"{n}: objeto pequeno demais: {bb}")
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if abs(cx - 64) > 10 or abs(cy - 64) > 16:
                warns.append(f"{n}: centro deslocado ({cx:.0f},{cy:.0f}) bbox {bb}")
    except Exception as e:
        errs.append(f"{n}: falha no render: {e}")

print(f"shapes: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for n in NAMES:
    print(f"  {n}: bbox {bboxes.get(n)}")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
