#!/usr/bin/env python3
"""Validador próprio da ICONOTECA (tech): parse XML, viewBox, tags,
atributos proibidos, paleta fechada do kit, tamanho <= 8 KB."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

P1 = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
     {"#" + c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
# Só os 50 da lista tech (o diretório svg/ é compartilhado com outras
# categorias da ICONOTECA, desenhadas em paralelo por outros agentes).
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "icons_tech", os.path.join(BASE, "icons_tech.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
NAMES = [n for n, _ in _mod.ICONS]

errs, warns = [], []

def tag(e):
    return e.tag.split("}")[-1]

def walk(el, key, inh):
    t = tag(el)
    if t not in OK_TAGS:
        errs.append(f"ERRO {key}: tag proibida <{t}>")
    for a in el.attrib:
        if "href" in a or a in ("filter", "mask", "clip-path", "opacity",
                               "fill-opacity", "stroke-opacity"):
            errs.append(f"ERRO {key}: atributo proibido {a}")
    cur = dict(inh)
    for k, v in el.attrib.items():
        if k in ("fill", "stroke"):
            cur[k] = v.strip().upper() if v.startswith("#") else v.strip().lower()
    if t in ("path", "circle", "ellipse", "rect", "line", "polyline", "polygon"):
        for kind in ("fill", "stroke"):
            c = cur.get(kind, "#000000" if kind == "fill" else "none")
            if c in ("none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c):
                errs.append(f"ERRO {key}: cor inválida em {kind}: {c}")
            elif c not in P1:
                errs.append(f"ERRO {key}: cor fora da paleta ({kind}): {c}")

for name in NAMES:
    p = os.path.join(BASE, "svg", name + ".svg")
    if os.path.getsize(p) > 8192:
        errs.append(f"ERRO {name}: SVG grande ({os.path.getsize(p)} bytes)")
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
            errs.append(f"ERRO {name}: atributo {dim} proibido")
    walk(root, name, {})

print(f"ICONOTECA tech: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print(line)
sys.exit(1 if errs else 0)
