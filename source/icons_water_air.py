#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de TRANSPORTE AQUÁTICO E AÉREO (Expansão 2).
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def waves(y=108):
    """Ondas: Q explícitos de amplitude ±3 (nunca usam T, que estoura)."""
    c = FAM["ciano"][0]

    def wline(yy):
        d = f"M 12 {yy}"
        x, up = 12, True
        while x < 112:
            cy = yy - 6 if up else yy + 6
            d += f" Q {x+5} {cy} {x+10} {yy}"
            x += 10
            up = not up
        return path(d, "none", sw=4, stroke=c)

    p = [wline(y)]
    if y <= 100:
        p.append(wline(y + 10))
    return "".join(p)

def hull(x0, x1, yt, yb, base, shadow, light):
    """Casco trapezoidal: base, sombra inferior, luz, contorno."""
    d = f"M {x0} {yt} L {x1} {yt} L {x1-10} {yb} Q 64 {yb+4} {x0+10} {yb} Z"
    ym = (yt + yb) // 2 + 4
    ds = (f"M {x0+5} {ym} L {x1-5} {ym} L {x1-10} {yb} "
          f"Q 64 {yb+4} {x0+10} {yb} Z")
    return "".join([
        path_fill(d, base), path_fill(ds, shadow),
        light_line(x0 + 12, yt + 7, x0 + 30, yt + 7, light, sw=7),
        path(d, "none"),
    ])

def fus(cx, cy, rx, ry, base, shadow, light):
    """Fuselagem elíptica: base, sombra, luz, contorno."""
    return "".join([
        path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} "
                  f"A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", base),
        path_fill(f"M {cx-rx*0.72} {cy+ry*0.45} A {rx*0.72} {ry*0.32} 0 0 0 "
                  f"{cx+rx*0.72} {cy+ry*0.45} Z", shadow),
        light_line(round(cx - rx * 0.55), round(cy - ry * 0.45),
                   round(cx - rx * 0.2), round(cy - ry * 0.7), light, sw=7),
        path(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} "
             f"A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", "none"),
    ])

def ports(y, xs, fill=WHITE, r=4):
    return "".join(circ(x, y, r, fill, sw=4) for x in xs)

def wins(y, xs, w=12, h=10, fill=None):
    c = fill or FAM["azul"][0]
    return "".join(rect(x, y, w, h, 3, c, sw=4) for x in xs)

def dots(y, xs, r=3, fill=None):
    c = fill or FAM["azul"][0]
    return "".join(circ_fill(x, y, r, c) for x in xs)

# ---------------------------------------------------------------- 1 cruise-ship
def cruise_ship():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(52, 14, 18, 22, 4, v))
    p.append(rect(52, 14, 18, 22, 4, "none"))
    p.append(line(52, 22, 70, 22, OUTLINE))
    p.append(rect_fill(30, 36, 68, 16, 6, WHITE))
    p.append(rect(30, 36, 68, 16, 6, "none"))
    p.append(wins(40, [36, 52, 68, 84], w=10, h=8))
    p.append(rect_fill(22, 52, 84, 16, 6, WHITE))
    p.append(rect(22, 52, 84, 16, 6, "none"))
    p.append(wins(56, [28, 44, 60, 76, 90], w=10, h=8))
    p.append(hull(14, 114, 68, 102, b, bs, bl))
    p.append(ports(85, [28, 44, 60, 76, 92]))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 ferry
def ferry():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(84, 18, 14, 14, 4, o))
    p.append(rect(84, 18, 14, 14, 4, "none"))
    p.append(rect_fill(30, 30, 68, 12, 6, b))
    p.append(rect(30, 30, 68, 12, 6, "none"))
    p.append(rect_fill(20, 42, 88, 24, 8, WHITE))
    p.append(rect(20, 42, 88, 24, 8, "none"))
    p.append(wins(50, [28, 46, 64, 82], w=12, h=10))
    p.append(hull(16, 112, 66, 100, b, bs, bl))
    p.append(ports(83, [30, 48, 66, 84, 98]))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 yacht
def yacht():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(72, 62, 72, 14, OUTLINE, sw=6))
    p.append(polygon("76,18 76,58 108,58", WHITE))
    p.append(polygon("68,28 68,58 42,58", bl))
    p.append(rect_fill(48, 62, 34, 18, 6, WHITE))
    p.append(rect(48, 62, 34, 18, 6, "none"))
    p.append(rect(56, 68, 10, 8, 3, b, sw=4))
    p.append(hull(16, 112, 80, 104, WHITE, NEUTRAL_MID, WHITE))
    p.append(line(26, 90, 102, 90, b, sw=5))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 speedboat
def speedboat():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 12 76 L 112 76 L 100 96 Q 64 104 22 96 Z"
    ds = "M 20 86 L 104 86 L 100 96 Q 64 104 22 96 Z"
    p.append(path_fill(d, v))
    p.append(path_fill(ds, vs))
    p.append(light_line(24, 82, 42, 82, vl, sw=7))
    p.append(path(d, "none"))
    p.append(polygon("56,76 66,58 88,58 94,76", FAM["ciano"][2]))
    p.append(line(56, 76, 66, 58, OUTLINE))
    p.append(line(94, 76, 88, 58, OUTLINE))
    p.append(line(66, 58, 88, 58, OUTLINE))
    p.append(line(24, 88, 100, 88, WHITE, sw=4))
    p.append(circ_fill(16, 70, 4, FAM["ciano"][0]))
    p.append(circ_fill(14, 80, 3, FAM["ciano"][0]))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 jet-ski
