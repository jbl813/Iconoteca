#!/usr/bin/env python3
"""Validador proprio — lote MAR E PRAIA (50 icones).
Confere: XML valido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho <= 8 KB, sem texto/fontes. Uso: python3 check_sea.py"""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM
from icons_sea import ICONS

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = [n for n, _ in ICONS]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity", "style", "transform"}

def tag(e):
    return e.tag.split("}")[-1]

errs = []
for name in NAMES:
    p = os.path.join(BASE, "svg", name + ".svg")
    if not os.path.exists(p):
        errs.append("ERRO %s: SVG faltando" % name)
        continue
    if os.path.getsize(p) > 8192:
        errs.append("ERRO %s: SVG grande (%s bytes)" % (name, os.path.getsize(p)))
    raw = open(p, encoding="utf-8").read()
    if re.search(r"<(text|style|defs|use|filter|mask|clipPath|linearGradient|radialGradient)", raw):
        errs.append("ERRO %s: tag proibida (texto/style/defs/gradiente)" % name)
    body = re.sub(r"<title>[^<]*</title>", "", raw)
    if re.search(r"[a-zA-Z]{2,}", re.sub(r"<[^>]+>", "", body)):
        errs.append("ERRO %s: texto fora de tags?" % name)
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append("ERRO %s: XML invalido: %s" % (name, ex))
        continue
    if tag(root) != "svg":
        errs.append("ERRO %s: raiz nao e <svg>" % name)
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append("ERRO %s: viewBox deve ser '0 0 128 128'" % name)
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append("ERRO %s: %s nao deve existir" % (name, dim))
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append("ERRO %s: tag proibida <%s>" % (name, t))
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS:
                errs.append("ERRO %s: atributo proibido %s" % (name, a))
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append("ERRO %s: <line> sem fill='none'" % name)
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c in (None, "none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c.strip().upper()):
                errs.append("ERRO %s: cor invalida em %s: %s" % (name, kind, c))
            elif c.strip().upper() not in P1:
                errs.append("ERRO %s: cor fora da paleta (%s): %s" % (name, kind, c))

print("MAR E PRAIA: %s icones | %s erro(s)" % (len(NAMES), len(errs)))
for line in errs:
    print(line)
sys.exit(1 if errs else 0)
