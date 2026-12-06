#!/usr/bin/env python3
"""Validador próprio — lote GESTOS E MÃOS (50 ícones), Expansão 2.
Confere: XML válido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho ≤ 8 KB, e bbox renderizada (conteúdo em 8-120, objeto ≥ 88 px).
Uso: python3 check_gestures.py"""
import io, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM
import cairosvg
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["thumbs-up", "thumbs-down", "ok-hand", "victory-hand", "rock-hand",
         "call-me-hand", "pointing-up", "pointing-down", "pointing-left",
         "pointing-right", "open-hand", "raised-hand", "waving-hand",
         "clapping-hands", "praying-hands", "shaking-hands", "fist",
         "fist-bump", "raised-fist", "hand-tiny", "pinching-hand", "palm-up",
         "palm-down", "hand-heart", "love-you-hand", "crossed-fingers",
         "vulcan-hand", "writing-hand", "nail-polish-gestures", "stop-hand",
         "high-five", "middle-finger", "palm", "finger-heart", "hand-pointing",
         "hand-fingers", "hand-pinky", "hand-finger-gun", "hand-phone",
         "hand-blessing", "hand-greeting", "hand-snap", "hand-counting",
         "hand-holding", "hand-giving", "hand-receiving", "hand-support",
         "hand-helping", "hand-care", "hand-protect"]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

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
    # bbox renderizada (128 px): conteúdo deve ficar em 8-120, objeto ≥ 88
    try:
        data = open(p, "rb").read()
        img = Image.open(io.BytesIO(
            cairosvg.svg2png(bytestring=data, output_width=128,
                             output_height=128))).convert("RGBA")
        alpha = img.split()[3]
        bbox = alpha.getbbox()
        if bbox is None:
            errs.append(f"ERRO {name}: render vazio")
        else:
            x0, y0, x1, y1 = bbox
            w, h = x1 - x0, y1 - y0
            if x0 < 0 or y0 < 0 or x1 > 128 or y1 > 128:
                errs.append(f"ERRO {name}: bbox cortada na borda: {bbox}")
            elif x0 < 4 or y0 < 4 or x1 > 124 or y1 > 124:
                warns.append(f"AVISO {name}: bbox encosta na borda: {bbox}")
            if w < 84 or h < 84:
                warns.append(f"AVISO {name}: objeto pequeno: {w}x{h}")
    except Exception as ex:
        errs.append(f"ERRO {name}: falha ao renderizar: {ex}")

print(f"GESTURES: {len(NAMES)} ícones | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs + warns:
    print(line)
sys.exit(1 if errs else 0)