def jet_ski():
    c, cs, cl = FAM["ciano"]
    p = []
    d = ("M 20 78 Q 20 64 36 64 L 88 64 Q 108 64 108 78 "
         "Q 108 88 92 88 L 32 88 Q 20 88 20 78 Z")
    p.append(path_fill(d, c))
    p.append(path_fill("M 24 82 Q 24 88 32 88 L 92 88 Q 104 88 104 82 Z", cs))
    p.append(light_line(30, 70, 46, 70, cl, sw=7))
    p.append(path(d, "none"))
    p.append(polygon("104,66 116,76 104,86", c))
    p.append(rect_fill(40, 50, 32, 14, 5, FAM["laranja"][0]))
    p.append(rect(40, 50, 32, 14, 5, "none", sw=4))
    p.append(line(82, 52, 96, 38, OUTLINE, sw=5))
    p.append(line(92, 42, 102, 34, OUTLINE, sw=5))
    p.append(circ_fill(14, 68, 4, c))
    p.append(circ_fill(14, 78, 3, c))
    p.append(waves(96))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 canoe
def canoe():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 12 74 L 116 74 L 104 90 Q 64 98 24 90 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 24 84 L 104 84 L 104 90 Q 64 98 24 90 Z", gs))
    p.append(light_line(24, 79, 42, 79, gl, sw=7))
    p.append(path(d, "none"))
    p.append(line(14, 74, 114, 74, OUTLINE))
    p.append(double_line(44, 26, 86, 76, o, w=8, ow=16))
    p.append(polygon("36,16 50,24 44,36 32,28", o))
    p.append(waves(102))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 kayak
def kayak():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    d = "M 22 78 L 106 78 L 98 90 Q 64 96 30 90 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 30 84 L 98 84 L 98 90 Q 64 96 30 90 Z", a_s))
    p.append(light_line(32, 82, 48, 82, a_l, sw=6))
    p.append(path(d, "none"))
    p.append('<ellipse cx="64" cy="76" rx="11" ry="5" fill="#1B2433"/>')
    p.append(double_line(18, 72, 110, 72, g, w=7, ow=15))
    p.append(polygon("12,66 22,72 12,78", g))
    p.append(polygon("116,66 106,72 116,78", g))
    p.append(waves(100))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 raft
def raft():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(line(64, 66, 64, 26, OUTLINE, sw=6))
    p.append(polygon("68,28 68,62 98,62", WHITE))
    p.append(line(68, 28, 68, 62, OUTLINE))
    p.append(line(68, 62, 98, 62, OUTLINE))
    for i, y in enumerate((66, 76, 86, 96)):
        fill = o if i % 2 == 0 else ol
        p.append(rect_fill(22, y, 84, 10, 5, fill))
        p.append(rect(22, y, 84, 10, 5, "none", sw=4))
    p.append(line(40, 66, 40, 106, OUTLINE))
    p.append(line(88, 66, 88, 106, OUTLINE))
    p.append(waves(112))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 rowboat
def rowboat():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(line(16, 36, 62, 80, OUTLINE, sw=5))
    p.append(line(112, 36, 66, 80, OUTLINE, sw=5))
    p.append(polygon("12,28 22,34 16,44", o))
    p.append(polygon("116,28 106,34 112,44", o))
    p.append(rect_fill(40, 68, 48, 8, 4, WHITE))
    p.append(rect(40, 68, 48, 8, 4, "none", sw=4))
    p.append(hull(16, 112, 76, 100, b, bs, bl))
    p.append(line(26, 86, 102, 86, WHITE, sw=4))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 gondola
def gondola():
    p = []
    p.append(line(88, 28, 98, 84, OUTLINE, sw=5))
    p.append(polygon("14,80 24,80 18,64", NEUTRAL_DARK))
    p.append(polygon("114,80 104,80 110,64", NEUTRAL_DARK))
    p.append(hull(18, 110, 80, 98, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(rect_fill(54, 70, 20, 9, 4, FAM["vermelho"][0]))
    p.append(rect(54, 70, 20, 9, 4, "none", sw=4))
    p.append(line(26, 88, 102, 88, WHITE, sw=4))
    p.append(waves(104))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 hovercraft
def hovercraft():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ(100, 44, 10, NEUTRAL_DARK))
    p.append(line(100, 36, 100, 52, OUTLINE, sw=4))
    p.append(line(92, 44, 108, 44, OUTLINE, sw=4))
    p.append(rect_fill(20, 52, 88, 26, 13, c))
    p.append(rect_fill(20, 66, 88, 12, 6, cs))
    p.append(light_line(30, 58, 48, 58, cl, sw=7))
    p.append(rect(20, 52, 88, 26, 13, "none"))
    p.append(wins(58, [30, 48, 66], w=12, h=10, fill=WHITE))
    d = "M 24 78 L 104 78 L 96 92 Q 64 98 32 92 Z"
    p.append(path_fill(d, cs))
    p.append(path(d, "none", sw=4))
    p.append(waves(104))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 hydrofoil
def hydrofoil():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(52, 36, 24, 16, 5, b))
    p.append(rect(52, 36, 24, 16, 5, "none"))
    p.append(rect(58, 41, 8, 7, 2, WHITE, sw=4))
    p.append(hull(22, 106, 52, 72, WHITE, NEUTRAL_MID, WHITE))
    p.append(line(44, 72, 36, 96, OUTLINE, sw=5))
    p.append(line(84, 72, 92, 96, OUTLINE, sw=5))
    p.append(line(26, 96, 52, 96, OUTLINE, sw=6))
    p.append(line(76, 96, 102, 96, OUTLINE, sw=6))
    p.append(waves(104))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 tugboat
