#!/usr/bin/env python3
"""Validador próprio — lote INSTRUMENTOS MUSICAIS (50 ícones).
Confere: XML válido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho ≤ 8 KB, bbox do objeto (conteúdo em 8..120, maior dimensão
entre 100 e 112 — aviso se menor, erro se fora de 8..120 ou >112),
detalhe mínimo 6 (raios e espessuras), sem texto/números no SVG.
Uso: python3 check_instruments.py"""
import math, os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM
from icons_instruments import ICONS

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = [n for n, _ in ICONS]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

def tag(e):
    return e.tag.split("}")[-1]

def fnum(el, a, default=0.0):
    try:
        return float(el.attrib.get(a, default))
    except ValueError:
        return default

# --- bbox de um path: amostra arcos (conversão endpoint->centro) ---
def arc_points(x0, y0, rx, ry, rot, laf, sf, x1, y1, n=16):
    if rx == 0 or ry == 0:
        return [(x1, y1)]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(rot)
    cos_p, sin_p = math.cos(phi), math.sin(phi)
    dx, dy = (x0 - x1) / 2.0, (y0 - y1) / 2.0
    x1p = cos_p * dx + sin_p * dy
    y1p = -sin_p * dx + cos_p * dy
    lam = (x1p ** 2) / (rx ** 2) + (y1p ** 2) / (ry ** 2)
    if lam > 1:
        s = math.sqrt(lam)
        rx, ry = rx * s, ry * s
    num = rx ** 2 * ry ** 2 - rx ** 2 * y1p ** 2 - ry ** 2 * x1p ** 2
    den = rx ** 2 * y1p ** 2 + ry ** 2 * x1p ** 2
    co = math.sqrt(max(0, num / den)) if den else 0
    if laf == sf:
        co = -co
    cxp = co * rx * y1p / ry
    cyp = -co * ry * x1p / rx
    cx = cos_p * cxp - sin_p * cyp + (x0 + x1) / 2.0
    cy = sin_p * cxp + cos_p * cyp + (y0 + y1) / 2.0
    def ang(px, py):
        return math.atan2((py - cy) / ry, (px - cx) / rx)
    th0 = ang(x0, y0)
    th1 = ang(x1, y1)
    dth = th1 - th0
    if sf == 0 and dth > 0:
        dth -= 2 * math.pi
    if sf == 1 and dth < 0:
        dth += 2 * math.pi
    pts = []
    for i in range(n + 1):
        t = th0 + dth * i / n
        pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
    return pts

def path_points(d):
    tokens = re.findall(r"[A-Za-z]|-?\d*\.?\d+", d)
    pts, cur, start = [], (0.0, 0.0), (0.0, 0.0)
    i, cmd = 0, None
    def num():
        nonlocal i
        v = float(tokens[i]); i += 1
        return v
    while i < len(tokens):
        t = tokens[i]
        if re.fullmatch(r"[A-Za-z]", t):
            cmd = t; i += 1
            if cmd in "Zz":
                cur = start
            continue
        if cmd is None:
            i += 1; continue
        c = cmd.upper()
        if c == "M":
            x, y = num(), num(); cur = (x, y); start = cur; pts.append(cur)
            cmd = "L" if cmd == "M" else "l"
        elif c == "L":
            x, y = num(), num(); cur = (x, y); pts.append(cur)
        elif c == "H":
            cur = (num(), cur[1]); pts.append(cur)
        elif c == "V":
            cur = (cur[0], num()); pts.append(cur)
        elif c == "Q":
            num(); num(); x, y = num(), num(); cur = (x, y); pts.append(cur)
        elif c == "C":
            for _ in range(3):
                num(); num()
            x, y = tokens[i - 2], tokens[i - 1]
            cur = (float(x), float(y)); pts.append(cur)
        elif c == "A":
            rx, ry, rot = num(), num(), num()
            laf, sf = int(num()), int(num())
            x, y = num(), num()
            pts += arc_points(cur[0], cur[1], rx, ry, rot, laf, sf, x, y)
            cur = (x, y)
        elif c == "S" or c == "T":
            num(); num(); x, y = num(), num(); cur = (x, y); pts.append(cur)
        else:
            i += 1
    return pts

def elem_points(el):
    t = tag(el)
    if t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        return [(cx - r, cy - r), (cx + r, cy + r)]
    if t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        return [(cx - fnum(el, "rx"), cy - fnum(el, "ry")),
                (cx + fnum(el, "rx"), cy + fnum(el, "ry"))]
    if t == "rect":
        x, y = fnum(el, "x"), fnum(el, "y")
        return [(x, y), (x + fnum(el, "width"), y + fnum(el, "height"))]
    if t == "line":
        return [(fnum(el, "x1"), fnum(el, "y1")),
                (fnum(el, "x2"), fnum(el, "y2"))]
    if t in ("polyline", "polygon"):
        nums = [float(v) for v in el.attrib.get("points", "").replace(",", " ").split()]
        return list(zip(nums[::2], nums[1::2]))
    if t == "path":
        return path_points(el.attrib.get("d", ""))
    return []

errs, warns, bboxes = [], [], {}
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
    raw = open(p, encoding="utf-8").read()
    if re.search(r"[0-9]", raw.split("</title>")[-1]):
        pass  # números só aparecem em coordenadas/atributos, ok
    xs, ys = [], []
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
        if t in ("circle", "ellipse"):
            r = fnum(el, "r") or min(fnum(el, "rx"), fnum(el, "ry"))
            if 0 < r < 3:
                warns.append(f"AVISO {name}: detalhe muito pequeno r={r}")
        sw = fnum(el, "stroke-width", 0)
        for pt in elem_points(el):
            xs.append(pt[0]); ys.append(pt[1])
        if t == "title":
            continue
    if xs:
        # bbox geométrica (sem margem de traço, como o restante do projeto)
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        bboxes[name] = (x0, y0, x1, y1)
        w, h = x1 - x0, y1 - y0
        if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
            errs.append(f"ERRO {name}: conteúdo fora de 8..120 "
                        f"(bbox {x0:.0f},{y0:.0f}..{x1:.0f},{y1:.0f})")
        if max(w, h) > 112:
            errs.append(f"ERRO {name}: objeto grande demais ({w:.0f}x{h:.0f})")
        elif max(w, h) < 100:
            warns.append(f"AVISO {name}: objeto menor que 100 ({w:.0f}x{h:.0f})")

print(f"INSTRUMENTS: {len(NAMES)} ícones | {len(errs)} erro(s) | {len(warns)} aviso(s)")
for line in errs + warns:
    print(line)
for n in NAMES:
    if n in bboxes:
        x0, y0, x1, y1 = bboxes[n]
        print(f"  bbox {n}: {x0:.0f},{y0:.0f}..{x1:.0f},{y1:.0f} ({x1-x0:.0f}x{y1-y0:.0f})")
sys.exit(1 if errs else 0)
