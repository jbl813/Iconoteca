#!/usr/bin/env python3
"""Validador próprio da Iconoteca — 50 ícones de JARDIM E FAZENDA (source).
Parse XML, viewBox, tags e atributos proibidos, paleta fechada de kit.py,
tamanho <= 8 KB, sem width/height, todo <line> com fill="none",
1 faísca amarela (#FFE59A) por ícone e coordenadas dentro de 0..128."""
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
SVG_DIR = os.path.join(BASE, "svg")
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity", "style"}
NUM_RE = re.compile(r"-?\d+(?:\.\d+)?")

errs, warns = [], []


def tag(e):
    return e.tag.split("}")[-1]


def walk(el, key, inh):
    t = tag(el)
    if t not in OK_TAGS:
        errs.append(f"ERRO {key}: tag proibida <{t}>")
    for a in el.attrib:
        if "href" in a or a in BAD_ATTRS:
            errs.append(f"ERRO {key}: atributo proibido {a}")
    cur = dict(inh)
    for k, v in el.attrib.items():
        if k in ("fill", "stroke"):
            cur[k] = v.strip().upper() if v.startswith("#") else v.strip().lower()
    if t in OK_TAGS - {"svg", "title", "desc", "g"}:
        for kind in ("fill", "stroke"):
            c = cur.get(kind, "#000000" if kind == "fill" else "none")
            if c in ("none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c):
                errs.append(f"ERRO {key}: cor inválida em {kind}: {c}")
            elif c not in PALETTE:
                errs.append(f"ERRO {key}: cor fora da paleta ({kind}): {c}")
    if t == "line" and el.attrib.get("fill") != "none":
        errs.append(f"ERRO {key}: <line> sem fill=\"none\"")
    for ch in el:
        walk(ch, key, cur)


def main():
    from icons_garden import ICONS
    names = [n for n, _ in ICONS]
    for key in names:
        p = os.path.join(SVG_DIR, key + ".svg")
        if not os.path.exists(p):
            errs.append(f"ERRO {key}: arquivo ausente")
            continue
        size = os.path.getsize(p)
        if size > 8192:
            errs.append(f"ERRO {key}: SVG grande ({size} bytes)")
        with open(p, encoding="utf-8") as f:
            raw = f.read()
        if "#FFE59A" not in raw:
            errs.append(f"ERRO {key}: sem faísca amarela (#FFE59A)")
        # ignora a URL do xmlns (contém "2000") e os códigos hex de cor
        scan = raw.replace('xmlns="http://www.w3.org/2000/svg"', "")
        scan = re.sub(r"#[0-9A-Fa-f]{6}", "", scan)
        for m in NUM_RE.finditer(scan):
            v = float(m.group(0))
            if v < 0 or v > 128:
                errs.append(f"ERRO {key}: coordenada fora de 0..128: {v}")
                break
        try:
            root = ET.parse(p).getroot()
        except Exception as ex:
            errs.append(f"ERRO {key}: XML inválido: {ex}")
            continue
        if tag(root) != "svg":
            errs.append(f"ERRO {key}: raiz não é <svg>")
            continue
        if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
            errs.append(f"ERRO {key}: viewBox errado")
        for dim in ("width", "height"):
            if dim in root.attrib:
                errs.append(f"ERRO {key}: <svg> não pode ter {dim}")
        walk(root, key, {})
    print(f"Iconoteca garden: {len(names)}/50 SVG | {len(errs)} erro(s) | "
          f"{len(warns)} aviso(s)")
    for line in errs[:60] + warns[:20]:
        print(line)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
