#!/usr/bin/env python3
"""Validador próprio dos 50 ícones-fonte de religião/espiritualidade.
Confere: XML válido, viewBox, tags e atributos proibidos, cores na paleta
fechada de kit.py, tamanho ≤ 8 KB, todo <line> com fill="none",
conteúdo dentro de x/y 8-120 (bbox aproximada por números do SVG)."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
SVG = os.path.join(BASE, "svg")
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

NAMES = ["cross", "crucifix", "church", "cathedral", "chapel", "steeple",
         "bell-tower", "altar-candle", "rosary", "prayer-beads", "bible",
         "hymn-book", "chalice", "communion", "host", "incense", "censer",
         "dove", "olive-branch", "star-of-david", "menorah", "dreidel",
         "torah", "synagogue", "kippah", "mosque", "minaret", "dome",
         "crescent", "quran", "prayer-mat", "tasbih", "kaaba", "hajj",
         "temple", "pagoda", "shrine", "torii", "buddha", "lotus",
         "prayer-wheel", "mandala", "om", "chakra", "yin-yang",
         "meditation", "monk", "nun", "priest", "halo"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
          {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
FORBIDDEN = {"style", "defs", "use", "filter", "mask", "clipPath",
             "linearGradient", "radialGradient", "image", "text"}
NUM = re.compile(r"-?\d+(?:\.\d+)?")

def tag(e):
    return e.tag.split("}")[-1]

errs = []
for name in NAMES:
    p = os.path.join(SVG, name + ".svg")
    if not os.path.exists(p):
        errs.append(f"{name}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"{name}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"{name}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"{name}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{name}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"{name}: atributo {dim} presente")
    for el in root.iter():
        t = tag(el)
        if t in FORBIDDEN or t not in OK_TAGS:
            errs.append(f"{name}: tag proibida <{t}>")
        for a in el.attrib:
            if a in ("filter", "mask", "clip-path", "opacity",
                     "fill-opacity", "stroke-opacity", "style") or "href" in a:
                errs.append(f"{name}: atributo proibido {a}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"{name}: <line> sem fill=\"none\"")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c and c not in ("none", "transparent"):
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"{name}: cor inválida em {kind}: {c}")
                elif c not in PALETTE:
                    errs.append(f"{name}: cor fora da paleta ({kind}): {c}")
    # bbox aproximada: coordenadas explícitas + pares de path (parse por comando)
    raw = open(p, encoding="utf-8").read()
    xs, ys = [], []
    for m in re.finditer(r'\b(?:x1|x2|x|cx)="(-?[\d.]+)"', raw):
        xs.append(float(m.group(1)))
    for m in re.finditer(r'\b(?:y1|y2|y|cy)="(-?[\d.]+)"', raw):
        ys.append(float(m.group(1)))
    for m in re.finditer(r'\bpoints="([^"]+)"', raw):
        for pair in m.group(1).split():
            a, b = pair.split(",")
            xs.append(float(a)); ys.append(float(b))
    # parse de path: só os pares (x,y) de cada comando; em A, só o ponto final
    for m in re.finditer(r'\bd="([^"]+)"', raw):
        d = m.group(1)
        toks = re.findall(r"[MLHVCSQTAZ]|-?[\d.]+", d)
        i = 0
        while i < len(toks):
            t = toks[i]
            if t in "MLHVCSQTAZ":
                cmd = t; i += 1
                nums = []
                while i < len(toks) and toks[i] not in "MLHVCSQTAZ":
                    nums.append(float(toks[i])); i += 1
                if cmd in "ML":
                    xs.extend(nums[0::2]); ys.extend(nums[1::2])
                elif cmd == "H":
                    xs.extend(nums)
                elif cmd == "V":
                    ys.extend(nums)
                elif cmd in "CS":
                    xs.extend(nums[0::2]); ys.extend(nums[1::2])
                elif cmd in "QT":
                    xs.extend(nums[0::2]); ys.extend(nums[1::2])
                elif cmd == "A":
                    for k in range(5, len(nums), 7):
                        xs.append(nums[k]); ys.append(nums[k + 1])
            else:
                i += 1
    # raios de círculos/elipses estendem o bbox
    for m in re.finditer(r'<circle[^>]*cx="(-?[\d.]+)"[^>]*cy="(-?[\d.]+)"[^>]*r="(-?[\d.]+)"', raw):
        cx, cy, r = map(float, m.groups())
        xs += [cx - r, cx + r]; ys += [cy - r, cy + r]
    for m in re.finditer(r'<ellipse[^>]*cx="(-?[\d.]+)"[^>]*cy="(-?[\d.]+)"[^>]*rx="(-?[\d.]+)"[^>]*ry="(-?[\d.]+)"', raw):
        cx, cy, rx, ry = map(float, m.groups())
        xs += [cx - rx, cx + rx]; ys += [cy - ry, cy + ry]
    if xs and (min(xs) < 7.5 or max(xs) > 120.5):
        errs.append(f"{name}: bbox x fora de 8-120 ({min(xs)}..{max(xs)})")
    if ys and (min(ys) < 7.5 or max(ys) > 120.5):
        errs.append(f"{name}: bbox y fora de 8-120 ({min(ys)}..{max(ys)})")

done = [n for n in NAMES if os.path.exists(os.path.join(SVG, n + ".svg"))]
print(f"religion: {len(done)}/50 SVG | {len(errs)} erro(s)")
for line in errs:
    print("ERRO ", line)
sys.exit(1 if errs else 0)
