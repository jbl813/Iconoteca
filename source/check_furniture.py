#!/usr/bin/env python3
"""Validador próprio da Iconoteca (source) — MÓVEIS E DECORAÇÃO:
parse XML, viewBox, tags e atributos proibidos, paleta fechada de kit.py,
tamanho <= 8 KB, sem width/height, sem texto, e coordenadas explícitas
dentro de 8-120 (aviso) / 0-128 (erro)."""
import os, re, sys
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
             "stroke-opacity"}
COORD_ATTRS = {"cx", "cy", "x", "y", "x1", "y1", "x2", "y2"}

errs, warns = [], []


def tag(e):
    return e.tag.split("}")[-1]


def walk(el, key, inh):
    t = tag(el)
    if t not in OK_TAGS:
        errs.append(f"ERRO {key}: tag proibida <{t}>")
    for a in el.attrib:
        if "href" in a or a in BAD_ATTRS or a == "style":
            errs.append(f"ERRO {key}: atributo proibido {a}")
    if t == "line" and el.attrib.get("fill", "none") != "none":
        errs.append(f"ERRO {key}: <line> sem fill=\"none\"")
    for a in COORD_ATTRS:
        if a in el.attrib:
            try:
                v = float(el.attrib[a])
            except ValueError:
                continue
            if v < 0 or v > 128:
                errs.append(f"ERRO {key}: coordenada {a}={v} fora de 0-128")
            elif v < 8 or v > 120:
                warns.append(f"AVISO {key}: coordenada {a}={v} fora de 8-120")
    if t in ("circle", "ellipse"):
        for a in ("r", "rx", "ry"):
            if a in el.attrib and float(el.attrib[a]) < 3:
                warns.append(f"AVISO {key}: {a}={el.attrib[a]} detalhe < 6 px")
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
    for ch in el:
        walk(ch, key, cur)


def main():
    # só os 50 de móveis: o diretório svg/ é compartilhado com outras
    # categorias desenhadas em paralelo por outros agentes.
    from icons_furniture import ICONS
    names = [n for n, _ in ICONS]
    for key in names:
        p = os.path.join(SVG_DIR, key + ".svg")
        if not os.path.exists(p):
            errs.append(f"ERRO {key}: arquivo ausente")
            continue
        if os.path.getsize(p) > 8192:
            errs.append(f"ERRO {key}: SVG grande ({os.path.getsize(p)} bytes)")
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
                errs.append(f"ERRO {key}: atributo {dim} proibido")
        if re.search(r"<(text|style|defs|use|filter|mask|clipPath)", ET.tostring(root).decode()):
            errs.append(f"ERRO {key}: tag proibida (text/style/defs/use/...)")
        walk(root, key, {})
    print(f"Iconoteca furniture: {len(names)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
    for line in errs[:60] + warns[:40]:
        print(line)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
