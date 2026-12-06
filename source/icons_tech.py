#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de TECNOLOGIA (source).
Estilo Pacote 1 Lineal Color, versão APERTADA (objeto 100-112).
Importa o kit de ~/workspace/emojis-p1/kit.py. Gera source/svg/<nome>.svg.
Camadas: base sem traço -> sombra -> luz -> contorno (fill none) ->
detalhes sw=4 -> 1 faísca amarela.
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def circle_icon(fill, shadow, light):
    return [circ_fill(64, 64, 52, fill),
            shadow_cap_circle(64, 64, 52, 84, shadow),
            light_line(34, 42, 50, 28, light, sw=10),
            circ(64, 64, 52, "none")]

def screen(x, y, w, h, fill, shadow, light, rx=10):
    """Retângulo de tela apertado com sombra inferior e luz."""
    return [rect_fill(x, y, w, h, rx, fill),
            rect_fill(x, y + h - 14, w, 14, 7, shadow),
            light_line(x + 10, y + 10, x + 26, y + 10, light, sw=7),
            rect(x, y, w, h, rx, "none")]

def gear_path(cx, cy, R, r, teeth=8):
    pts = []
    for i in range(teeth * 2):
        rad = R if i % 2 == 0 else r
        ang = math.radians(-90 + i * (180.0 / teeth))
        pts.append((round(cx + rad * math.cos(ang), 1),
                    round(cy + rad * math.sin(ang), 1)))
    return ("M " + " ".join(f"{x} {y}" for x, y in pts) + " Z")

# ---------------------------------------------------------------- 1 laptop
def laptop():
    b, bs, bl = FAM["azul"]
    p = screen(18, 20, 92, 60, b, bs, bl)
    p.append(line(30, 34, 78, 34, WHITE, sw=6))
    p.append(line(30, 48, 66, 48, WHITE, sw=6))
    p.append(line(30, 62, 56, 62, WHITE, sw=6))
    # base trapezoidal
    p.append(path_fill("M 12 86 L 116 86 L 106 104 H 22 Z", NEUTRAL_MID))
    p.append(path_fill("M 22 96 L 106 96 L 104 104 H 24 Z", NEUTRAL_DARK))
    p.append(path("M 12 86 L 116 86 L 106 104 H 22 Z", "none"))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 smartphone
def smartphone():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(38, 12, 52, 104, 12, r))
    p.append(rect_fill(38, 94, 52, 22, 10, rs))
    p.append(rect_fill(46, 26, 36, 66, 6, rl))
    p.append(light_line(46, 18, 58, 18, rl, sw=6))
    p.append(rect(38, 12, 52, 104, 12, "none"))
    p.append(line(56, 100, 72, 100, WHITE, sw=5))
    p.append(spark(106, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 tablet
def tablet():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(24, 16, 80, 96, 12, c))
    p.append(rect_fill(24, 96, 80, 16, 8, cs))
    p.append(rect_fill(32, 28, 64, 68, 6, cl))
    p.append(light_line(32, 22, 46, 22, cl, sw=6))
    p.append(rect(24, 16, 80, 96, 12, "none"))
    p.append(circ_fill(64, 104, 4, WHITE))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 4 smartwatch
def smartwatch():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(52, 10, 24, 108, 10, b))
    p.append(rect_fill(52, 94, 24, 24, 10, bs))
    p.append(rect_fill(26, 34, 76, 60, 14, NEUTRAL_LIGHT))
    p.append(rect_fill(26, 78, 76, 16, 8, NEUTRAL_MID))
    p.append(rect(26, 34, 76, 60, 14, "none"))
    p.append(line(64, 64, 64, 46, OUTLINE, sw=6))
    p.append(line(64, 64, 78, 70, OUTLINE, sw=6))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 camera
def camera():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(14, 40, 100, 56, 14, NEUTRAL_MID))
    p.append(rect_fill(14, 82, 100, 14, 7, NEUTRAL_DARK))
    p.append(rect_fill(46, 28, 36, 16, 8, NEUTRAL_DARK))
    p.append(light_line(24, 48, 38, 48, NEUTRAL_LIGHT, sw=7))
    p.append(rect(14, 40, 100, 56, 14, "none"))
    p.append(circ(64, 68, 24, b))
    p.append(circ(64, 68, 13, bl))
    p.append(circ_fill(64, 68, 6, WHITE))
    p.append(rect_fill(96, 48, 12, 8, 4, WHITE))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 6 headphones
def headphones():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(double_path("M 28 84 A 36 36 0 0 1 100 84", r, w=14, ow=24))
    p.append(rect_fill(16, 76, 24, 38, 10, r))
    p.append(rect_fill(88, 76, 24, 38, 10, r))
    p.append(rect_fill(16, 100, 24, 14, 7, rs))
    p.append(rect_fill(88, 100, 24, 14, 7, rs))
    p.append(rect(16, 76, 24, 38, 10, "none"))
    p.append(rect(88, 76, 24, 38, 10, "none"))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 7 keyboard
