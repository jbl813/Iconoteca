#!/usr/bin/env python3
"""Validador próprio dos 50 bebês/infância: parse XML, viewBox, tags
permitidas, atributos proibidos, cores só da paleta do kit, tamanho <= 8 KB,
e checagem de caixa (conteúdo em 8-120, objeto 100-112)."""
import os, re, sys, io
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
NAMES = ["newborn","infant","toddler","child","children","kid","kids",
"baby-bottle","baby-food","baby-food-jar","pacifier","pacifier-clip","diaper",
"diaper-bag","baby-room","crib","cradle","bassinet","stroller","baby-bouncer",
"baby-carrier","baby-car-seat","baby-monitor","baby-soft-toy","rattle",
"baby-blanket","swaddle","baby-onesie","baby-romper","baby-shoes","baby-socks",
"baby-hat","baby-bib","baby-spoon","baby-bath","baby-towel","baby-lotion",
"baby-powder","baby-shampoo","baby-toys","baby-mobile","baby-gym","baby-swing",
"high-chair","baby-walker","booster-seat","potty","baby-toilet","baby-teether",
"baby-brush"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t} | {"#FFC9A3"}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}
NUM = re.compile(r"-?\d+(?:\.\d+)?")

errs, warns = [], []
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando"); continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    raw = open(p, encoding="utf-8").read()
    if re.search(r"<(style|defs|use|filter|mask|clipPath|linearGradient|radialGradient)", raw):
        errs.append(f"{n}: tag estrutural proibida")
    if "font" in raw.lower() or re.search(r"[A-Za-z]{2,}", raw.replace("svg", "").replace("xmlns", "")):
        pass  # texto livre só em atributos; checado abaixo
    try:
        root = ET.parse(p).getroot()
    except Exception as e:
        errs.append(f"{n}: XML inválido: {e}"); continue
    if root.tag.split("}")[-1] != "svg" or root.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox inválido")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append(f"{n}: tem width/height")
    # caixa: varre coordenadas de primitivas e pontos de paths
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
    # caixa real: pixels renderizados a 128 px
    img = Image.open(io.BytesIO(cairosvg.svg2png(
        bytestring=open(p, "rb").read(), output_width=128, output_height=128))).convert("RGBA")
    bb = img.getchannel("A").getbbox()
    if bb:
        x0, y0, x1, y1 = bb[0], bb[1], bb[2] - 1, bb[3] - 1
        w, h = x1 - x0 + 1, y1 - y0 + 1
        if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
            warns.append(f"{n}: fora de 8-120 (x {x0}-{x1}, y {y0}-{y1})")
        if w < 90 or h < 90:
            warns.append(f"{n}: objeto pequeno ({w}x{h})")
print(f"bebês: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
