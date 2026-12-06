#!/usr/bin/env python3
"""Validador próprio — Expansão 2, BRINQUEDOS metade A (25 ícones).
Confere: XML válido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho ≤ 8 KB, bbox do conteúdo em 8..120 e largura/altura 100..112
(em ao menos uma dimensão). Uso: python3 check_toys_a.py"""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["teddy-bear", "plush-bunny", "doll", "doll-house", "robot-toy",
         "toy-car", "toy-train", "toy-plane", "toy-boat", "toy-block",
         "alphabet-blocks", "building-blocks", "wooden-blocks", "kite",
         "kite-diamond", "balloon-toy", "balloon-animal", "bubble",
         "bubble-bath", "bubble-wand", "soap-bubbles", "jump-rope-toy",
         "hula-hoop", "yo-yo", "spinning-top"]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

def tag(e):
    return e.tag.split("}")[-1]

import math

TOKEN = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|-?\d*\.?\d+(?:[eE][-+]?\d+)?")

def _bez(p0, p1, p2, p3, n=16):
    out = []
    for k in range(n + 1):
        t = k / n
        mt = 1 - t
        out.append((mt**3*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t**3*p3[0],
                    mt**3*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t**3*p3[1]))
    return out

def _quad(p0, p1, p2, n=16):
    out = []
    for k in range(n + 1):
        t = k / n
        mt = 1 - t
        out.append((mt*mt*p0[0] + 2*mt*t*p1[0] + t*t*p2[0],
                    mt*mt*p0[1] + 2*mt*t*p1[1] + t*t*p2[1]))
    return out

def _arc(p0, rx, ry, rot, large, sweep, p1, n=24):
    # endpoint -> center (SVG spec), amostra o arco
    if rx == 0 or ry == 0 or p0 == p1:
        return [p1]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(rot)
    dx = (p0[0] - p1[0]) / 2
    dy = (p0[1] - p1[1]) / 2
    x1p = math.cos(phi)*dx + math.sin(phi)*dy
    y1p = -math.sin(phi)*dx + math.cos(phi)*dy
    lam = (x1p/rx)**2 + (y1p/ry)**2
    if lam > 1:
        s = math.sqrt(lam); rx *= s; ry *= s
    num = rx*rx*ry*ry - rx*rx*y1p*y1p - ry*ry*x1p*x1p
    den = rx*rx*y1p*y1p + ry*ry*x1p*x1p
    co = math.sqrt(max(0, num / den)) if den else 0
    if large == sweep:
        co = -co
    cxp = co*rx*y1p/ry
    cyp = -co*ry*x1p/rx
    cx = math.cos(phi)*cxp - math.sin(phi)*cyp + (p0[0]+p1[0])/2
    cy = math.sin(phi)*cxp + math.cos(phi)*cyp + (p0[1]+p1[1])/2
    def ang(ux, uy, vx, vy):
        d = (ux*vx + uy*vy) / (math.hypot(ux, uy)*math.hypot(vx, vy))
        a = math.degrees(math.acos(max(-1, min(1, d))))
        return -a if ux*vy - uy*vx < 0 else a
    t1 = ang(1, 0, (x1p-cxp)/rx, (y1p-cyp)/ry)
    dt = ang((x1p-cxp)/rx, (y1p-cyp)/ry, (-x1p-cxp)/rx, (-y1p-cyp)/ry)
    if not sweep and dt > 0:
        dt -= 360
    if sweep and dt < 0:
        dt += 360
    out = []
    for k in range(n + 1):
        a = math.radians(t1 + dt*k/n)
        out.append((cx + rx*math.cos(a)*math.cos(phi) - ry*math.sin(a)*math.sin(phi),
                    cy + rx*math.cos(a)*math.sin(phi) + ry*math.sin(a)*math.cos(phi)))
    return out

