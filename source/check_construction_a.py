#!/usr/bin/env python3
"""Validador proprio - CONSTRUCAO CIVIL parte A (25 icones, Expansao 2).
Confere: XML valido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho <= 8 KB, sem texto/fontes. Uso: python3 check_construction_a.py"""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM
from icons_construction_a import CONSTRUCTION_A, EXISTING

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = [(n + "-construction") if n in EXISTING else n for n, _ in CONSTRUCTION_A]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity", "style", "transform"}
BAD_TEXT = re.compile(r"<(text|style|defs|use|font|image|a|script)\b", re.I)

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
    if BAD_TEXT.search(raw):
        errs.append(f"ERRO {name}: tag proibida (text/style/defs/use/font/image)")
    if "gradient" in raw.lower() or "url(" in raw.lower():
        errs.append(f"ERRO {name}: gradiente/url presente")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"ERRO {name}: XML invalido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"ERRO {name}: raiz nao e <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"ERRO {name}: viewBox deve ser '0 0 128 128'")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"ERRO {name}: {dim} nao deve existir")
    for m in re.finditer(r'(?:x|y|cx|cy|r|rx|ry|width|height)="(-?\d+(?:\.\d+)?)"', raw):
        v = float(m.group(1))
        if v < 0 or v > 128:
            warns.append(f"AVISO {name}: coordenada fora de 0..128: {m.group(0)}")
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append(f"ERRO {name}: tag proibida <{t}>")
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS:
                errs.append(f"ERRO {name}: atributo proibido {a}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"ERRO {name}: <line> sem fill='none'")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c in (None, "none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c.strip().upper()):
                errs.append(f"ERRO {name}: cor invalida em {kind}: {c}")
            elif c.strip().upper() not in P1:
                errs.append(f"ERRO {name}: cor fora da paleta ({kind}): {c}")

print(f"CONSTRUCTION_A: {len(NAMES)} icones | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print(line)
for line in warns:
    print(line)
sys.exit(1 if errs else 0)
