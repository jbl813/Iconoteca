#!/usr/bin/env python3
"""Validador próprio dos 50 ícones de cripto (Expansão 2): parse XML,
viewBox, tags permitidas, atributos proibidos, cores só da paleta do kit,
tamanho <= 8 KB, sem substrings proibidas."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

BASE = os.path.dirname(__file__)
from icons_crypto import CRYPTO
NAMES = [n for n, _ in CRYPTO]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}
BAD_TEXT = ["<style", "<defs", "<use", "filter=", "mask=", "clip-path",
            "gradient", "opacity", "<text", "font-"]
# width=/height= fora: "stroke-width" e atributos width/height de <rect>
# são legítimos; o width/height do <svg> raiz já é checado abaixo.

def resolve(n):
    """Arquivo real do ícone: <nome>-crypto.svg quando o nome base já
    pertencia a outra expansão (não sobrescrito)."""
    pc = os.path.join(BASE, "svg", n + "-crypto.svg")
    return pc if os.path.exists(pc) else os.path.join(BASE, "svg", n + ".svg")

errs = []
for n in NAMES:
    p = resolve(n)
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando"); continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    raw = open(p, encoding="utf-8").read()
    for bad in BAD_TEXT:
        if bad in raw:
            errs.append(f"{n}: texto proibido {bad!r}")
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
print(f"cripto: {len(NAMES)}/50 SVG | {len(errs)} erro(s)")
for e in errs:
    print("ERRO", e)
sys.exit(1 if errs else 0)