def path_points(d):
    """Amostra os pontos reais de um path (sem pontos de controle nem flags)."""
    toks = TOKEN.findall(d or "")
    pts, i = [], 0
    cur = (0.0, 0.0); start = (0.0, 0.0)
    cmd = None; prev_c = None; prev_q = None
    def num():
        nonlocal i
        v = float(toks[i]); i += 1; return v
    def rel(pt, rel_):
        return (pt[0] + cur[0], pt[1] + cur[1]) if rel_ else pt
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
        if cmd is None:
            break
        rel_ = cmd.islower(); c = cmd.upper()
        if c == "M":
            p = rel((num(), num()), rel_); cur = p; start = p; pts.append(p)
            cmd = "L" if not rel_ else "l"
        elif c == "L":
            p = rel((num(), num()), rel_); cur = p; pts.append(p)
        elif c == "H":
            p = (cur[0] + num(), cur[1]) if rel_ else (num(), cur[1])
            cur = p; pts.append(p)
        elif c == "V":
            p = (cur[0], cur[1] + num()) if rel_ else (cur[0], num())
            cur = p; pts.append(p)
        elif c == "C":
            c1 = rel((num(), num()), rel_); c2 = rel((num(), num()), rel_)
            p = rel((num(), num()), rel_)
            pts += _bez(cur, c1, c2, p); prev_c = c2; prev_q = None; cur = p
        elif c == "S":
            c1 = (2*cur[0]-prev_c[0], 2*cur[1]-prev_c[1]) if prev_c else cur
            c2 = rel((num(), num()), rel_); p = rel((num(), num()), rel_)
            pts += _bez(cur, c1, c2, p); prev_c = c2; prev_q = None; cur = p
        elif c == "Q":
            c1 = rel((num(), num()), rel_); p = rel((num(), num()), rel_)
            pts += _quad(cur, c1, p); prev_q = c1; prev_c = None; cur = p
        elif c == "T":
            c1 = (2*cur[0]-prev_q[0], 2*cur[1]-prev_q[1]) if prev_q else cur
            p = rel((num(), num()), rel_)
            pts += _quad(cur, c1, p); prev_q = c1; prev_c = None; cur = p
        elif c == "A":
            rx, ry, rot = num(), num(), num()
            large, sweep = int(num()), int(num())
            p = rel((num(), num()), rel_)
            pts += _arc(cur, rx, ry, rot, large, sweep, p)
            prev_c = prev_q = None; cur = p
        elif c == "Z":
            cur = start; pts.append(start)
            prev_c = prev_q = None
    return pts

def geom_bbox(root):
    """BBox geométrica (sem expansão de traço) de todas as formas."""
    xs, ys = [], []
    for el in root.iter():
        t = tag(el); a = el.attrib
        if t == "circle":
            cx, cy, r = float(a["cx"]), float(a["cy"]), float(a["r"])
            xs += [cx - r, cx + r]; ys += [cy - r, cy + r]
        elif t == "ellipse":
            cx, cy = float(a["cx"]), float(a["cy"])
            rx, ry = float(a["rx"]), float(a["ry"])
            xs += [cx - rx, cx + rx]; ys += [cy - ry, cy + ry]
        elif t == "rect":
            x, y = float(a["x"]), float(a["y"])
            xs += [x, x + float(a["width"])]; ys += [y, y + float(a["height"])]
        elif t == "line":
            xs += [float(a["x1"]), float(a["x2"])]
            ys += [float(a["y1"]), float(a["y2"])]
        elif t in ("polyline", "polygon"):
            v = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", a.get("points", ""))]
            xs += [min(v[0::2]), max(v[0::2])]; ys += [min(v[1::2]), max(v[1::2])]
        elif t == "path":
            pp = path_points(a.get("d", ""))
            if pp:
                xs += [min(p[0] for p in pp), max(p[0] for p in pp)]
                ys += [min(p[1] for p in pp), max(p[1] for p in pp)]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None

def bbox_png(p):
    import io
    import cairosvg
    from PIL import Image
    data = open(p, "rb").read()
    img = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=data, output_width=128, output_height=128))).convert("RGBA")
    return img.getchannel("A").getbbox()

errs = []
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
    bb = geom_bbox(root)
    if bb:
        x0, y0, x1, y1 = bb
        w, h = x1 - x0, y1 - y0
        if x0 < 8 or y0 < 8 or x1 > 120 or y1 > 120:
            errs.append(f"ERRO {name}: bbox geom fora de 8..120: "
                        f"x {x0:.0f}..{x1:.0f} y {y0:.0f}..{y1:.0f}")
        if not (100 <= w <= 112 or 100 <= h <= 112):
            errs.append(f"AVISO {name}: nenhuma dimensão em 100..112 "
                        f"(w={w:.0f} h={h:.0f})")
    pb = bbox_png(p)
    if pb and (pb[0] < 2 or pb[1] < 2 or pb[2] > 126 or pb[3] > 126):
        errs.append(f"AVISO {name}: bbox pintada sai muito do quadro: {pb}")

print(f"TOYS-A: {len(NAMES)} ícones | {len(errs)} problema(s)")
for line in errs:
    print(line)
sys.exit(1 if any(l.startswith("ERRO") for l in errs) else 0)