def tugboat():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(56, 22, 20, 28, 5, NEUTRAL_DARK))
    p.append(rect_fill(56, 22, 20, 9, 5, a))
    p.append(rect(56, 22, 20, 28, 5, "none"))
    p.append(rect_fill(40, 50, 48, 24, 6, WHITE))
    p.append(rect(40, 50, 48, 24, 6, "none"))
    p.append(wins(57, [46, 62, 78], w=10, h=9))
    p.append(hull(14, 114, 74, 102, v, vs, vl))
    p.append(ports(88, [28, 46, 64, 82, 100]))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 cargo-ship
def cargo_ship():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(92, 36, 16, 44, 4, WHITE))
    p.append(rect(92, 36, 16, 44, 4, "none"))
    p.append(rect(96, 42, 8, 8, 2, FAM["azul"][0], sw=4))
    p.append(rect(96, 54, 8, 8, 2, FAM["azul"][0], sw=4))
    for (x, y, w, f) in [(24, 64, 20, g), (46, 64, 20, a), (68, 64, 20, v),
                          (34, 48, 20, o), (56, 48, 20, c)]:
        p.append(rect_fill(x, y, w, 16, 3, f))
        p.append(rect(x, y, w, 16, 3, "none", sw=4))
    p.append(hull(12, 116, 80, 106, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(line(22, 93, 106, 93, WHITE, sw=4))
    p.append(waves(112))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 container-ship
def container_ship():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    r, rs, rl = FAM["roxo"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(94, 40, 16, 42, 4, WHITE))
    p.append(rect(94, 40, 16, 42, 4, "none"))
    p.append(rect(98, 46, 8, 8, 2, b, sw=4))
    for (x, y, f) in [(18, 66, g), (38, 66, a), (58, 66, v),
                       (78, 66, o), (18, 50, r), (38, 50, c),
                       (58, 50, g), (78, 50, a)]:
        p.append(rect_fill(x, y, 18, 15, 3, f))
        p.append(rect(x, y, 18, 15, 3, "none", sw=4))
    p.append(hull(12, 116, 82, 108, b, bs, bl))
    p.append(line(22, 95, 106, 95, WHITE, sw=4))
    p.append(waves(112))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 oil-tanker
def oil_tanker():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(96, 52, 14, 32, 4, WHITE))
    p.append(rect(96, 52, 14, 32, 4, "none"))
    p.append(rect(100, 58, 7, 8, 2, FAM["azul"][0], sw=4))
    for (x, y) in [(28, 64), (50, 64), (72, 64)]:
        p.append(rect_fill(x, y, 16, 20, 4, WHITE))
        p.append(rect(x, y, 16, 20, 4, "none", sw=4))
    p.append(line(20, 76, 94, 76, OUTLINE, sw=4))
    p.append(hull(12, 116, 84, 108, v, vs, vl))
    p.append(line(22, 96, 106, 96, WHITE, sw=4))
    p.append(waves(112))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 fishing-boat
def fishing_boat():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(58, 54, 102, 18, OUTLINE, sw=5))
    p.append(line(102, 18, 102, 54, OUTLINE))
    p.append(path("M 102 54 Q 108 60 102 66", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(50, 54, 28, 22, 6, WHITE))
    p.append(rect(50, 54, 28, 22, 6, "none"))
    p.append(rect(56, 60, 10, 8, 3, b, sw=4))
    p.append(hull(18, 110, 76, 100, g, gs, gl))
    p.append(ports(88, [32, 50, 68, 86]))
    p.append(waves(108))
    p.append(sp(cx=18, cy=18))
    return "".join(p)

# ---------------------------------------------------------------- 18 pirate-ship
def pirate_ship():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(48, 78, 48, 24, OUTLINE, sw=6))
    p.append(line(82, 78, 82, 32, OUTLINE, sw=6))
    p.append(polygon("48,26 64,30 48,34", v))
    p.append(polygon("52,28 52,72 76,72", NEUTRAL_DARK))
    p.append(polygon("86,34 86,72 104,72", NEUTRAL_DARK))
    p.append(hull(16, 112, 78, 104, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(circ_fill(36, 90, 3, OUTLINE))
    p.append(circ_fill(56, 90, 3, OUTLINE))
    p.append(circ_fill(76, 90, 3, OUTLINE))
    p.append(circ_fill(96, 90, 3, OUTLINE))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 viking-ship
def viking_ship():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 30, 64, 80, OUTLINE, sw=6))
    p.append(rect_fill(44, 30, 40, 36, 4, v))
    p.append(rect_fill(54, 30, 8, 36, 0, WHITE))
    p.append(rect_fill(70, 30, 8, 36, 0, WHITE))
    p.append(rect(44, 30, 40, 36, 4, "none"))
    p.append(path_fill("M 20 78 Q 8 66 14 52 Q 26 58 26 74 Z", v))
    p.append(path("M 20 78 Q 8 66 14 52 Q 26 58 26 74 Z", "none", sw=4))
    p.append(circ_fill(19, 60, 2, WHITE))
    p.append(path_fill("M 108 78 Q 118 68 114 56 Q 104 62 104 74 Z", o))
    p.append(path("M 108 78 Q 118 68 114 56 Q 104 62 104 74 Z", "none", sw=4))
    p.append(hull(18, 110, 80, 102, o, os_, ol))
    for (x, f) in [(36, b), (56, a), (76, v), (94, b)]:
        p.append(circ(x, 90, 6, f, sw=4))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 warship
