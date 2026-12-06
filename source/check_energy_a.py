#!/usr/bin/env python3
"""Validador do lote energia-A: XML, viewBox, tags, cores, tamanho, bbox alfa."""
import os, re, io, sys
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image

BASE = os.path.dirname(__file__)
NAMES = ["solar-panel", "solar-cell", "wind-turbine", "windmill-energy",
         "hydro-power", "dam", "geothermal", "battery-storage",
         "battery-charge", "battery-full", "battery-low", "plug-socket",
         "power-plug", "power-line", "power-tower", "transformer",
         "generator", "fuel", "fuel-pump", "gas-station", "oil-barrel",
         "oil-drop", "coal", "nuclear", "nuclear-plant"]

PALETTE = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1",
           "#5B7CFA", "#3F5BD6", "#BBCBFF", "#F25C66", "#CC3A47", "#FFB3B8",
           "#FFC53D", "#E6A010", "#FFE59A", "#35C98A", "#1F9E69", "#A6F0CC",
           "#FF8A3D", "#DB6A1F", "#FFC9A3", "#9B6BFF", "#7447D6", "#D6C2FF",
           "#2BC4E0", "#1799B3", "#A5EBF7", "#FF74B1", "#D9508E", "#FFC2DD"}
ALLOWED = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title"}
FORBIDDEN = ["style", "defs", "use", "filter", "mask", "clip-path",
             "gradient", "opacity", "transform"]  # width/height: só na raiz <svg>

fails = 0
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    errs = []
    raw = open(p, encoding="utf-8").read()
    if os.path.getsize(p) > 8192:
        errs.append(f"tamanho {os.path.getsize(p)} > 8192")
    raw_notitle = re.sub(r"<title>.*?</title>", "", raw)
    for f in FORBIDDEN:
        if f in raw_notitle:
            errs.append(f"proibido: {f}")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        print(f"{n}: XML INVALIDO {e}")
        fails += 1
        continue
    ns = "{http://www.w3.org/2000/svg}"
    if root.tag != ns + "svg" or root.get("viewBox") != "0 0 128 128":
        errs.append("viewBox errado")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append("svg raiz com width/height")
    for el in root.iter():
        tag = el.tag.replace(ns, "")
        if tag not in ALLOWED:
            errs.append(f"tag {tag}")
        if tag == "line" and el.get("fill") != "none":
            errs.append("line sem fill=none")
        if tag == "title":
            continue
    for c in re.findall(r"#[0-9A-Fa-f]{6}", raw):
        if c.upper() != c or c not in PALETTE:
            errs.append(f"cor fora da paleta: {c}")
    if '="#"' in raw or "stroke=\"#\"" in raw:
        errs.append("cor invalida '#' solto (fill/stroke quebrado)")
    for attr in re.findall(r'(?:fill|stroke)="([^"]*)"', raw):
        if attr not in PALETTE and attr != "none":
            errs.append(f"atributo de cor invalido: {attr!r}")
    # bbox alfa (render 128 px, limiar alfa > 10)
    png = cairosvg.svg2png(bytestring=open(p, "rb").read(),
                            output_width=128, output_height=128)
    img = Image.open(io.BytesIO(png)).convert("RGBA")
    alpha = img.split()[3]
    bbox = alpha.getbbox()  # qualquer alfa > 0; usa limiar via point
    mask = alpha.point(lambda a: 255 if a > 10 else 0)
    bbox = mask.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        w, h = x1 - x0, y1 - y0
        if not (100 <= w <= 112):
            errs.append(f"largura bbox {w} ({x0}..{x1})")
        if not (100 <= h <= 112):
            errs.append(f"altura bbox {h} ({y0}..{y1})")
        if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
            errs.append(f"bbox fora de 8..120: {bbox}")
    else:
        errs.append("imagem vazia")
    status = "OK " if not errs else "FAIL"
    if errs:
        fails += 1
    print(f"{status} {n}: bbox={bbox} {' | '.join(errs)}")

print(f"\n{len(NAMES) - fails}/{len(NAMES)} OK")
sys.exit(1 if fails else 0)