def keyboard():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(12, 36, 104, 56, 12, NEUTRAL_MID))
    p.append(rect_fill(12, 78, 104, 14, 7, NEUTRAL_DARK))
    p.append(light_line(22, 44, 36, 44, NEUTRAL_LIGHT, sw=6))
    p.append(rect(12, 36, 104, 56, 12, "none"))
    for row_y in (46, 60):
        for i in range(5):
            x = 22 + i * 18
            p.append(rect_fill(x, row_y, 13, 10, 3, WHITE))
    p.append(rect_fill(40, 74, 48, 10, 3, WHITE))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 mouse
def mouse():
    b, bs, bl = FAM["azul"]
    d = "M 64 14 A 28 34 0 0 1 92 50 V 86 A 28 28 0 0 1 36 86 V 50 A 28 34 0 0 1 64 14 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 36 78 A 28 28 0 0 0 92 78 V 86 A 28 28 0 0 1 36 86 Z", bs))
    p.append(light_line(44, 26, 54, 40, bl, sw=7))
    p.append(path(d, "none"))
    p.append(line(64, 16, 64, 52, OUTLINE))
    p.append(rect_fill(60, 28, 8, 16, 4, WHITE))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 monitor
def monitor():
    b, bs, bl = FAM["azul"]
    p = screen(14, 18, 100, 64, b, bs, bl)
    p.append(line(26, 30, 60, 30, WHITE, sw=6))
    p.append(line(26, 44, 84, 44, WHITE, sw=6))
    p.append(rect_fill(56, 82, 16, 18, 6, NEUTRAL_DARK))
    p.append(rect_fill(34, 98, 60, 12, 6, NEUTRAL_MID))
    p.append(rect(34, 98, 60, 12, 6, "none", sw=4))
    p.append(spark(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 printer
def printer():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(36, 14, 56, 34, 6, WHITE))
    p.append(line(44, 26, 84, 26, OUTLINE))
    p.append(line(44, 36, 76, 36, OUTLINE))
    p.append(rect(36, 14, 56, 34, 6, "none", sw=4))
    p.append(rect_fill(18, 44, 92, 52, 12, NEUTRAL_MID))
    p.append(rect_fill(18, 82, 92, 14, 7, NEUTRAL_DARK))
    p.append(light_line(28, 52, 42, 52, NEUTRAL_LIGHT, sw=6))
    p.append(rect(18, 44, 92, 52, 12, "none"))
    p.append(rect_fill(36, 84, 56, 28, 6, WHITE))
    p.append(line(44, 94, 84, 94, OUTLINE))
    p.append(line(44, 103, 72, 103, OUTLINE))
    p.append(rect(36, 84, 56, 28, 6, "none", sw=4))
    p.append(spark(112, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 drone
def drone():
    c, cs, cl = FAM["ciano"]
    p = []
    # braços
    p.append(line(44, 48, 26, 32, OUTLINE, sw=6))
    p.append(line(84, 48, 102, 32, OUTLINE, sw=6))
    p.append(line(44, 80, 26, 96, OUTLINE, sw=6))
    p.append(line(84, 80, 102, 96, OUTLINE, sw=6))
    # rotores
    for cx, cy in ((24, 28), (104, 28), (24, 100), (104, 100)):
        p.append(path(f"M {cx-16} {cy} A 16 5 0 0 1 {cx+16} {cy} A 16 5 0 0 1 {cx-16} {cy} Z",
                      NEUTRAL_MID, sw=4))
    # corpo
    p.append(path_fill("M 36 64 A 28 18 0 0 1 92 64 A 28 18 0 0 1 36 64 Z", c))
    p.append(path_fill("M 40 72 A 28 18 0 0 0 88 72 A 28 18 0 0 1 40 72 Z", cs))
    p.append(path("M 36 64 A 28 18 0 0 1 92 64 A 28 18 0 0 1 36 64 Z", "none"))
    p.append(circ_fill(64, 64, 7, WHITE))
    p.append(spark(112, 52, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 robot
def robot():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(64, 12, 64, 22, OUTLINE, sw=6))
    p.append(circ_fill(64, 12, 5, FAM["amarelo"][0]))
    p.append(rect_fill(30, 22, 68, 52, 14, c))
    p.append(rect_fill(30, 60, 68, 14, 7, cs))
    p.append(light_line(38, 30, 52, 30, cl, sw=6))
    p.append(rect(30, 22, 68, 52, 14, "none"))
    p.append(circ(48, 44, 8, WHITE, sw=4))
    p.append(circ(80, 44, 8, WHITE, sw=4))
    p.append(circ_fill(48, 44, 3, OUTLINE))
    p.append(circ_fill(80, 44, 3, OUTLINE))
    p.append(line(50, 62, 78, 62, OUTLINE))
    p.append(rect_fill(38, 74, 52, 34, 10, NEUTRAL_MID))
    p.append(rect(38, 74, 52, 34, 10, "none"))
    p.append(rect_fill(18, 78, 12, 24, 6, NEUTRAL_DARK))
    p.append(rect_fill(98, 78, 12, 24, 6, NEUTRAL_DARK))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 chip
def chip():
    b, bs, bl = FAM["azul"]
    p = []
    # pinos
    for x in (44, 64, 84):
        p.append(line(x, 34, x, 20, OUTLINE, sw=6))
        p.append(line(x, 94, x, 108, OUTLINE, sw=6))
    for y in (44, 64, 84):
        p.append(line(34, y, 20, y, OUTLINE, sw=6))
        p.append(line(94, y, 108, y, OUTLINE, sw=6))
    p.append(rect_fill(34, 34, 60, 60, 10, b))
    p.append(rect_fill(34, 80, 60, 14, 7, bs))
    p.append(light_line(42, 42, 56, 42, bl, sw=6))
    p.append(rect(34, 34, 60, 60, 10, "none"))
    p.append(rect_fill(48, 48, 32, 32, 6, NEUTRAL_LIGHT))
    p.append(rect(48, 48, 32, 32, 6, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 wifi
def wifi():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 22 74 A 60 60 0 0 1 106 74", b, w=12, ow=22))
    p.append(double_path("M 38 88 A 38 38 0 0 1 90 88", b, w=12, ow=22))
    p.append(double_path("M 52 100 A 18 18 0 0 1 76 100", b, w=12, ow=22))
    p.append(circ_fill(64, 110, 7, b))
    return "".join(p)

# ---------------------------------------------------------------- 15 cloud
def cloud():
    c, cs, cl = FAM["ciano"]
    d = "M 34 96 A 20 20 0 0 1 32 62 A 26 26 0 0 1 80 42 A 22 22 0 0 1 106 64 A 18 18 0 0 1 102 96 Z"
    p = []
    p.append(path_fill(d, cl))
    p.append(path_fill("M 34 84 A 20 20 0 0 0 102 84 A 18 18 0 0 1 102 96 Z", cs))
    p.append(light_line(44, 56, 60, 56, WHITE, sw=7))
    p.append(path(d, "none"))
    p.append(spark(110, 30, 8))
    return "".join(p)

# ---------------------------------------------------------------- 16 database
def database():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 24 34 V 94 A 40 14 0 0 0 104 94 V 34 Z", c))
    p.append(path_fill("M 24 80 A 40 14 0 0 0 104 80 V 94 A 40 14 0 0 1 24 94 Z", cs))
    p.append(path("M 24 34 V 94 A 40 14 0 0 0 104 94 V 34", "none"))
    p.append(path("M 24 34 A 40 14 0 0 1 104 34 A 40 14 0 0 1 24 34 Z", cl))
    p.append(path("M 24 58 A 40 14 0 0 0 104 58", "none", sw=4))
    p.append(path("M 24 76 A 40 14 0 0 0 104 76", "none", sw=4))
    p.append(spark(112, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 server
def server():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(30, 14, 68, 100, 12, b))
    p.append(rect_fill(84, 14, 14, 100, 7, bs))
    p.append(light_line(38, 22, 52, 22, bl, sw=6))
    p.append(rect(30, 14, 68, 100, 12, "none"))
    for i, y in enumerate((30, 58, 86)):
        p.append(rect_fill(38, y, 44, 18, 5, NEUTRAL_LIGHT))
        p.append(rect(38, y, 44, 18, 5, "none", sw=4))
        p.append(circ_fill(76, y + 9, 3, FAM["verde"][0] if i != 1 else FAM["amarelo"][0]))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 code
def code():
    b, bs, bl = FAM["azul"]
    p = screen(14, 28, 100, 72, b, bs, bl)
    p.append(polyline("50,48 36,64 50,80", WHITE, 10))
    p.append(polyline("78,48 92,64 78,80", WHITE, 10))
    p.append(line(68, 46, 60, 82, WHITE, sw=8))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 terminal
def terminal():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(14, 24, 100, 80, 12, OUTLINE))
    p.append(rect_fill(14, 24, 100, 80, 12, OUTLINE))
    p.append(rect(14, 24, 100, 80, 12, OUTLINE))
    p.append(circ_fill(30, 36, 4, FAM["vermelho"][0]))
    p.append(circ_fill(44, 36, 4, FAM["amarelo"][0]))
    p.append(circ_fill(58, 36, 4, g))
    p.append(polyline("34,54 46,66 34,78", g, 8))
    p.append(line(54, 78, 86, 78, g, sw=8))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 bug
def bug():
    v, vs, vl = FAM["vermelho"]
    p = []
    # pernas
    for x1, y1, x2, y2 in ((38, 56, 20, 44), (38, 70, 18, 70), (38, 84, 20, 96),
                           (90, 56, 108, 44), (90, 70, 110, 70), (90, 84, 108, 96)):
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=6))
    p.append(line(56, 22, 48, 12, OUTLINE, sw=5))
    p.append(line(72, 22, 80, 12, OUTLINE, sw=5))
    p.append(circ_fill(64, 30, 16, v))
    p.append(circ(64, 30, 16, "none"))
    p.append(path_fill("M 34 66 A 30 34 0 0 1 94 66 A 30 34 0 0 1 34 66 Z", v))
    p.append(path_fill("M 34 84 A 30 34 0 0 0 94 84 A 30 34 0 0 1 34 84 Z", vs))
    p.append(path("M 34 66 A 30 34 0 0 1 94 66 A 30 34 0 0 1 34 66 Z", "none"))
    p.append(line(64, 40, 64, 96, OUTLINE))
    p.append(path("M 44 52 Q 54 44 64 52", "none", sw=4, stroke=vl))
    p.append(path("M 64 52 Q 74 44 84 52", "none", sw=4, stroke=vl))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 joystick
def joystick():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_line(64, 86, 64, 46, v, w=12, ow=22))
    p.append(circ_fill(64, 34, 18, v))
    p.append(circ(64, 34, 18, "none"))
    p.append(path_fill("M 28 86 L 100 86 L 108 104 A 8 8 0 0 1 100 112 H 28 A 8 8 0 0 1 20 104 Z", NEUTRAL_MID))
    p.append(path_fill("M 22 100 A 8 8 0 0 0 106 100 A 8 8 0 0 1 100 112 H 28 A 8 8 0 0 1 22 100 Z", NEUTRAL_DARK))
    p.append(path("M 28 86 L 100 86 L 108 104 A 8 8 0 0 1 100 112 H 28 A 8 8 0 0 1 20 104 Z", "none"))
    p.append(circ_fill(44, 96, 5, v))
    p.append(circ_fill(84, 96, 5, FAM["amarelo"][0]))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 gamepad
def gamepad():
    r, rs, rl = FAM["roxo"]
    d = ("M 28 46 H 100 A 20 20 0 0 1 100 86 L 90 102 A 12 12 0 0 1 74 96 L 64 86 "
         "L 54 96 A 12 12 0 0 1 38 102 L 28 86 A 20 20 0 0 1 28 46 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 28 78 A 20 20 0 0 0 100 78 L 90 102 A 12 12 0 0 1 74 96 L 64 86 L 54 96 A 12 12 0 0 1 38 102 L 28 86 Z", rs))
    p.append(light_line(36, 54, 50, 54, rl, sw=6))
    p.append(path(d, "none"))
    # D-pad
    p.append(line(44, 60, 44, 78, WHITE, sw=7))
    p.append(line(35, 69, 53, 69, WHITE, sw=7))
    # botões
    p.append(circ_fill(84, 58, 5, FAM["amarelo"][0]))
    p.append(circ_fill(94, 68, 5, FAM["verde"][0]))
    p.append(circ_fill(74, 68, 5, FAM["vermelho"][0]))
    p.append(circ_fill(84, 78, 5, WHITE))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 virtual-reality
def virtual_reality():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(8, 56, 14, 16, 7, NEUTRAL_DARK))
    p.append(rect_fill(106, 56, 14, 16, 7, NEUTRAL_DARK))
    p.append(rect_fill(14, 40, 100, 48, 20, r))
    p.append(rect_fill(14, 72, 100, 16, 10, rs))
    p.append(light_line(24, 48, 38, 48, rl, sw=6))
    p.append(rect(14, 40, 100, 48, 20, "none"))
    p.append(circ(44, 64, 12, rl, sw=4))
    p.append(circ(84, 64, 12, rl, sw=4))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 television
def television():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(46, 28, 28, 12, OUTLINE, sw=6))
    p.append(line(82, 28, 100, 12, OUTLINE, sw=6))
    p.append(circ_fill(28, 12, 4, OUTLINE))
    p.append(circ_fill(100, 12, 4, OUTLINE))
    p.append(rect_fill(14, 28, 100, 64, 12, b))
    p.append(rect_fill(14, 78, 100, 14, 7, bs))
    p.append(rect_fill(22, 36, 68, 48, 6, bl))
    p.append(light_line(30, 44, 44, 44, WHITE, sw=6))
    p.append(rect(14, 28, 100, 64, 12, "none"))
    p.append(line(44, 92, 36, 108, OUTLINE, sw=6))
    p.append(line(84, 92, 92, 108, OUTLINE, sw=6))
    p.append(spark(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 speaker
def speaker():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(36, 14, 56, 100, 12, o))
    p.append(rect_fill(80, 14, 12, 100, 6, os_))
    p.append(light_line(44, 22, 58, 22, ol, sw=6))
    p.append(rect(36, 14, 56, 100, 12, "none"))
    p.append(circ(64, 38, 12, NEUTRAL_LIGHT, sw=4))
    p.append(circ(64, 80, 20, NEUTRAL_DARK))
    p.append(circ(64, 80, 10, NEUTRAL_MID, sw=4))
    p.append(spark(108, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 microphone
def microphone():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(46, 14, 36, 56, 18, c))
    p.append(rect_fill(46, 56, 36, 14, 7, cs))
    p.append(light_line(54, 22, 66, 22, cl, sw=6))
    p.append(rect(46, 14, 36, 56, 18, "none"))
    p.append(line(54, 36, 74, 36, OUTLINE))
    p.append(line(54, 48, 74, 48, OUTLINE))
    p.append(double_path("M 38 68 A 26 26 0 0 0 90 68", c, w=10, ow=20))
    p.append(line(64, 94, 64, 106, OUTLINE, sw=6))
    p.append(line(48, 108, 80, 108, OUTLINE, sw=6))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 27 webcam
def webcam():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(52, 88, 24, 14, 6, NEUTRAL_DARK))
    p.append(rect_fill(22, 34, 84, 54, 16, b))
    p.append(rect_fill(22, 72, 84, 16, 8, bs))
    p.append(light_line(30, 42, 44, 42, bl, sw=6))
    p.append(rect(22, 34, 84, 54, 16, "none"))
    p.append(circ(64, 61, 18, NEUTRAL_LIGHT))
    p.append(circ(64, 61, 9, b, sw=4))
    p.append(circ_fill(64, 61, 4, WHITE))
    p.append(rect_fill(56, 24, 16, 12, 5, NEUTRAL_MID))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 28 router
def router():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(36, 58, 24, 26, b, w=10, ow=20))
    p.append(double_line(92, 58, 104, 26, b, w=10, ow=20))
    p.append(circ_fill(24, 24, 5, b))
    p.append(circ_fill(104, 24, 5, b))
    p.append(rect_fill(18, 56, 92, 40, 12, b))
    p.append(rect_fill(18, 84, 92, 12, 6, bs))
    p.append(light_line(26, 64, 40, 64, bl, sw=6))
    p.append(rect(18, 56, 92, 40, 12, "none"))
    p.append(circ_fill(40, 76, 4, FAM["verde"][0]))
    p.append(circ_fill(56, 76, 4, FAM["amarelo"][0]))
    p.append(circ_fill(72, 76, 4, FAM["ciano"][0]))
    p.append(spark(112, 44, 7))
    return "".join(p)

