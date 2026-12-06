#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de ESCRITÓRIO E PAPELARIA (source).
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO 100-112, conteúdo em 8-120.
Camadas: base sem traço -> sombra -> luz -> contorno (fill none) ->
detalhes -> 1 faísca amarela.
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *  # noqa: F401,F403

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)


def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print("EXISTE, não sobrescrevo:", name)
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def box(x, y, w, h, rx, fam):
    """Retângulo apertado: base + sombra inferior + luz + contorno."""
    base, sh, li = FAM[fam]
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x, y + h - 14, w, 14, 6, sh),
            light_line(x + 8, y + 10, x + 24, y + 10, li, sw=7),
            rect(x, y, w, h, rx, "none")]


# ---------------------------------------------------------------- 1 pen
def pen():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("87,11 105,25 53,95 35,81", b, sw=0, stroke=None))
    p.append(polygon("61,46 79,60 53,95 35,81", bs, sw=0, stroke=None))
    p.append(light_line(82, 22, 60, 50, bl, sw=6))
    p.append(polygon("87,11 105,25 53,95 35,81", "none"))
    p.append(line(79, 21, 97, 35, OUTLINE))
    p.append(polygon("35,81 53,95 26,110", NEUTRAL_LIGHT))
    p.append(circ_fill(27, 109, 4, OUTLINE))
    p.append(spark(15, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 fountain-pen
def fountain_pen():
    b, bs, bl = FAM["roxo"]
    p = []
    p.append(polygon("87,11 105,25 53,95 35,81", b, sw=0, stroke=None))
    p.append(polygon("61,46 79,60 53,95 35,81", bs, sw=0, stroke=None))
    p.append(light_line(82, 22, 60, 50, bl, sw=6))
    p.append(polygon("87,11 105,25 53,95 35,81", "none"))
    p.append(line(79, 21, 97, 35, OUTLINE))
    p.append(polygon("35,81 53,95 28,112", FAM["amarelo"][0]))
    p.append(line(41, 88, 30, 106, OUTLINE))
    p.append(circ_fill(39, 91, 3, OUTLINE))
    p.append(spark(112, 60, 7))
    return "".join(p)


# ---------------------------------------------------------------- 3 marker
def marker():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(polygon("84,9 108,27 60,93 36,75", g, sw=0, stroke=None))
    p.append(polygon("60,42 84,60 60,93 36,75", gs, sw=0, stroke=None))
    p.append(light_line(80, 18, 62, 42, gl, sw=6))
    p.append(polygon("84,9 108,27 60,93 36,75", "none"))
    p.append(line(78, 15, 102, 33, OUTLINE))
    p.append(polygon("36,75 60,93 42,112 26,100", gs))
    p.append(spark(15, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 highlighter
def highlighter():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(14, 44, 80, 32, 10, a))
    p.append(rect_fill(14, 64, 80, 12, 6, a_s))
    p.append(light_line(22, 52, 44, 52, a_l, sw=7))
    p.append(rect(14, 44, 80, 32, 10, "none"))
    p.append(polygon("94,44 114,54 114,66 94,76", FAM["laranja"][0]))
    p.append(line(30, 44, 30, 76, OUTLINE))
    p.append(line(78, 44, 78, 76, OUTLINE))
    p.append(spark(112, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 eraser
def eraser():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(polygon("28,48 96,34 104,68 36,82", r, sw=0, stroke=None))
    p.append(path_fill("M 36 74 L 104 60 L 104 68 L 36 82 Z", rs))
    p.append(light_line(36, 52, 84, 42, rl, sw=6))
    p.append(polygon("28,48 96,34 104,68 36,82", "none"))
    p.append(polygon("59,42 72,39 80,73 67,76", FAM["azul"][0], sw=4))
    p.append(spark(15, 96, 7))
    return "".join(p)


# ---------------------------------------------------------------- 6 notebook
def notebook():
    b, bs, bl = FAM["azul"]
    p = box(24, 16, 72, 96, 8, "azul")
    for cy in (32, 52, 72, 92):
        p.append(circ(24, cy, 5, NEUTRAL_MID, sw=4))
    for y in (40, 56, 72):
        p.append(line(40, y, 84, y, WHITE))
    p.append(line(40, 88, 70, 88, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 7 diary
def diary():
    r, rs, rl = FAM["rosa"]
    p = box(26, 16, 72, 96, 8, "rosa")
    p.append(path("M 58 54 A 6 6 0 0 1 70 54", "none", sw=4, stroke=OUTLINE))
    p.append(rect(56, 52, 16, 16, 4, FAM["amarelo"][0]))
    p.append(circ_fill(64, 60, 3, OUTLINE))
    p.append(line(38, 34, 90, 34, WHITE))
    p.append(line(38, 92, 90, 92, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 8 stamp
def stamp():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    d = "M 34 46 L 94 46 L 104 84 L 24 84 Z"
    p = []
    p.append(circ(64, 18, 10, v))
    p.append(rect(58, 26, 12, 18, 4, v))
    p.append(path_fill(d, b))
    p.append(path_fill("M 24 76 L 104 76 L 104 84 L 24 84 Z", bs))
    p.append(light_line(42, 54, 58, 54, bl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(20, 84, 88, 22, 8, NEUTRAL_DARK))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 9 inkwell
def inkwell():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(36, 52, 56, 56, 12, b))
    p.append(rect_fill(36, 92, 56, 16, 8, bs))
    p.append(rect_fill(52, 36, 24, 18, 6, b))
    p.append(rect_fill(48, 22, 32, 14, 6, NEUTRAL_DARK))
    p.append(line(48, 60, 48, 84, NEUTRAL_MID, sw=6))
    p.append(rect(36, 52, 56, 56, 12, "none"))
    p.append(rect(52, 36, 24, 18, 6, "none"))
    p.append(rect(48, 22, 32, 14, 6, "none"))
    p.append('<ellipse cx="64" cy="58" rx="20" ry="6" fill="#1B2433"/>')
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 quill
def quill():
    d = "M 96 16 Q 110 50 84 84 Q 60 108 30 112 Q 52 84 58 56 Q 64 28 96 16 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path_fill("M 84 84 Q 60 108 30 112 Q 54 100 68 88 Q 78 78 84 84 Z",
                       NEUTRAL_MID))
    p.append(light_line(88, 26, 78, 42, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 96 16 Q 66 62 30 112", "none", sw=4, stroke=OUTLINE))
    p.append(line(80, 42, 66, 54, OUTLINE))
    p.append(line(64, 64, 52, 76, OUTLINE))
    p.append(line(50, 86, 40, 96, OUTLINE))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 11 binder
def binder():
    v, vs, vl = FAM["vermelho"]
    p = box(28, 14, 72, 100, 8, "vermelho")
    p.append(rect_fill(28, 14, 20, 100, 8, vs))
    p.append(line(48, 14, 48, 114, OUTLINE))
    for cy in (40, 64, 88):
        p.append(circ(38, cy, 7, NEUTRAL_MID, sw=4))
    p.append(rect_fill(60, 30, 28, 16, 4, WHITE))
    p.append(line(64, 38, 84, 38, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 12 folder-open
def folder_open():
    a, a_s, a_l = FAM["amarelo"]
    d_back = "M 20 34 L 48 34 L 56 24 L 104 24 L 104 96 L 20 96 Z"
    d_front = "M 16 52 L 112 52 L 104 104 L 24 104 Z"
    p = []
    p.append(path_fill(d_back, a_s))
    p.append(path(d_back, "none", sw=4))
    p.append(rect_fill(32, 16, 52, 34, 6, WHITE))
    p.append(line(40, 26, 76, 26, OUTLINE))
    p.append(line(40, 36, 76, 36, NEUTRAL_MID))
    p.append(path_fill(d_front, a))
    p.append(path_fill("M 24 92 L 104 92 L 104 104 L 24 104 Z", a_s))
    p.append(light_line(24, 60, 44, 60, a_l, sw=6))
    p.append(path(d_front, "none"))
    p.append(spark(15, 15, 7))
    return "".join(p)


# ---------------------------------------------------------------- 13 filing-cabinet
def filing_cabinet():
    p = []
    p.append(rect_fill(30, 12, 68, 104, 8, NEUTRAL_MID))
    p.append(rect_fill(30, 100, 68, 16, 6, NEUTRAL_DARK))
    p.append(light_line(38, 20, 54, 20, NEUTRAL_LIGHT, sw=7))
    p.append(rect(30, 12, 68, 104, 8, "none"))
    for y in (22, 50, 78):
        p.append(rect(38, y, 52, 22, 6, NEUTRAL_LIGHT, sw=5))
        p.append(line(56, y + 11, 72, y + 11, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 desk
def desk():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(14, 44, 100, 12, 6, o))
    p.append(rect_fill(14, 50, 100, 6, 3, o_s))
    p.append(light_line(22, 48, 44, 48, o_l, sw=6))
    p.append(rect(14, 44, 100, 12, 6, "none"))
    p.append(rect(22, 56, 10, 56, 4, NEUTRAL_DARK))
    p.append(rect(96, 56, 10, 56, 4, NEUTRAL_DARK))
    p.append(rect(66, 56, 32, 34, 6, FAM["amarelo"][0]))
    p.append(line(72, 73, 92, 73, OUTLINE))
    p.append(circ_fill(82, 73, 3, OUTLINE))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 15 office-chair
def office_chair():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(40, 14, 48, 44, 10, b))
    p.append(rect_fill(40, 44, 48, 14, 6, bs))
    p.append(light_line(48, 22, 64, 22, bl, sw=6))
    p.append(rect(40, 14, 48, 44, 10, "none"))
    p.append(rect_fill(34, 62, 60, 14, 8, b))
    p.append(rect_fill(34, 70, 60, 6, 3, bs))
    p.append(rect(34, 62, 60, 14, 8, "none"))
    p.append(rect(60, 76, 8, 30, 4, NEUTRAL_DARK))
    p.append(line(34, 106, 94, 106, OUTLINE, sw=6))
    p.append(circ_fill(38, 112, 5, OUTLINE))
    p.append(circ_fill(90, 112, 5, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 16 stapler
def stapler():
    v, vs, vl = FAM["vermelho"]
    d = "M 24 88 L 30 50 L 96 50 L 104 64 L 104 88 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 24 78 L 104 78 L 104 88 L 24 88 Z", vs))
    p.append(light_line(38, 58, 60, 58, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(18, 88, 92, 16, 8, NEUTRAL_DARK))
    p.append(circ(94, 80, 7, NEUTRAL_MID, sw=4))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 17 hole-puncher
def hole_puncher():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(24, 30, 80, 14, 7, c))
    p.append(light_line(32, 36, 52, 36, cl, sw=6))
    p.append(rect(24, 30, 80, 14, 7, "none"))
    p.append(rect(60, 44, 8, 12, 4, NEUTRAL_DARK))
    p.append(rect_fill(30, 56, 68, 36, 10, b))
    p.append(rect_fill(30, 80, 68, 12, 6, bs))
    p.append(rect(30, 56, 68, 36, 10, "none"))
    p.append(rect(20, 92, 88, 14, 8, NEUTRAL_DARK))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 tape
def tape():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(64, 64, 48, c))
    p.append(shadow_cap_circle(64, 64, 48, 84, cs))
    p.append(light_line(34, 42, 50, 28, cl, sw=10))
    p.append(circ(64, 64, 48, "none"))
    p.append(circ(64, 64, 20, WHITE))
    p.append(polygon("98,32 116,22 116,44 98,48", NEUTRAL_LIGHT, sw=4))
    p.append(spark(15, 15, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 glue
def glue():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(40, 48, 48, 60, 12, WHITE))
    p.append(rect_fill(40, 92, 48, 16, 8, NEUTRAL_LIGHT))
    p.append(line(48, 56, 48, 84, NEUTRAL_MID, sw=6))
    p.append(rect(40, 48, 48, 60, 12, "none"))
    p.append(polygon("56,34 72,34 68,48 60,48", o, sw=4))
    p.append(rect(52, 18, 24, 16, 6, o))
    p.append(rect(46, 66, 36, 26, 6, b))
    p.append(line(52, 79, 76, 79, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 20 glue-stick
def glue_stick():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(46, 34, 36, 74, 10, b))
    p.append(rect_fill(46, 92, 36, 16, 8, bs))
    p.append(light_line(54, 42, 54, 66, bl, sw=6))
    p.append(rect(46, 34, 36, 74, 10, "none"))
    p.append(rect(46, 14, 36, 22, 10, v))
    p.append(rect(52, 108, 24, 8, 4, NEUTRAL_MID, sw=4))
    p.append(line(54, 60, 74, 60, WHITE))
    p.append(line(54, 74, 74, 74, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 21 thumbtack
def thumbtack():
    v, vs, vl = FAM["vermelho"]
    d = "M 24 56 A 40 40 0 0 1 104 56 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 24 48 L 104 48 L 104 56 L 24 56 Z", vs))
    p.append(light_line(36, 30, 48, 22, vl, sw=7))
    p.append(path(d, "none"))
    p.append(polygon("58,56 70,56 64,112", NEUTRAL_MID))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 22 pushpin
def pushpin():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 44, 30, a))
    p.append(shadow_cap_circle(64, 44, 30, 60, a_s))
    p.append(light_line(44, 28, 56, 18, a_l, sw=8))
    p.append(circ(64, 44, 30, "none"))
    p.append(rect(58, 70, 12, 8, 4, NEUTRAL_DARK))
    p.append(polygon("58,78 70,78 64,112", NEUTRAL_MID))
    p.append(spark(15, 88, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 whiteboard
def whiteboard():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(14, 20, 100, 64, 8, WHITE))
    p.append(rect_fill(14, 72, 100, 12, 6, NEUTRAL_LIGHT))
    p.append(rect(14, 20, 100, 64, 8, "none"))
    p.append(line(28, 40, 70, 40, b))
    p.append(line(28, 54, 92, 54, g))
    p.append(line(28, 68, 56, 68, v))
    p.append(rect(72, 76, 28, 8, 4, b, sw=4))
    p.append(rect(14, 84, 100, 10, 5, NEUTRAL_MID))
    p.append(line(28, 94, 28, 112, OUTLINE, sw=6))
    p.append(line(100, 94, 100, 112, OUTLINE, sw=6))
    p.append(spark(112, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 flip-chart
def flip_chart():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    d = "M 28 22 L 100 22 L 108 76 L 20 76 Z"
    p = []
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 20 66 L 108 66 L 108 76 L 20 76 Z", NEUTRAL_LIGHT))
    p.append(path(d, "none"))
    p.append(rect(24, 12, 80, 10, 5, NEUTRAL_DARK))
    p.append(rect(56, 16, 16, 10, 4, NEUTRAL_MID, sw=4))
    p.append(line(40, 34, 88, 34, b))
    p.append(line(40, 48, 88, 48, OUTLINE))
    p.append(line(40, 62, 70, 62, g))
    p.append(line(36, 76, 24, 114, OUTLINE, sw=6))
    p.append(line(92, 76, 104, 114, OUTLINE, sw=6))
    p.append(line(64, 76, 64, 114, OUTLINE, sw=6))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 25 projector
def projector():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(22, 44, 84, 44, 10, NEUTRAL_DARK))
    p.append(rect_fill(22, 76, 84, 12, 6, OUTLINE))
    p.append(line(30, 50, 46, 50, NEUTRAL_LIGHT, sw=5))
    p.append(line(30, 58, 44, 58, NEUTRAL_MID))
    p.append(rect(22, 44, 84, 44, 10, "none"))
    p.append(circ(64, 66, 16, c))
    p.append(circ_fill(64, 66, 7, WHITE))
    p.append(polygon("80,58 112,46 112,86 80,74", "#FFE59A", sw=4))
    p.append(rect(32, 88, 12, 8, 4, OUTLINE))
    p.append(rect(84, 88, 12, 8, 4, OUTLINE))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 26 presentation-screen
def presentation_screen():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(22, 14, 84, 58, 8, WHITE))
    p.append(rect_fill(22, 60, 84, 12, 6, NEUTRAL_LIGHT))
    p.append(rect(22, 14, 84, 58, 8, "none"))
    p.append(line(34, 32, 94, 32, b))
    p.append(line(34, 46, 80, 46, OUTLINE))
    p.append(polyline("34,62 50,52 66,58 82,44", g, 4))
    p.append(line(64, 72, 64, 112, OUTLINE, sw=6))
    p.append(line(64, 88, 36, 114, OUTLINE, sw=6))
    p.append(line(64, 88, 92, 114, OUTLINE, sw=6))
    p.append(spark(112, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 27 desk-lamp
def desk_lamp():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 40 100 L 70 50", g, w=12, ow=22))
    p.append(circ(70, 50, 7, NEUTRAL_MID, sw=5))
    p.append(polygon("86,68 110,56 116,94 94,98", "#FFE59A", sw=4))
    p.append(polygon("70,50 108,30 118,52 80,70", a, sw=0, stroke=None))
    p.append(light_line(78, 48, 96, 38, a_l, sw=6))
    p.append(polygon("70,50 108,30 118,52 80,70", "none"))
    p.append(circ(98, 58, 6, WHITE, sw=4))
    p.append(rect(16, 100, 52, 12, 6, NEUTRAL_DARK))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 wastebasket
def wastebasket():
    d = "M 30 28 L 98 28 L 90 112 L 38 112 Z"
    p = []
    p.append(polygon("30,28 98,28 90,112 38,112", NEUTRAL_MID, sw=0, stroke=None))
    p.append(polygon("38,96 90,96 88,112 40,112", NEUTRAL_DARK, sw=0, stroke=None))
    p.append(line(35, 34, 32, 58, WHITE, sw=6))
    p.append(polygon("30,28 98,28 90,112 38,112", "none"))
    p.append(rect(24, 20, 80, 12, 6, NEUTRAL_DARK))
    p.append(line(46, 40, 44, 100, OUTLINE))
    p.append(line(64, 40, 64, 100, OUTLINE))
    p.append(line(82, 40, 84, 100, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 29 planner
def planner():
    g, gs, gl = FAM["verde"]
    p = box(22, 18, 84, 92, 8, "verde")
    for cx in (38, 64, 90):
        p.append(circ(cx, 18, 6, NEUTRAL_MID, sw=4))
    for y in (44, 58, 72, 86):
        p.append(line(34, y, 94, y, WHITE))
    p.append(line(64, 34, 64, 96, WHITE))
    p.append(rect(100, 32, 12, 16, 4, FAM["amarelo"][0], sw=4))
    p.append(spark(15, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 agenda
def agenda():
    r, rs, rl = FAM["roxo"]
    p = box(26, 14, 76, 100, 8, "roxo")
    p.append(rect_fill(92, 14, 8, 100, 4, rs))
    p.append(rect(92, 14, 8, 100, 4, "none", sw=4))
    p.append(polygon("58,14 70,14 70,44 64,38 58,44", FAM["vermelho"][0], sw=4))
    for y in (56, 70):
        p.append(line(38, y, 88, y, WHITE))
    p.append(line(38, 84, 76, 84, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 notepad
def notepad():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(28, 16, 72, 96, 8, a))
    p.append(rect_fill(28, 96, 72, 16, 8, a_s))
    p.append(light_line(36, 34, 52, 34, a_l, sw=7))
    p.append(rect(28, 16, 72, 96, 8, "none"))
    p.append(rect(28, 16, 72, 12, 6, v))
    for y in (44, 58, 72):
        p.append(line(40, y, 88, y, OUTLINE))
    p.append(line(40, 86, 70, 86, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 sticky-notes
def sticky_notes():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(rect_fill(34, 18, 64, 64, 8, rl))
    p.append(rect(34, 18, 64, 64, 8, "none", sw=5))
    p.append(rect_fill(24, 34, 64, 64, 8, a))
    p.append(rect_fill(24, 84, 64, 14, 6, a_s))
    p.append(light_line(32, 42, 48, 42, a_l, sw=7))
    p.append(rect(24, 34, 64, 64, 8, "none"))
    p.append(polygon("88,98 88,82 72,98", a_s, sw=4))
    p.append(line(34, 54, 78, 54, OUTLINE))
    p.append(line(34, 68, 78, 68, OUTLINE))
    p.append(line(34, 82, 62, 82, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 index-cards
def index_cards():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect(30, 20, 20, 52, 6, WHITE, sw=5))
    p.append(rect(54, 16, 20, 56, 6, a, sw=5))
    p.append(rect(78, 22, 20, 50, 6, g, sw=5))
    p.append(line(34, 36, 46, 36, OUTLINE))
    p.append(line(58, 32, 70, 32, OUTLINE))
    p.append(line(82, 38, 94, 38, OUTLINE))
    p.append(rect_fill(20, 64, 88, 44, 8, b))
    p.append(rect_fill(20, 94, 88, 14, 6, bs))
    p.append(light_line(28, 72, 44, 72, bl, sw=6))
    p.append(rect(20, 64, 88, 44, 8, "none"))
    p.append(rect_fill(48, 78, 32, 14, 4, WHITE))
    p.append(line(54, 85, 74, 85, OUTLINE))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 34 business-card
def business_card():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(16, 40, 96, 48, 8, WHITE))
    p.append(rect_fill(16, 76, 96, 12, 6, NEUTRAL_LIGHT))
    p.append(line(24, 48, 40, 48, bl, sw=6))
    p.append(rect(16, 40, 96, 48, 8, "none"))
    p.append(rect_fill(28, 52, 30, 8, 4, b))
    p.append(circ(96, 54, 8, v, sw=4))
    p.append(line(28, 68, 92, 68, NEUTRAL_MID))
    p.append(line(28, 76, 76, 76, NEUTRAL_MID))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 35 id-card
def id_card():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(28, 20, 72, 88, 8, c))
    p.append(rect_fill(28, 94, 72, 14, 6, cs))
    p.append(light_line(36, 28, 52, 28, cl, sw=6))
    p.append(rect(28, 20, 72, 88, 8, "none"))
    p.append(circ(64, 26, 4, WHITE, sw=4))
    p.append(rect_fill(38, 32, 24, 26, 6, NEUTRAL_LIGHT))
    p.append(circ_fill(50, 44, 6, b))
    p.append(rect_fill(42, 52, 16, 6, 3, b))
    for y in (36, 48, 60):
        p.append(line(68, y, 90, y, WHITE))
    p.append(line(38, 74, 90, 74, WHITE))
    p.append(line(38, 86, 76, 86, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 36 badge
def badge():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    d, _pts = star5_path(64, 52, 14, 6)
    p = []
    p.append(polygon("50,68 38,110 52,102 60,110 64,72", v, sw=4))
    p.append(polygon("78,68 90,110 76,102 68,110 64,72", v, sw=4))
    p.append(circ_fill(64, 52, 26, a))
    p.append(shadow_cap_circle(64, 52, 26, 66, a_s))
    p.append(light_line(48, 36, 60, 26, a_l, sw=8))
    p.append(circ(64, 52, 26, "none"))
    p.append(path(d, v, sw=4))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 37 lanyard
def lanyard():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 40 14 L 64 84", b, w=10, ow=20))
    p.append(double_path("M 88 14 L 64 84", b, w=10, ow=20))
    p.append(circ(40, 14, 6, b, sw=4))
    p.append(circ(88, 14, 6, b, sw=4))
    p.append(rect(56, 84, 16, 12, 4, NEUTRAL_DARK))
    p.append(rect(44, 96, 40, 18, 6, WHITE, sw=5))
    p.append(line(50, 105, 78, 105, OUTLINE))
    p.append(spark(15, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 38 name-tag
def name_tag():
    b, bs, bl = FAM["azul"]
    d = "M 28 44 L 100 44 L 114 64 L 100 84 L 28 84 L 14 64 Z"
    p = []
    p.append(rect(58, 32, 12, 12, 4, b, sw=4))
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 30 74 L 98 74 L 100 84 L 28 84 Z", NEUTRAL_LIGHT))
    p.append(line(34, 50, 64, 50, bl, sw=6))
    p.append(path(d, "none"))
    p.append(line(36, 58, 92, 58, OUTLINE))
    p.append(line(36, 70, 76, 70, NEUTRAL_MID))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 letter
def letter():
    v, vs, vl = FAM["vermelho"]
    d = "M 16 40 L 64 78 L 112 40 L 108 36 L 20 36 Z"
    p = []
    p.append(rect_fill(16, 36, 96, 56, 8, NEUTRAL_LIGHT))
    p.append(rect_fill(16, 80, 96, 12, 6, NEUTRAL_MID))
    p.append(line(24, 86, 40, 86, WHITE, sw=5))
    p.append(rect(16, 36, 96, 56, 8, "none"))
    p.append(path_fill(d, WHITE))
    p.append(path(d, "none"))
    p.append(line(16, 92, 60, 60, OUTLINE))
    p.append(line(112, 92, 68, 60, OUTLINE))
    p.append(circ(64, 64, 7, v, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 40 postcard
def postcard():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(14, 34, 100, 60, 8, WHITE))
    p.append(rect_fill(14, 82, 100, 12, 6, NEUTRAL_LIGHT))
    p.append(line(22, 42, 38, 42, "#BBCBFF", sw=6))
    p.append(rect(14, 34, 100, 60, 8, "none"))
    p.append(rect(22, 42, 44, 44, 6, c))
    p.append(circ_fill(56, 52, 6, a))
    p.append(polyline("26,78 38,62 48,74 58,64 66,78", g, 4))
    p.append(line(70, 42, 70, 86, OUTLINE))
    p.append(rect(94, 42, 14, 16, 3, v, sw=4))
    for y in (50, 62, 74):
        p.append(line(74, y, 90, y, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 41 package
def package():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(polygon("24,34 64,52 64,114 24,96", o_s, sw=0, stroke=None))
    p.append(polygon("104,34 64,52 64,114 104,96", o, sw=0, stroke=None))
    p.append(polygon("64,16 104,34 64,52 24,34", o_l, sw=0, stroke=None))
    p.append(light_line(34, 32, 50, 25, WHITE, sw=6))
    p.append(polygon("58,19 70,19 70,50 58,50", NEUTRAL_LIGHT, sw=4))
    p.append(polygon("60,52 68,52 68,114 60,114", NEUTRAL_LIGHT, sw=4))
    p.append(polygon("64,16 104,34 104,96 64,114 24,96 24,34", "none"))
    p.append(spark(15, 15, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 parcel
def parcel():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(20, 36, 88, 64, 8, c))
    p.append(rect_fill(20, 88, 88, 12, 6, cs))
    p.append(light_line(28, 44, 48, 44, cl, sw=6))
    p.append(rect(20, 36, 88, 64, 8, "none"))
    p.append(line(64, 36, 64, 100, OUTLINE))
    p.append(line(20, 68, 108, 68, OUTLINE))
    p.append(polygon("64,52 52,42 52,58", v, sw=4))
    p.append(polygon("64,52 76,42 76,58", v, sw=4))
    p.append(rect(30, 58, 30, 22, 4, WHITE))
    p.append(line(34, 66, 56, 66, OUTLINE))
    p.append(line(34, 73, 50, 73, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 43 mailbox
def mailbox():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    d = "M 28 52 A 36 36 0 0 1 100 52 L 100 96 L 28 96 Z"
    p = []
    p.append(line(100, 40, 100, 16, OUTLINE, sw=6))
    p.append(polygon("100,16 116,22 100,28", v, sw=4))
    p.append(path_fill(d, b))
    p.append(path_fill("M 28 84 L 100 84 L 100 96 L 28 96 Z", bs))
    p.append(light_line(36, 40, 48, 30, bl, sw=6))
    p.append(path(d, "none"))
    p.append(line(28, 52, 100, 52, OUTLINE))
    p.append(circ_fill(64, 74, 5, OUTLINE))
    p.append(rect(60, 96, 8, 16, 4, NEUTRAL_DARK))
    p.append(line(48, 112, 80, 112, OUTLINE, sw=6))
    p.append(spark(15, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 44 inbox
def inbox():
    b, bs, bl = FAM["azul"]
    d = "M 20 48 L 108 48 L 100 92 L 28 92 Z"
    p = []
    p.append(rect_fill(32, 20, 64, 34, 6, WHITE))
    p.append(line(40, 32, 88, 32, OUTLINE))
    p.append(line(40, 42, 76, 42, NEUTRAL_MID))
    p.append(line(38, 26, 54, 26, bl, sw=5))
    p.append(rect(32, 20, 64, 34, 6, "none", sw=5))
    p.append(path_fill(d, b))
    p.append(path_fill("M 28 84 L 100 84 L 98 92 L 30 92 Z", bs))
    p.append(path(d, "none"))
    p.append(polygon("20,48 108,48 104,70 24,70", bs, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 45 outbox
def outbox():
    g, gs, gl = FAM["verde"]
    d = "M 20 60 L 108 60 L 100 104 L 28 104 Z"
    p = []
    p.append(rect(30, 30, 54, 34, 6, WHITE, sw=5))
    p.append(line(36, 42, 78, 42, OUTLINE))
    p.append(line(36, 52, 70, 52, NEUTRAL_MID))
    p.append(line(36, 36, 52, 36, "#A6F0CC", sw=5))
    p.append(polygon("98,12 110,26 104,26 104,38 94,38 94,26 88,26", g, sw=4))
    p.append(path_fill(d, g))
    p.append(path_fill("M 28 96 L 100 96 L 98 104 L 30 104 Z", gs))
    p.append(path(d, "none"))
    p.append(polygon("20,60 108,60 104,80 24,80", gs, sw=4))
    p.append(spark(15, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 archive
def archive():
    p = []
    p.append(rect_fill(20, 36, 88, 60, 8, NEUTRAL_MID))
    p.append(rect_fill(20, 84, 88, 12, 6, NEUTRAL_DARK))
    p.append(rect(20, 36, 88, 60, 8, "none"))
    p.append(rect(16, 24, 96, 16, 6, NEUTRAL_DARK))
    p.append(line(24, 30, 48, 30, NEUTRAL_LIGHT, sw=6))
    p.append(rect_fill(36, 52, 56, 20, 4, WHITE))
    p.append(line(44, 62, 84, 62, OUTLINE))
    p.append(spark(15, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 shredder
def shredder():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect(44, 12, 40, 28, 6, WHITE, sw=5))
    p.append(line(50, 20, 78, 20, OUTLINE))
    p.append(line(50, 28, 70, 28, OUTLINE))
    p.append(rect(38, 36, 52, 12, 6, NEUTRAL_DARK))
    p.append(rect_fill(26, 48, 76, 56, 8, NEUTRAL_MID))
    p.append(rect_fill(26, 92, 76, 12, 6, NEUTRAL_DARK))
    p.append(line(34, 56, 34, 80, NEUTRAL_LIGHT, sw=6))
    p.append(rect(26, 48, 76, 56, 8, "none"))
    p.append(circ(90, 64, 5, g, sw=4))
    p.append(rect(40, 104, 10, 10, 3, WHITE, sw=4))
    p.append(rect(56, 104, 10, 10, 3, NEUTRAL_LIGHT, sw=4))
    p.append(rect(72, 104, 10, 10, 3, WHITE, sw=4))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 copy-machine
def copy_machine():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(18, 50, 92, 54, 8, NEUTRAL_MID))
    p.append(rect_fill(18, 92, 92, 12, 6, NEUTRAL_DARK))
    p.append(line(26, 58, 42, 58, NEUTRAL_LIGHT, sw=6))
    p.append(rect(18, 50, 92, 54, 8, "none"))
    p.append(rect(24, 38, 80, 14, 6, NEUTRAL_DARK))
    p.append(rect(28, 62, 44, 26, 6, WHITE))
    p.append(line(34, 70, 66, 70, OUTLINE))
    p.append(circ_fill(34, 80, 3, g))
    p.append(circ_fill(48, 80, 3, v))
    p.append(circ_fill(62, 80, 3, a))
    p.append(rect(92, 64, 24, 16, 3, WHITE, sw=4))
    p.append(line(96, 72, 112, 72, OUTLINE))
    p.append(spark(15, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 49 fax-machine
def fax_machine():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect(40, 14, 48, 30, 6, WHITE, sw=5))
    p.append(line(46, 22, 82, 22, OUTLINE))
    p.append(line(46, 30, 74, 30, OUTLINE))
    p.append(rect(28, 38, 72, 20, 6, NEUTRAL_DARK))
    p.append(rect_fill(22, 58, 84, 46, 8, NEUTRAL_MID))
    p.append(rect_fill(22, 92, 84, 12, 6, NEUTRAL_DARK))
    p.append(line(30, 66, 46, 66, NEUTRAL_LIGHT, sw=6))
    p.append(rect(22, 58, 84, 46, 8, "none"))
    for x in (32, 50, 68):
        p.append(rect(x, 68, 12, 10, 3, WHITE, sw=4))
        p.append(rect(x, 82, 12, 10, 3, WHITE, sw=4))
    p.append(rect(86, 68, 12, 24, 3, c, sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 50 telephone
def telephone():
    v, vs, vl = FAM["vermelho"]
    d = "M 28 100 L 36 60 L 92 60 L 100 100 Z"
    p = []
    p.append(circ(34, 44, 13, v))
    p.append(circ(94, 44, 13, v))
    p.append(rect(34, 36, 60, 16, 8, v))
    p.append(line(40, 40, 56, 40, vl, sw=6))
    p.append(path_fill(d, v))
    p.append(path_fill("M 28 88 L 100 88 L 100 100 L 28 100 Z", vs))
    p.append(path(d, "none"))
    p.append(circ(64, 78, 16, WHITE))
    p.append(circ_fill(64, 78, 5, OUTLINE))
    for cx, cy in ((56, 70), (72, 70), (56, 86), (72, 86)):
        p.append(circ_fill(cx, cy, 3, OUTLINE))
    p.append(path("M 92 58 Q 108 72 98 88", "none", sw=4, stroke=OUTLINE))
    p.append(spark(15, 18, 7))
    return "".join(p)


ICONS = [
    ("pen", pen), ("fountain-pen", fountain_pen), ("marker", marker),
    ("highlighter", highlighter), ("eraser", eraser), ("notebook", notebook),
    ("diary", diary), ("stamp", stamp), ("inkwell", inkwell),
    ("quill", quill), ("binder", binder), ("folder-open", folder_open),
    ("filing-cabinet", filing_cabinet), ("desk", desk),
    ("office-chair", office_chair), ("stapler", stapler),
    ("hole-puncher", hole_puncher), ("tape", tape), ("glue", glue),
    ("glue-stick", glue_stick), ("thumbtack", thumbtack),
    ("pushpin", pushpin), ("whiteboard", whiteboard),
    ("flip-chart", flip_chart), ("projector", projector),
    ("presentation-screen", presentation_screen), ("desk-lamp", desk_lamp),
    ("wastebasket", wastebasket), ("planner", planner), ("agenda", agenda),
    ("notepad", notepad), ("sticky-notes", sticky_notes),
    ("index-cards", index_cards), ("business-card", business_card),
    ("id-card", id_card), ("badge", badge), ("lanyard", lanyard),
    ("name-tag", name_tag), ("letter", letter), ("postcard", postcard),
    ("package", package), ("parcel", parcel), ("mailbox", mailbox),
    ("inbox", inbox), ("outbox", outbox), ("archive", archive),
    ("shredder", shredder), ("copy-machine", copy_machine),
    ("fax-machine", fax_machine), ("telephone", telephone),
]

if __name__ == "__main__":
    n = 0
    for name, fn in ICONS:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(ICONS)} SVGs novos gravados")
