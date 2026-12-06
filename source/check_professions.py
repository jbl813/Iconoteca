#!/usr/bin/env python3
"""Validador proprio dos 50 icones-fonte de profissoes restantes (nao usar
valida.py do Discord: ele tem KEYS fixas). Confere: XML valido, viewBox,
tags e atributos proibidos, cores na paleta fechada de kit.py, tamanho <= 8 KB,
geometria dentro de 8..120 e presenca de 1 faisca amarela por icone."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.dirname(__file__)
SVG = os.path.join(BASE, "svg")
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM, OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK

NAMES = ["astronomer", "geologist", "archaeologist", "historian",
         "librarian", "archivist", "curator", "photographer",
         "videographer", "designer", "architect", "carpenter",
         "electrician", "plumber", "mechanic", "blacksmith",
         "jeweler", "tailor", "barber", "hairdresser",
         "makeup-artist", "nail-technician", "masseuse", "physiotherapist",
         "pharmacist", "dentist", "optometrist", "veterinarian",
         "zoologist", "botanist", "marine-biologist", "meteorologist",
         "co-pilot", "flight-attendant", "captain", "fisherman",
         "hunter", "ranger", "lifeguard", "security-guard",
         "detective", "spy", "lawyer", "notary",
         "accountant", "banker", "cashier", "shopkeeper",
         "florist", "baker"]
PALETTE = {OUTLINE, WHITE, NEUTRAL_LIGHT, NEUTRAL_MID, NEUTRAL_DARK} | \
          {c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
FORBIDDEN = {"style", "defs", "use", "filter", "mask", "clipPath",
             "linearGradient", "radialGradient", "image", "text"}
NUM = re.compile(r"-?\d+(?:\.\d+)?")

def tag(e):
    return e.tag.split("}")[-1]

def fnum(el, a, default=0.0):
    try:
        return float(el.attrib.get(a, default))
    except ValueError:
        return default

errs, warns = [], []

def bbox(el, name):
    """Confere a geometria do elemento dentro de 8..120 (coordenadas,
    sem contar o sangramento do traco)."""
    t = tag(el)
    pts = []
    if t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        pts = [(cx - r, cy - r), (cx + r, cy + r)]
    elif t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        pts = [(cx - fnum(el, "rx"), cy - fnum(el, "ry")),
               (cx + fnum(el, "rx"), cy + fnum(el, "ry"))]
    elif t == "rect":
        x, y = fnum(el, "x"), fnum(el, "y")
        pts = [(x, y), (x + fnum(el, "width"), y + fnum(el, "height"))]
    elif t == "line":
        pts = [(fnum(el, "x1"), fnum(el, "y1")), (fnum(el, "x2"), fnum(el, "y2"))]
    elif t in ("polyline", "polygon"):
        ns = [float(v) for v in NUM.findall(el.attrib.get("points", ""))]
        pts = list(zip(ns[0::2], ns[1::2]))
    elif t == "path":
        d = el.attrib.get("d", "")
        # maquina de estados simples: coleta os pontos de cada comando
        toks = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
        cmd, cur, nums = None, (0.0, 0.0), []
        def flush():
            nonlocal nums, cur
            if cmd == "M" or cmd == "L":
                for i in range(0, len(nums) - 1, 2):
                    pts.append((nums[i], nums[i + 1]))
                    cur = (nums[i], nums[i + 1])
            elif cmd == "H":
                for v in nums:
                    pts.append((v, cur[1]))
                    cur = (v, cur[1])
            elif cmd == "V":
                for v in nums:
                    pts.append((cur[0], v))
                    cur = (cur[0], v)
            elif cmd == "Q":
                for i in range(0, len(nums) - 1, 2):
                    pts.append((nums[i], nums[i + 1]))
                if len(nums) >= 4:
                    cur = (nums[-2], nums[-1])
            elif cmd == "C":
                for i in range(0, len(nums) - 1, 2):
                    pts.append((nums[i], nums[i + 1]))
                if len(nums) >= 6:
                    cur = (nums[-2], nums[-1])
            elif cmd == "A":
                for i in range(0, len(nums) - 6, 7):
                    pts.append((nums[i + 5], nums[i + 6]))
                    cur = (nums[i + 5], nums[i + 6])
            nums = []
        for tok in toks:
            if tok.isalpha():
                flush()
                cmd = tok.upper()
            else:
                nums.append(float(tok))
        flush()
    for (x, y) in pts:
        if x < 8 or x > 120 or y < 8 or y > 120:
            errs.append(f"{name}: geometria fora de 8..120 em <{t}> ({x:g},{y:g})")
            return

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
        errs.append(f"{name}: XML invalido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"{name}: raiz nao e <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"{name}: viewBox errado")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"{name}: atributo {dim} presente")
    raw = open(p, encoding="utf-8").read()
    # 1 faisca amarela: estrela de 4 pontas com fill #FFE59A
    sparks = raw.count('fill="#FFE59A"')
    if sparks != 1:
        errs.append(f"{name}: {sparks} faiscas amarelas (esperado 1)")
    for el in root.iter():
        t = tag(el)
        if t in FORBIDDEN or t not in OK_TAGS:
            errs.append(f"{name}: tag proibida <{t}>")
        for a in el.attrib:
            if a in ("filter", "mask", "clip-path", "opacity",
                     "fill-opacity", "stroke-opacity", "style") or "href" in a:
                errs.append(f"{name}: atributo proibido {a}")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c and c not in ("none", "transparent"):
                if not re.fullmatch(r"#[0-9A-F]{6}", c):
                    errs.append(f"{name}: cor invalida em {kind}: {c}")
                elif c not in PALETTE:
                    errs.append(f"{name}: cor fora da paleta ({kind}): {c}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"{name}: <line> sem fill=\"none\"")
        if t != "svg":
            bbox(el, name)

done = [n for n in NAMES if os.path.exists(os.path.join(SVG, n + ".svg"))]
print(f"professions: {len(done)}/50 SVG | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs:
    print("ERRO ", line)
for line in warns:
    print("AVISO", line)
sys.exit(1 if errs else 0)