# ---------------------------------------------------------------- 29 usb-drive
def usb_drive():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(48, 16, 32, 30, 6, NEUTRAL_MID))
    p.append(rect_fill(56, 24, 16, 14, 3, WHITE))
    p.append(rect(48, 16, 32, 30, 6, "none", sw=4))
    p.append(rect_fill(40, 44, 48, 64, 10, g))
    p.append(rect_fill(40, 94, 48, 14, 7, gs))
    p.append(light_line(48, 52, 62, 52, gl, sw=6))
    p.append(rect(40, 44, 48, 64, 10, "none"))
    p.append(line(64, 64, 64, 88, WHITE, sw=6))
    p.append(spark(106, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 30 hard-drive
def hard_drive():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(16, 36, 96, 56, 12, NEUTRAL_MID))
    p.append(rect_fill(16, 78, 96, 14, 7, NEUTRAL_DARK))
    p.append(light_line(24, 44, 38, 44, NEUTRAL_LIGHT, sw=6))
    p.append(rect(16, 36, 96, 56, 12, "none"))
    p.append(circ(48, 64, 18, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(48, 64, 5, OUTLINE))
    p.append(line(66, 64, 88, 52, OUTLINE))
    p.append(circ_fill(92, 50, 4, o))
    p.append(circ_fill(96, 84, 4, FAM["verde"][0]))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 31 battery
def battery():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(16, 44, 92, 40, 10, g))
    p.append(rect_fill(16, 72, 92, 12, 6, gs))
    p.append(light_line(24, 52, 38, 52, gl, sw=6))
    p.append(rect(16, 44, 92, 40, 10, "none"))
    p.append(rect_fill(108, 56, 12, 16, 4, NEUTRAL_DARK))
    p.append(polygon("62,52 48,68 58,68 52,82 70,64 60,64", FAM["amarelo"][0], sw=4))
    p.append(spark(112, 28, 7))
    return "".join(p)

# ---------------------------------------------------------------- 32 plug
def plug():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(48, 20, 8, 36, 4, NEUTRAL_DARK))
    p.append(rect_fill(72, 20, 8, 36, 4, NEUTRAL_DARK))
    p.append(rect_fill(44, 54, 40, 54, 10, a))
    p.append(rect_fill(44, 94, 40, 14, 7, a_s))
    p.append(light_line(52, 62, 66, 62, a_l, sw=6))
    p.append(rect(44, 54, 40, 54, 10, "none"))
    p.append(double_path("M 64 108 C 64 118 44 118 44 106", a, w=10, ow=20))
    p.append(spark(108, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 lightbulb
def lightbulb():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for x1, y1, x2, y2 in ((64, 8, 64, 18), (30, 18, 38, 26), (98, 18, 90, 26),
                           (16, 46, 26, 50), (112, 46, 102, 50)):
        p.append(line(x1, y1, x2, y2, a, sw=7))
    p.append(circ_fill(64, 54, 32, a))
    p.append(path_fill("M 36 66 A 32 32 0 0 0 92 66 A 32 32 0 0 1 36 66 Z", a_s))
    p.append(light_line(44, 36, 56, 28, a_l, sw=7))
    p.append(circ(64, 54, 32, "none"))
    p.append(path("M 54 50 L 64 66 L 74 50", "none", sw=4))
    p.append(rect_fill(52, 84, 24, 26, 6, NEUTRAL_DARK))
    p.append(line(52, 92, 76, 92, OUTLINE))
    p.append(line(52, 100, 76, 100, OUTLINE))
    p.append(spark(108, 40, 7))
    return "".join(p)

# ---------------------------------------------------------------- 34 calculator
def calculator():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(34, 12, 60, 104, 12, NEUTRAL_MID))
    p.append(rect_fill(34, 100, 60, 16, 8, NEUTRAL_DARK))
    p.append(light_line(42, 20, 54, 20, NEUTRAL_LIGHT, sw=6))
    p.append(rect(34, 12, 60, 104, 12, "none"))
    p.append(rect_fill(42, 22, 44, 24, 6, FAM["ciano"][2]))
    p.append(rect(42, 22, 44, 24, 6, "none", sw=4))
    for i, y in enumerate((54, 70, 86)):
        for j, x in enumerate((42, 58, 74)):
            col = o if (i == 2 and j == 2) else WHITE
            p.append(rect_fill(x, y, 12, 12, 3, col))
    p.append(spark(106, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 35 calendar
def calendar():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(20, 24, 88, 88, 12, WHITE))
    p.append(rect_fill(20, 96, 88, 16, 8, NEUTRAL_MID))
    p.append(path_fill("M 20 36 A 12 12 0 0 1 32 24 H 96 A 12 12 0 0 1 108 36 V 50 H 20 Z", v))
    p.append(light_line(28, 32, 42, 32, vl, sw=6))
    p.append(rect(20, 24, 88, 88, 12, "none"))
    p.append(rect_fill(40, 14, 10, 18, 5, NEUTRAL_DARK))
    p.append(rect_fill(78, 14, 10, 18, 5, NEUTRAL_DARK))
    for y in (66, 84):
        for x in (34, 56, 78):
            p.append(rect_fill(x, y, 10, 10, 3, FAM["azul"][0] if x == 56 and y == 66 else NEUTRAL_MID))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 clock
def clock():
    b, bs, bl = FAM["azul"]
    p = circle_icon(b, bs, bl)
    p.append(line(64, 64, 64, 36, WHITE, sw=8))
    p.append(line(64, 64, 82, 72, WHITE, sw=8))
    p.append(circ_fill(64, 64, 5, WHITE))
    p.append(line(64, 20, 64, 26, OUTLINE))
    p.append(line(64, 102, 64, 108, OUTLINE))
    p.append(line(20, 64, 26, 64, OUTLINE))
    p.append(line(102, 64, 108, 64, OUTLINE))
    return "".join(p)

# ---------------------------------------------------------------- 37 alarm
def alarm():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(28, 24, 10, v))
    p.append(circ_fill(100, 24, 10, v))
    p.append(circ(28, 24, 10, "none", sw=4))
    p.append(circ(100, 24, 10, "none", sw=4))
    p.append(line(64, 14, 64, 22, OUTLINE, sw=6))
    p.append(circ_fill(64, 58, 44, v))
    p.append(shadow_cap_circle(64, 58, 44, 76, vs))
    p.append(light_line(36, 40, 48, 30, vl, sw=8))
    p.append(circ(64, 58, 44, "none"))
    p.append(line(64, 58, 64, 34, WHITE, sw=8))
    p.append(line(64, 58, 80, 66, WHITE, sw=8))
    p.append(circ_fill(64, 58, 5, WHITE))
    p.append(line(36, 102, 28, 112, OUTLINE, sw=6))
    p.append(line(92, 102, 100, 112, OUTLINE, sw=6))
    p.append(spark(110, 40, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 email
def email():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(14, 36, 100, 56, 10, b))
    p.append(rect_fill(14, 78, 100, 14, 7, bs))
    p.append(light_line(22, 44, 36, 44, bl, sw=6))
    p.append(rect(14, 36, 100, 56, 10, "none"))
    p.append(polyline("18,42 64,78 110,42", OUTLINE, 6))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 39 chat
def chat():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(path_fill("M 28 24 H 100 A 12 12 0 0 1 112 36 V 76 A 12 12 0 0 1 100 88 H 70 L 56 108 L 44 88 H 28 A 12 12 0 0 1 16 76 V 36 A 12 12 0 0 1 28 24 Z", r))
    p.append(path_fill("M 16 76 A 12 12 0 0 0 28 88 H 44 L 56 108 L 70 88 H 100 A 12 12 0 0 0 112 76 Z", rs))
    p.append(light_line(26, 32, 40, 32, rl, sw=6))
    p.append(path("M 28 24 H 100 A 12 12 0 0 1 112 36 V 76 A 12 12 0 0 1 100 88 H 70 L 56 108 L 44 88 H 28 A 12 12 0 0 1 16 76 V 36 A 12 12 0 0 1 28 24 Z", "none"))
    p.append(line(32, 50, 96, 50, WHITE, sw=6))
    p.append(line(32, 66, 76, 66, WHITE, sw=6))
    return "".join(p)

# ---------------------------------------------------------------- 40 video-call
def video_call():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(14, 36, 76, 56, 12, c))
    p.append(rect_fill(14, 78, 76, 14, 7, cs))
    p.append(light_line(22, 44, 34, 44, cl, sw=6))
    p.append(rect(14, 36, 76, 56, 12, "none"))
    p.append(circ(52, 64, 16, NEUTRAL_LIGHT))
    p.append(circ(52, 64, 8, c, sw=4))
    p.append(circ_fill(52, 64, 3, WHITE))
    p.append(circ_fill(102, 50, 11, FAM["laranja"][2]))
    p.append(circ(102, 50, 11, "none", sw=4))
    p.append(path_fill("M 86 84 A 18 18 0 0 1 118 84 Z", FAM["laranja"][0]))
    p.append(path("M 86 84 A 18 18 0 0 1 118 84", "none", sw=4))
    p.append(spark(112, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 globe
def globe():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 64, 52, b))
    p.append(shadow_cap_circle(64, 64, 52, 84, bs))
    p.append(light_line(34, 42, 50, 28, bl, sw=10))
    p.append(path_fill("M 34 44 Q 52 30 66 44 Q 58 58 44 56 Q 32 52 34 44 Z", g))
    p.append(path_fill("M 70 74 Q 92 62 102 78 Q 92 96 74 92 Q 64 84 70 74 Z", g))
    p.append(path("M 64 12 A 52 52 0 0 1 64 116", "none", sw=4))
    p.append(line(14, 64, 114, 64, OUTLINE))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- 42 satellite
def satellite():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("10,48 38,40 38,72 10,64", b))
    p.append(polygon("90,40 118,48 118,64 90,72", b))
    p.append(line(18, 48, 30, 48, OUTLINE))
    p.append(line(18, 64, 30, 64, OUTLINE))
    p.append(line(98, 48, 110, 48, OUTLINE))
    p.append(line(98, 64, 110, 64, OUTLINE))
    p.append(polygon("64,28 92,56 64,84 36,56", o))
    p.append(circ_fill(64, 56, 8, WHITE))
    p.append(line(64, 84, 84, 104, OUTLINE, sw=6))
    p.append(circ_fill(86, 106, 5, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 43 radar
def radar():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 64, 52, g))
    p.append(path_fill("M 64 64 L 64 14 A 50 50 0 0 1 110 50 Z", gs))
    p.append(light_line(34, 42, 50, 28, gl, sw=10))
    p.append(circ(64, 64, 52, "none"))
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(circ(64, 64, 17, "none", sw=4))
    p.append(line(64, 14, 64, 114, OUTLINE))
    p.append(line(14, 64, 114, 64, OUTLINE))
    p.append(circ_fill(88, 44, 5, WHITE))
    p.append(circ_fill(64, 64, 5, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 44 fingerprint
def fingerprint():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(double_path("M 34 44 A 30 30 0 0 1 94 44", r, w=8, ow=18))
    p.append(double_path("M 42 58 A 22 22 0 0 1 86 58", r, w=8, ow=18))
    p.append(double_path("M 50 72 A 14 14 0 0 1 78 72", r, w=8, ow=18))
    p.append(double_path("M 34 44 V 78 A 30 30 0 0 0 64 108", r, w=8, ow=18))
    p.append(double_path("M 94 44 V 78 A 30 30 0 0 1 82 102", r, w=8, ow=18))
    p.append(line(64, 82, 64, 96, r, sw=8))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 45 lock
def lock():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 46 56 V 40 A 18 18 0 0 1 82 40 V 56", b, w=12, ow=22))
    p.append(rect_fill(32, 56, 64, 52, 12, b))
    p.append(rect_fill(32, 92, 64, 16, 8, bs))
    p.append(light_line(40, 64, 54, 64, bl, sw=6))
    p.append(rect(32, 56, 64, 52, 12, "none"))
    p.append(circ_fill(64, 76, 8, WHITE))
    p.append(line(64, 82, 64, 94, WHITE, sw=6))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 unlock
def unlock():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 46 56 V 40 A 18 18 0 0 1 82 40", b, w=12, ow=22))
    p.append(rect_fill(32, 56, 64, 52, 12, b))
    p.append(rect_fill(32, 92, 64, 16, 8, bs))
    p.append(light_line(40, 64, 54, 64, bl, sw=6))
    p.append(rect(32, 56, 64, 52, 12, "none"))
    p.append(circ_fill(64, 76, 8, WHITE))
    p.append(line(64, 82, 64, 94, WHITE, sw=6))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 key
def key():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(40, 64, 24, a))
    p.append(path_fill("M 20 78 A 24 24 0 0 0 60 78 A 24 24 0 0 1 20 78 Z", a_s))
    p.append(light_line(26, 48, 38, 38, a_l, sw=7))
    p.append(circ(40, 64, 24, "none"))
    p.append(circ_fill(40, 64, 9, WHITE))
    p.append(circ(40, 64, 9, "none", sw=4))
    p.append(double_line(62, 64, 106, 64, a, w=12, ow=22))
    p.append(line(88, 64, 88, 80, OUTLINE, sw=6))
    p.append(line(100, 64, 100, 80, OUTLINE, sw=6))
    p.append(spark(108, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 shield
def shield():
    b, bs, bl = FAM["azul"]
    d = "M 64 12 L 106 26 V 62 A 42 42 0 0 1 64 114 A 42 42 0 0 1 22 62 V 26 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 22 84 A 42 42 0 0 0 106 84 A 42 42 0 0 1 64 114 A 42 42 0 0 1 22 84 Z", bs))
    p.append(light_line(36, 28, 52, 28, bl, sw=7))
    p.append(path(d, "none"))
    p.append(polyline("44,64 58,78 88,48", WHITE, 11))
    p.append(spark(112, 18, 6))
    return "".join(p)

# ---------------------------------------------------------------- 49 eye
def eye():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 12 64 Q 64 18 116 64 Q 64 110 12 64 Z", WHITE))
    p.append(path_fill("M 12 64 Q 64 18 116 64 Q 64 110 12 64 Z", WHITE))
    p.append(path("M 12 64 Q 64 18 116 64 Q 64 110 12 64 Z", "none"))
    p.append(circ(64, 64, 22, c))
    p.append(circ(64, 64, 10, OUTLINE))
    p.append(circ_fill(72, 56, 4, WHITE))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 50 settings-gear
def settings_gear():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path_fill(gear_path(64, 64, 50, 36), NEUTRAL_MID))
    p.append(path_fill(gear_path(64, 64, 50, 36), NEUTRAL_MID))
    p.append(path(gear_path(64, 64, 50, 36), "none"))
    p.append(circ_fill(64, 64, 16, WHITE))
    p.append(circ(64, 64, 16, "none", sw=4))
    p.append(circ_fill(64, 64, 6, b))
    p.append(spark(108, 16, 7))
    return "".join(p)

