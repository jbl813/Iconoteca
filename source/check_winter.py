#!/usr/bin/env python3
"""Validador próprio — ESPORTES RADICAIS E INVERNO (50 ícones).
Confere: XML válido, viewBox 0 0 128 128, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho ≤ 8 KB, sem texto/fontes. Bônus: aviso se algum número de
coordenada sair de 8–120. Uso: python3 check_winter.py"""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["skier", "snow-skier", "ice-skater", "figure-skater", "hockey-player",
         "hockey-stick", "puck", "bobsled", "luge", "skeleton-sled",
         "curling-stone", "curling-broom", "ski-jump", "snowmobile", "snowshoe",
         "ice-climbing", "avalanche", "snow-cave", "igloo", "ice-fishing",
         "parka", "snow-pants", "ski-goggles", "ski-helmet", "ski-boots",
         "snowboard-boots", "bindings", "ski-lift", "gondola", "chairlift",
         "ski-pole", "ski-mask", "balaclava", "hand-warmer", "cocoa-mug",
         "hot-chocolate", "marshmallow", "hearth", "firewood", "log",
         "snow-plow", "salt-truck", "ice-scraper", "tire-chains", "winter-tires",
         "ice-rink", "zamboni", "speed-skater", "biathlon", "archery"]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}
COORD_ATTRS = {"cx", "cy", "x", "y", "x1", "y1", "x2", "y2", "r", "rx", "ry"}

def tag(e):
    return e.tag.split("}")[-1]

errs, warns = [], []
for name in NAMES:
    p = os.path.join(BASE, "svg", name + ".svg")
    if not os.path.exists(p):
        errs.append(f"ERRO {name}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"ERRO {name}: SVG grande ({os.path.getsize(p)} bytes)")
    raw = open(p, encoding="utf-8").read()
    if re.search(r"<(text|style|defs|use|filter|mask|clipPath|linearGradient|radialGradient)\b", raw):
        errs.append(f"ERRO {name}: tag proibida (texto/style/defs/gradiente)")
    if re.search(r"font|opacity", raw):
        errs.append(f"ERRO {name}: fonte/opacity presente")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"ERRO {name}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"ERRO {name}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"ERRO {name}: viewBox deve ser '0 0 128 128'")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"ERRO {name}: {dim} não deve existir")
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append(f"ERRO {name}: tag proibida <{t}>")
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS or a == "style":
                errs.append(f"ERRO {name}: atributo proibido {a}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"ERRO {name}: <line> sem fill='none'")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c in (None, "none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c.strip().upper()):
                errs.append(f"ERRO {name}: cor inválida em {kind}: {c}")
            elif c.strip().upper() not in P1:
                errs.append(f"ERRO {name}: cor fora da paleta ({kind}): {c}")
        # aviso de margem: coordenadas de caixa fora de 8–120
        for a, v in el.attrib.items():
            if a in COORD_ATTRS:
                try:
                    f = float(v)
                except ValueError:
                    continue
                if a in ("r", "rx", "ry"):
                    continue
                if f < 8 or f > 120:
                    warns.append(f"AVISO {name}: {t} {a}={v} fora de 8–120")
    # números dentro de d="..." e points="..." (ignora raios de arco)
    for m in re.finditer(r'(?:d|points)="([^"]+)"', raw):
        nums = [float(x) for x in re.findall(r"-?\d+\.?\d*", m.group(1))]
        for f in nums:
            if f < 0 or f > 128:
                warns.append(f"AVISO {name}: path/points com {f} fora de 0–128")

print(f"WINTER: {len(NAMES)} ícones | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print(line)
for line in warns:
    print(line)
sys.exit(1 if errs else 0)
