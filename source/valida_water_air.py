#!/usr/bin/env python3
"""Validador próprio dos 50 de transporte aquático e aéreo (Expansão 2):
parse XML, viewBox, tags permitidas, atributos proibidos, cores só da
paleta do kit, tamanho <= 8 KB, sem texto/fontes. Também relata o bbox
aproximado do conteúdo (a partir dos números dos atributos/d)."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
NAMES = ["cruise-ship", "ferry", "yacht", "speedboat", "jet-ski", "canoe",
"kayak", "raft", "rowboat", "gondola", "hovercraft", "hydrofoil", "tugboat",
"cargo-ship", "container-ship", "oil-tanker", "fishing-boat", "pirate-ship",
"viking-ship", "warship", "battleship", "aircraft-carrier", "seaplane", "jet",
"jet-fighter", "glider", "hang-glider", "paraglider", "parachute", "skydiving",
"blimp", "zeppelin", "airship", "drone-delivery", "cargo-plane",
"passenger-plane", "private-jet", "biplane", "paper-plane", "airport",
"airport-tower", "control-tower", "runway", "radar-tower", "lighthouse",
"buoy", "anchor", "anchor-chain", "sail", "sail-mast"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}
BAD_WORDS = ("<text", "<style", "<defs", "<use", "gradient", "font", "transform")

errs, warns = [], []
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando"); continue
    raw = open(p, encoding="utf-8").read()
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    for w in BAD_WORDS:
        if w in raw.lower():
            errs.append(f"{n}: conteúdo proibido: {w}")
    try:
        root = ET.parse(p).getroot()
    except Exception as e:
        errs.append(f"{n}: XML inválido: {e}"); continue
    if root.tag.split("}")[-1] != "svg" or root.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox inválido")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append(f"{n}: tem width/height")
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
    # bbox real: renderiza a 128 e mede o canal alfa
    try:
        import io as _io
        import cairosvg
        from PIL import Image as _Image
        img = _Image.open(_io.BytesIO(cairosvg.svg2png(
            bytestring=open(p, "rb").read(), output_width=128,
            output_height=128))).convert("RGBA")
        alpha = img.getchannel("A")
        box = alpha.getbbox()
        if box is None:
            errs.append(f"{n}: SVG vazio ao renderizar")
        else:
            x0, y0, x1, y1 = box
            w, h = x1 - x0, y1 - y0
            if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
                warns.append(f"{n}: bbox real fora de 8-120: x {x0}-{x1} y {y0}-{y1}")
            if max(w, h) < 88 or max(w, h) > 114:
                warns.append(f"{n}: maior dimensão real {max(w, h)} (esperado ~100-112)")
    except Exception as e:
        errs.append(f"{n}: falha ao renderizar bbox: {e}")
print(f"water-air: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
