#!/usr/bin/env python3
"""Validador próprio dos 50 de fantasia: parse XML, viewBox, tags permitidas,
atributos proibidos, cores só da paleta do kit, tamanho <= 8 KB.
Aviso (não erro): bbox do conteúdo fora de 8-120 ou objeto menor que 100
no maior eixo (regra do objeto apertado)."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK
sys.path.insert(0, os.path.dirname(__file__))
from icons_fantasy import FANTASY

BASE = os.path.dirname(__file__)
NAMES = [n for n, _ in FANTASY]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
    {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon", "title"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity", "stroke-opacity"}

# ---- bbox: coordenadas de path d (pula raios de arco) e de atributos cx/cy/x/y
PARAMS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}

def path_points(d):
    pts = []
    toks = re.findall(r"[MLHVC SQT AZmlhvc sqt az]|-?\d+(?:\.\d+)?", d)
    cmd = None
    i = 0
    nums = []
    # tokeniza em comandos e números
    items = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
    idx = 0
    cur = None
    buf = []
    def flush():
        nonlocal buf
        if cur is None:
            return
        npar = PARAMS[cur.upper()]
        if npar == 0:
            return
        k = 0
        while k + npar <= len(buf):
            grp = buf[k:k + npar]
            if cur.upper() == "A":
                pts.append((float(grp[5]), float(grp[6])))
            elif cur.upper() == "H":
                pass  # sem o outro eixo, não dá para posicionar
            elif cur.upper() == "V":
                pass
            else:
                for j in range(0, npar, 2):
                    pts.append((float(grp[j]), float(grp[j + 1])))
            k += npar
        buf = []
    for it in items:
        if re.fullmatch(r"[A-Za-z]", it):
            flush()
            cur = it
        else:
            buf.append(it)
    flush()
    return pts

errs, warns = [], []
for n in NAMES:
    p = os.path.join(BASE, "svg", n + ".svg")
    if not os.path.exists(p):
        errs.append(f"{n}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{n}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as e:
        errs.append(f"{n}: XML inválido: {e}")
        continue
    if root.tag.split("}")[-1] != "svg" or root.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{n}: viewBox inválido")
    if "width" in root.attrib or "height" in root.attrib:
        errs.append(f"{n}: tem width/height")
    pts = []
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
        if t == "line":
            if el.get("x1") is not None:
                pts.append((float(el.get("x1")), float(el.get("y1"))))
                pts.append((float(el.get("x2")), float(el.get("y2"))))
        if t == "circle":
            if el.get("cx") is not None:
                r = float(el.get("r", 0))
                cx, cy = float(el.get("cx")), float(el.get("cy"))
                pts.append((cx - r, cy - r))
                pts.append((cx + r, cy + r))
        if t == "ellipse":
            if el.get("cx") is not None:
                rx, ry = float(el.get("rx", 0)), float(el.get("ry", 0))
                cx, cy = float(el.get("cx")), float(el.get("cy"))
                pts.append((cx - rx, cy - ry))
                pts.append((cx + rx, cy + ry))
        if t == "rect":
            if el.get("x") is not None:
                pts.append((float(el.get("x")), float(el.get("y"))))
                pts.append((float(el.get("x")) + float(el.get("width")),
                            float(el.get("y")) + float(el.get("height"))))
        if t == "path" and el.get("d"):
            pts.extend(path_points(el.get("d")))
        if t == "polygon" and el.get("points"):
            nums = [float(v) for v in el.get("points").replace(",", " ").split()]
            pts.extend(zip(nums[::2], nums[1::2]))
        if t == "polyline" and el.get("points"):
            nums = [float(v) for v in el.get("points").replace(",", " ").split()]
            pts.extend(zip(nums[::2], nums[1::2]))
    xs = [x for x, y in pts if x is not None]
    ys = [y for x, y in pts if y is not None]
    if xs and ys:
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        # faixa 6-122: conteúdo em 8-120 + margem do traço (sw 6 = 3 px)
        if x0 < 6 or x1 > 122 or y0 < 6 or y1 > 122:
            warns.append(f"{n}: bbox fora de 8-120: x {x0:.0f}-{x1:.0f} y {y0:.0f}-{y1:.0f}")
        if max(x1 - x0, y1 - y0) < 100:
            warns.append(f"{n}: objeto pequeno: {x1-x0:.0f}x{y1-y0:.0f}")
print(f"fantasy: {len(NAMES)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for e in errs:
    print("ERRO", e)
for w in warns:
    print("AVISO", w)
sys.exit(1 if errs else 0)
