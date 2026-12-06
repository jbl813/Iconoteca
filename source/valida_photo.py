#!/usr/bin/env python3
"""Validador próprio dos 50 photo: parse XML, viewBox, tags permitidas,
atributos proibidos, cores só da paleta do kit, tamanho <= 8 KB."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
NAMES = ["photo", "photo-frame", "photo-album", "photo-print", "polaroid", "polaroid-camera", "camera-lens", "camera-flash", "camera-tripod", "tripod", "lens", "lens-cap", "aperture", "shutter", "focus", "focus-ring", "zoom", "zoom-lens", "selfie", "selfie-stick", "portrait", "portrait-frame", "landscape-photo", "night-photo", "panorama", "timelapse", "darkroom", "photo-studio", "studio-light", "softbox", "reflector", "drone-camera", "action-camera", "helmet-camera", "dashcam", "security-camera", "cctv", "cinema", "cinema-screen", "cinema-seat", "projector", "projector-screen", "popcorn-bucket", "ticket-cinema", "film-reel", "film-strip", "film-director", "film-crew", "award-statue", "red-carpet"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}

errs = []
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando"); continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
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
print(f"photo: {len(NAMES)}/50 SVG | {len(errs)} erro(s)")
for e in errs:
    print("ERRO", e)
sys.exit(1 if errs else 0)
