#!/usr/bin/env python3
"""Validador próprio da Iconoteca (não usa valida.py do Discord).
Confere: XML válido, viewBox, tags permitidas, atributos proibidos,
cores na paleta fechada de kit.py, tamanho ≤ 8 KB."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
NAMES = ["car", "bus", "bicycle", "airplane", "train", "boat", "truck",
         "motorcycle", "rocket", "helicopter", "tram", "taxi", "ambulance",
         "fire-truck", "tractor", "scooter", "skateboard", "sailboat",
         "submarine", "hot-air-balloon", "soccer-ball", "basketball",
         "tennis-ball", "baseball", "volleyball", "golf-ball", "trophy",
         "medal", "whistle", "dumbbell", "running-shoe", "swimming",
         "surfboard", "ski", "snowboard", "bowling", "dart-target",
         "boxing-glove", "yoga-mat", "jump-rope", "stopwatch", "scoreboard",
         "goal", "tennis-racket", "baseball-bat", "american-football",
         "rugby-ball", "shuttlecock", "chess-knight", "dice"]

sys.path.insert(0, os.path.join(BASE, "..", "..", "emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK}
for t in FAM.values():
    PALETTE.update(t)  # os hex de kit.py já incluem '#'
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

errs, warns = [], []

def tag(e):
    return e.tag.split("}")[-1]

for name in NAMES:
    p = os.path.join(BASE, "svg", name + ".svg")
    if not os.path.exists(p):
        errs.append(f"ERRO {name}: SVG faltando")
        continue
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
        errs.append(f"ERRO {name}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"ERRO {name}: atributo {dim} presente")
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append(f"ERRO {name}: tag proibida <{t}>")
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS or a == "style":
                errs.append(f"ERRO {name}: atributo proibido {a}")
            if a in ("fill", "stroke"):
                c = el.attrib[a].strip().upper()
                if c in ("NONE", "TRANSPARENT"):
                    continue
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"ERRO {name}: cor inválida em {a}: {c}")
                elif c not in PALETTE:
                    errs.append(f"ERRO {name}: cor fora da paleta ({a}): {c}")

print(f"Iconoteca transporte+esporte: {len(NAMES)} ícones | "
      f"{len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs[:40]:
    print(line)
sys.exit(1 if errs else 0)