ICONS = [
    ("laptop", laptop), ("smartphone", smartphone), ("tablet", tablet),
    ("smartwatch", smartwatch), ("camera", camera), ("headphones", headphones),
    ("keyboard", keyboard), ("mouse", mouse), ("monitor", monitor),
    ("printer", printer), ("drone", drone), ("robot", robot), ("chip", chip),
    ("wifi", wifi), ("cloud", cloud), ("database", database), ("server", server),
    ("code", code), ("terminal", terminal), ("bug", bug), ("joystick", joystick),
    ("gamepad", gamepad), ("virtual-reality", virtual_reality),
    ("television", television), ("speaker", speaker), ("microphone", microphone),
    ("webcam", webcam), ("router", router), ("usb-drive", usb_drive),
    ("hard-drive", hard_drive), ("battery", battery), ("plug", plug),
    ("lightbulb", lightbulb), ("calculator", calculator), ("calendar", calendar),
    ("clock", clock), ("alarm", alarm), ("email", email), ("chat", chat),
    ("video-call", video_call), ("globe", globe), ("satellite", satellite),
    ("radar", radar), ("fingerprint", fingerprint), ("lock", lock),
    ("unlock", unlock), ("key", key), ("shield", shield), ("eye", eye),
    ("settings-gear", settings_gear),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
    print(f"{len(ICONS)} ícones gerados")