def warship():
    p = []
    p.append(line(64, 52, 64, 34, OUTLINE, sw=5))
    p.append(circ_fill(64, 30, 5, FAM["ciano"][0]))
    p.append(rect_fill(52, 52, 24, 26, 4, NEUTRAL_MID))
    p.append(rect(52, 52, 24, 26, 4, "none"))
    p.append(rect(58, 58, 9, 8, 2, FAM["azul"][0], sw=4))
    p.append(rect_fill(24, 64, 24, 14, 4, NEUTRAL_DARK))
    p.append(rect(24, 64, 24, 14, 4, "none", sw=4))
    p.append(line(46, 70, 68, 66, OUTLINE, sw=6))
    p.append(hull(14, 114, 78, 104, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(line(24, 91, 104, 91, WHITE, sw=4))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 battleship
def battleship():
    p = []
    p.append(line(64, 44, 64, 28, OUTLINE, sw=5))
    p.append(polygon("64,28 78,32 64,36", FAM["vermelho"][0]))
    p.append(rect_fill(56, 44, 14, 22, 4, NEUTRAL_MID))
    p.append(rect_fill(56, 44, 14, 7, 4, NEUTRAL_DARK))
    p.append(rect(56, 44, 14, 22, 4, "none"))
    for x in (22, 74):
        p.append(rect_fill(x, 66, 22, 14, 4, NEUTRAL_DARK))
        p.append(rect(x, 66, 22, 14, 4, "none", sw=4))
    p.append(line(44, 72, 62, 68, OUTLINE, sw=6))
    p.append(line(74, 72, 56, 68, OUTLINE, sw=6))
    p.append(hull(12, 116, 80, 106, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(line(22, 93, 106, 93, WHITE, sw=4))
    p.append(waves(112))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 aircraft-carrier
def aircraft_carrier():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(88, 30, 18, 28, 4, WHITE))
    p.append(rect(88, 30, 18, 28, 4, "none"))
    p.append(rect(92, 36, 10, 8, 2, b, sw=4))
    p.append(line(97, 30, 97, 20, OUTLINE, sw=5))
    p.append(circ_fill(97, 18, 3, FAM["vermelho"][0]))
    p.append(polygon("22,58 32,48 42,58", b))
    p.append(rect_fill(12, 58, 104, 10, 5, NEUTRAL_DARK))
    p.append(rect(12, 58, 104, 10, 5, "none"))
    p.append(line(20, 63, 108, 63, WHITE, sw=3))
    p.append(hull(16, 112, 68, 100, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.append(line(26, 84, 102, 84, WHITE, sw=4))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 seaplane
def seaplane():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("44,40 84,40 92,52 36,52", b))
    p.append(polygon("32,46 44,46 38,28 30,28", FAM["vermelho"][0]))
    p += [fus(64, 52, 34, 12, c, cs, cl)]
    p.append(dots(52, [44, 56, 68], r=3, fill=WHITE))
    p.append(line(98, 38, 98, 66, OUTLINE, sw=5))
    p.append(circ_fill(98, 52, 4, OUTLINE))
    p.append(line(44, 64, 44, 72, OUTLINE, sw=4))
    p.append(line(80, 64, 80, 72, OUTLINE, sw=4))
    for x in (36, 70):
        p.append(rect_fill(x, 72, 22, 8, 4, o))
        p.append(rect(x, 72, 22, 8, 4, "none", sw=4))
    p.append(waves(88))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 jet
def jet():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(10, 44, 22, 44, FAM["ciano"][0], sw=4))
    p.append(line(12, 58, 22, 58, FAM["ciano"][0], sw=4))
    p.append(polygon("28,50 40,50 32,30 24,30", FAM["vermelho"][0]))
    p.append(polygon("52,60 84,60 108,84 76,84", b))
    p += [fus(64, 56, 40, 11, WHITE, NEUTRAL_MID, WHITE)]
    p.append(polygon("100,48 116,56 100,64", b))
    p.append(dots(52, [44, 58, 72, 86]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 jet-fighter
def jet_fighter():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("20,60 12,64 20,68", o))
    p.append(polygon("30,56 44,56 36,36 28,36", FAM["vermelho"][0]))
    p.append(polygon("56,64 92,64 110,88 74,88", b))
    d = "M 20 64 L 64 50 L 108 56 L 116 60 L 108 64 L 64 70 Z"
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path_fill("M 20 64 L 64 66 L 108 64 L 64 70 Z", NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(polygon("66,52 82,54 78,60 64,58", FAM["ciano"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 glider
def glider():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(12, 44, 26, 44, FAM["ciano"][0], sw=4))
    p.append(line(10, 56, 22, 56, FAM["ciano"][0], sw=4))
    p.append(polygon("82,62 94,62 90,48 84,48", FAM["vermelho"][0]))
    p.append(polygon("12,56 116,56 108,68 20,68", WHITE))
    p += [fus(64, 68, 22, 9, b, bs, bl)]
    p.append(circ_fill(50, 66, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 hang-glider
def hang_glider():
    r, rs, rl = FAM["roxo"]
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("16,44 112,44 64,18", r))
    p.append(line(48, 44, 56, 72, OUTLINE, sw=5))
    p.append(line(80, 44, 72, 72, OUTLINE, sw=5))
    p.append(line(52, 72, 76, 72, OUTLINE, sw=5))
    p.append(circ_fill(64, 80, 7, o))
    p.append(circ(64, 80, 7, "none", sw=4))
    p.append(rect_fill(58, 88, 12, 16, 5, b))
    p.append(rect(58, 88, 12, 16, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 paraglider
def paraglider():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 18 58 Q 64 6 110 58 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 56 22 Q 64 14 72 22 L 70 58 L 58 58 Z", WHITE))
    p.append(path(d, "none"))
    p.append(path("M 40 34 Q 48 46 50 58", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 88 34 Q 80 46 78 58", "none", sw=4, stroke=OUTLINE))
    p.append(line(34, 56, 58, 88, OUTLINE))
    p.append(line(94, 56, 70, 88, OUTLINE))
    p.append(line(64, 50, 64, 88, OUTLINE))
    p.append(circ_fill(64, 94, 7, ol))
    p.append(circ(64, 94, 7, "none", sw=4))
    p.append(rect_fill(56, 101, 16, 10, 4, b))
    p.append(rect(56, 101, 16, 10, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 parachute
def parachute():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 14 62 A 50 32 0 0 1 114 62 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 54 32 Q 64 28 74 32 L 72 62 L 56 62 Z", WHITE))
    p.append(path(d, "none"))
    p.append(path("M 36 40 Q 44 50 46 62", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 92 40 Q 84 50 82 62", "none", sw=4, stroke=OUTLINE))
    p.append(line(22, 62, 64, 92, OUTLINE))
    p.append(line(106, 62, 64, 92, OUTLINE))
    p.append(line(64, 62, 64, 92, OUTLINE))
    p.append(circ_fill(64, 98, 7, o))
    p.append(circ(64, 98, 7, "none", sw=4))
    p.append(rect_fill(57, 105, 14, 11, 5, b))
    p.append(rect(57, 105, 14, 11, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 skydiving
def skydiving():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 34 34 Q 64 8 94 34 Z"
    p.append(path_fill(d, b))
    p.append(path(d, "none", sw=4))
    p.append(line(44, 32, 58, 52, OUTLINE))
    p.append(line(84, 32, 70, 52, OUTLINE))
    p.append(line(64, 28, 64, 52, OUTLINE))
    p.append(circ_fill(64, 58, 8, o))
    p.append(circ(64, 58, 8, "none", sw=4))
    p.append(rect_fill(57, 66, 14, 20, 6, v))
    p.append(rect(57, 66, 14, 20, 6, "none", sw=4))
    p.append(line(57, 70, 42, 58, OUTLINE, sw=5))
    p.append(line(71, 70, 86, 58, OUTLINE, sw=5))
    p.append(line(60, 86, 52, 102, OUTLINE, sw=5))
    p.append(line(68, 86, 76, 102, OUTLINE, sw=5))
    p.append(line(14, 46, 26, 46, FAM["ciano"][0], sw=4))
    p.append(line(102, 46, 114, 46, FAM["ciano"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 blimp
def blimp():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(16, 42, 16, 70, OUTLINE, sw=5))
    p.append(circ_fill(16, 56, 4, OUTLINE))
    p.append(polygon("102,40 116,28 116,52", FAM["vermelho"][0]))
    p.append(polygon("102,72 116,84 116,60", FAM["vermelho"][0]))
    p += [fus(62, 56, 48, 26, c, cs, cl)]
    p.append(path("M 22 58 Q 62 68 102 58", "none", sw=4, stroke=cs))
    p.append(rect_fill(46, 82, 32, 12, 5, WHITE))
    p.append(rect(46, 82, 32, 12, 5, "none", sw=4))
    p.append(rect(54, 86, 9, 6, 2, FAM["azul"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 zeppelin
def zeppelin():
    p = []
    p.append(polygon("108,44 116,32 116,52", FAM["vermelho"][0]))
    p.append(polygon("108,68 116,80 116,60", FAM["vermelho"][0]))
    p += [fus(64, 56, 52, 20, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)]
    p.append(line(40, 38, 40, 74, OUTLINE, sw=4))
    p.append(line(88, 38, 88, 74, OUTLINE, sw=4))
    p.append(rect_fill(52, 76, 24, 10, 4, WHITE))
    p.append(rect(52, 76, 24, 10, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 airship
def airship():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(polygon("24,40 12,28 12,50", FAM["rosa"][0]))
    p.append(line(110, 40, 110, 68, OUTLINE, sw=5))
    p.append(circ_fill(110, 54, 4, OUTLINE))
    p += [fus(64, 54, 44, 24, r, rs, rl)]
    p.append(path("M 26 56 Q 64 64 102 56", "none", sw=4, stroke=rs))
    p.append(rect_fill(44, 78, 40, 14, 6, WHITE))
    p.append(rect(44, 78, 40, 14, 6, "none"))
    p.append(wins(82, [50, 64, 76], w=9, h=7))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 drone-delivery
def drone_delivery():
    o, os_, ol = FAM["laranja"]
    p = []
    for (x, y) in [(28, 38), (100, 38), (28, 82), (100, 82)]:
        p.append(circ(x, y, 9, NEUTRAL_MID, sw=4))
        p.append(line(x - 13, y, x + 13, y, OUTLINE, sw=4))
    p.append(line(48, 56, 30, 42, OUTLINE, sw=5))
    p.append(line(80, 56, 98, 42, OUTLINE, sw=5))
    p.append(line(48, 64, 30, 78, OUTLINE, sw=5))
    p.append(line(80, 64, 98, 78, OUTLINE, sw=5))
    p.append(rect_fill(48, 52, 32, 16, 8, NEUTRAL_DARK))
    p.append(rect(48, 52, 32, 16, 8, "none"))
    p.append(circ_fill(64, 60, 4, FAM["ciano"][0]))
    p.append(line(56, 68, 56, 84, OUTLINE))
    p.append(line(72, 68, 72, 84, OUTLINE))
    p.append(rect_fill(52, 84, 24, 18, 4, o))
    p.append(rect(52, 84, 24, 18, 4, "none", sw=4))
    p.append(line(64, 84, 64, 102, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 cargo-plane
def cargo_plane():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("24,48 36,48 28,28 20,28", FAM["vermelho"][0]))
    p.append(polygon("96,48 116,58 96,68", b))
    p.append(rect_fill(20, 48, 78, 20, 10, WHITE))
    p.append(rect_fill(20, 60, 78, 8, 4, NEUTRAL_MID))
    p.append(rect(20, 48, 78, 20, 10, "none"))
    p.append(line(84, 50, 84, 66, OUTLINE))
    p.append(dots(56, [30, 42, 54, 66]))
    p.append(polygon("48,68 84,68 100,92 64,92", b))
    p.append(circ_fill(70, 86, 7, NEUTRAL_DARK))
    p.append(circ(70, 86, 7, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 passenger-plane
def passenger_plane():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("26,50 38,50 30,30 22,30", FAM["vermelho"][0]))
    p.append(polygon("50,62 86,62 106,88 70,88", b))
    p += [fus(64, 56, 42, 12, WHITE, NEUTRAL_MID, WHITE)]
    p.append(polygon("102,50 116,56 102,62", b))
    p.append(rect_fill(28, 57, 72, 5, 2, b))
    p.append(dots(50, [40, 54, 68, 82, 94]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 private-jet
def private_jet():
    r, rs, rl = FAM["roxo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("30,52 42,52 34,34 26,34", r))
    p.append(polygon("54,62 88,62 104,84 72,84", r))
    p += [fus(64, 58, 36, 10, WHITE, NEUTRAL_MID, WHITE)]
    p.append(polygon("96,52 114,58 96,64", b))
    p.append(dots(54, [46, 60, 74, 86]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 biplane
def biplane():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("32,56 46,56 40,40 30,40", o))
    p.append(polygon("28,42 82,42 78,50 32,50", a))
    p.append(polygon("46,74 96,74 92,82 50,82", a))
    p.append(line(52, 50, 52, 74, OUTLINE))
    p.append(line(76, 50, 76, 74, OUTLINE))
    p += [fus(62, 64, 30, 10, v, vs, vl)]
    p.append(circ_fill(48, 62, 3, WHITE))
    p.append(line(102, 48, 102, 80, OUTLINE, sw=5))
    p.append(circ_fill(102, 64, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 paper-plane
def paper_plane():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(10, 44, 22, 44, FAM["ciano"][0], sw=4))
    p.append(line(12, 82, 24, 82, FAM["ciano"][0], sw=4))
    p.append(polygon("16,40 112,64 16,88 40,64", WHITE))
    p.append(polygon("40,64 112,64 16,88", bl))
    p.append(line(16, 40, 40, 64, OUTLINE))
    p.append(line(40, 64, 112, 64, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 airport
def airport():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path_fill("M 16 64 Q 52 44 88 64 Z", b))
    p.append(path("M 16 64 Q 52 44 88 64 Z", "none"))
    p.append(rect_fill(16, 64, 72, 40, 8, WHITE))
    p.append(rect(16, 64, 72, 40, 8, "none"))
    p.append(wins(76, [24, 40, 56, 70], w=10, h=10))
    p.append(rect_fill(48, 88, 12, 16, 4, NEUTRAL_DARK))
    p.append(rect_fill(92, 24, 22, 14, 5, FAM["ciano"][0]))
    p.append(rect(92, 24, 22, 14, 5, "none", sw=4))
    p.append(rect_fill(96, 38, 14, 66, 4, NEUTRAL_MID))
    p.append(rect(96, 38, 14, 66, 4, "none"))
    p.append(line(12, 112, 116, 112, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 airport-tower
def airport_tower():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(64, 22, 64, 12, OUTLINE, sw=5))
    p.append(circ_fill(64, 12, 3, FAM["vermelho"][0]))
    p.append(rect_fill(38, 22, 52, 24, 8, c))
    p.append(rect(38, 22, 52, 24, 8, "none"))
    p.append(wins(28, [44, 58, 72], w=9, h=10, fill=WHITE))
    p.append(rect_fill(52, 46, 24, 58, 6, NEUTRAL_MID))
    p.append(rect_fill(52, 66, 24, 8, 0, FAM["vermelho"][0]))
    p.append(rect(52, 46, 24, 58, 6, "none"))
    p.append(rect_fill(40, 104, 48, 10, 4, WHITE))
    p.append(rect(40, 104, 48, 10, 4, "none", sw=4))
    p.append(line(12, 114, 116, 114, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 control-tower
def control_tower():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path("M 54 18 Q 64 6 74 18", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 20, 64, 28, OUTLINE, sw=5))
    p.append(rect_fill(34, 28, 60, 26, 8, c))
    p.append(rect(34, 28, 60, 26, 8, "none"))
    p.append(wins(36, [40, 54, 68, 80], w=9, h=10, fill=WHITE))
    p.append(rect_fill(56, 54, 16, 50, 6, WHITE))
    p.append(rect_fill(56, 68, 16, 10, 0, FAM["vermelho"][0]))
    p.append(rect_fill(56, 88, 16, 10, 0, FAM["vermelho"][0]))
    p.append(rect(56, 54, 16, 50, 6, "none"))
    p.append(rect_fill(42, 104, 44, 10, 4, NEUTRAL_MID))
    p.append(rect(42, 104, 44, 10, 4, "none", sw=4))
    p.append(line(12, 114, 116, 114, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 runway
def runway():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(polygon("44,16 84,16 116,112 12,112", NEUTRAL_DARK))
    p.append(rect_fill(60, 34, 8, 12, 2, WHITE))
    p.append(rect_fill(58, 58, 12, 14, 2, WHITE))
    p.append(rect_fill(56, 82, 16, 16, 2, WHITE))
    p.append(line(30, 100, 98, 100, WHITE, sw=4))
    p.append(circ_fill(30, 52, 3, a))
    p.append(circ_fill(98, 52, 3, a))
    p.append(circ_fill(24, 82, 3, a))
    p.append(circ_fill(104, 82, 3, a))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 radar-tower
def radar_tower():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path("M 88 22 Q 98 34 88 46", "none", sw=4, stroke=c))
    p.append(path("M 96 14 Q 112 34 96 54", "none", sw=4, stroke=c))
    p.append(circ(64, 36, 16, WHITE))
    p.append(line(64, 36, 78, 24, c, sw=4))
    p.append(circ_fill(64, 36, 4, OUTLINE))
    d = "M 48 112 L 56 52 L 72 52 L 80 112 Z"
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(line(52, 92, 76, 92, OUTLINE))
    p.append(line(54, 72, 74, 72, OUTLINE))
    p.append(sp(cx=18, cy=18))
    return "".join(p)

# ---------------------------------------------------------------- 45 lighthouse
def lighthouse():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(46, 36, 30, 28, a, sw=4))
    p.append(line(82, 36, 98, 28, a, sw=4))
    p.append(line(46, 40, 32, 46, a, sw=4))
    p.append(line(82, 40, 96, 46, a, sw=4))
    p.append(polygon("48,28 78,28 64,16", v))
    p.append(rect_fill(50, 28, 28, 16, 4, NEUTRAL_DARK))
    p.append(rect_fill(56, 32, 16, 8, 2, a))
    p.append(rect(50, 28, 28, 16, 4, "none"))
    d = "M 48 104 L 56 44 L 72 44 L 80 104 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 54 60 L 74 60 L 75 72 L 53 72 Z", v))
    p.append(path_fill("M 51 84 L 77 84 L 79 96 L 49 96 Z", v))
    p.append(path(d, "none"))
    p.append(path_fill("M 36 104 L 92 104 L 100 114 L 28 114 Z", NEUTRAL_MID))
    p.append(path("M 36 104 L 92 104 L 100 114 L 28 114 Z", "none", sw=4))
    p.append(path("M 12 116 Q 22 112 32 116 Q 42 120 52 116 Q 62 112 72 116 "
                  "Q 82 120 92 116 Q 102 112 112 116",
                  "none", sw=4, stroke=FAM["ciano"][0]))
    p.append(sp(cx=18, cy=18))
    return "".join(p)

# ---------------------------------------------------------------- 46 buoy
def buoy():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 56, 64, 38, OUTLINE, sw=5))
    p.append(circ(64, 32, 7, a, sw=4))
    p.append(line(52, 30, 46, 24, a, sw=4))
    p.append(line(76, 30, 82, 24, a, sw=4))
    d = "M 44 96 L 52 56 L 76 56 L 84 96 Q 64 104 44 96 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 48 76 L 80 76 L 82 88 Q 64 94 46 88 Z", WHITE))
    p.append(light_line(52, 64, 62, 64, vl, sw=6))
    p.append(path(d, "none"))
    p.append(waves(108))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 anchor
def anchor():
    p = []
    p.append(circ(64, 20, 9, NEUTRAL_DARK))
    p.append(rect_fill(58, 29, 12, 66, 6, NEUTRAL_DARK))
    p.append(rect(58, 29, 12, 66, 6, "none"))
    p.append(rect_fill(40, 44, 48, 10, 5, NEUTRAL_DARK))
    p.append(rect(40, 44, 48, 10, 5, "none", sw=4))
    d = ("M 64 95 Q 38 95 30 72 L 42 68 Q 46 84 64 84 "
         "Q 82 84 86 68 L 98 72 Q 90 95 64 95 Z")
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path(d, "none"))
    p.append(polygon("24,58 40,64 30,78", NEUTRAL_DARK))
    p.append(polygon("104,58 88,64 98,78", NEUTRAL_DARK))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 anchor-chain
def anchor_chain():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ(30, 96, 12, WHITE, sw=5))
    p.append(circ(50, 76, 12, WHITE, sw=5))
    p.append(circ(70, 56, 12, FAM["amarelo"][2], sw=5))
    p.append(circ(90, 36, 12, WHITE, sw=5))
    p.append(circ(104, 18, 8, WHITE, sw=4))
    p.append(circ_fill(20, 108, 4, OUTLINE))
    p.append(line(20, 108, 12, 116, OUTLINE, sw=4))
    p.append(sp(cx=18, cy=52))
    return "".join(p)

# ---------------------------------------------------------------- 49 sail
def sail():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(64, 20, 64, 92, OUTLINE, sw=6))
    p.append(polygon("68,24 68,88 108,88", WHITE))
    p.append(polygon("60,36 60,88 30,88", FAM["ciano"][2]))
    p.append(line(70, 62, 98, 62, FAM["vermelho"][0], sw=5))
    p.append(line(30, 88, 108, 88, OUTLINE, sw=5))
    p.append(hull(28, 100, 92, 104, b, bs, bl))
    p.append(waves(110))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 sail-mast
def sail_mast():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("64,14 84,19 64,24", FAM["vermelho"][0]))
    p.append(line(64, 14, 64, 104, OUTLINE, sw=6))
    p.append(line(34, 34, 94, 34, OUTLINE, sw=5))
    p.append(line(40, 58, 88, 58, OUTLINE, sw=5))
    p.append(rect_fill(38, 36, 52, 8, 4, WHITE))
    p.append(rect(38, 36, 52, 8, 4, "none", sw=4))
    p.append(rect_fill(44, 60, 40, 8, 4, WHITE))
    p.append(rect(44, 60, 40, 8, 4, "none", sw=4))
    p.append(line(64, 16, 34, 102, OUTLINE))
    p.append(line(64, 16, 94, 102, OUTLINE))
    p.append(hull(34, 94, 100, 110, b, bs, bl))
    p.append(sp())
    return "".join(p)

WATER_AIR = [
    ("cruise-ship", cruise_ship), ("ferry", ferry), ("yacht", yacht),
    ("speedboat", speedboat), ("jet-ski", jet_ski), ("canoe", canoe),
    ("kayak", kayak), ("raft", raft), ("rowboat", rowboat), ("gondola", gondola),
    ("hovercraft", hovercraft), ("hydrofoil", hydrofoil), ("tugboat", tugboat),
    ("cargo-ship", cargo_ship), ("container-ship", container_ship),
    ("oil-tanker", oil_tanker), ("fishing-boat", fishing_boat),
    ("pirate-ship", pirate_ship), ("viking-ship", viking_ship),
    ("warship", warship), ("battleship", battleship),
    ("aircraft-carrier", aircraft_carrier), ("seaplane", seaplane),
    ("jet", jet), ("jet-fighter", jet_fighter), ("glider", glider),
    ("hang-glider", hang_glider), ("paraglider", paraglider),
    ("parachute", parachute), ("skydiving", skydiving), ("blimp", blimp),
    ("zeppelin", zeppelin), ("airship", airship),
    ("drone-delivery", drone_delivery), ("cargo-plane", cargo_plane),
    ("passenger-plane", passenger_plane), ("private-jet", private_jet),
    ("biplane", biplane), ("paper-plane", paper_plane), ("airport", airport),
    ("airport-tower", airport_tower), ("control-tower", control_tower),
    ("runway", runway), ("radar-tower", radar_tower), ("lighthouse", lighthouse),
    ("buoy", buoy), ("anchor", anchor), ("anchor-chain", anchor_chain),
    ("sail", sail), ("sail-mast", sail_mast),
]

if __name__ == "__main__":
    assert len(WATER_AIR) == 50, len(WATER_AIR)
    for name, fn in WATER_AIR:
        save(name, fn())
