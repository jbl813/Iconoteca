#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de ANIMAIS (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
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
def head(cx, cy, rx, ry, base, shadow, light):
    """Cabeça elíptica: base, sombra (elipse inferior), luz, contorno."""
    return [path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", base),
            path_fill(f"M {cx-rx*0.72} {cy+ry*0.45} A {rx*0.72} {ry*0.32} 0 0 0 {cx+rx*0.72} {cy+ry*0.45} Z", shadow),
            light_line(round(cx-rx*0.55), round(cy-ry*0.45), round(cx-rx*0.2), round(cy-ry*0.7), light, sw=8),
            path(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", "none")]

def head_circ(cx, cy, r, base, shadow, light):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx-r*0.55), round(cy-r*0.45), round(cx-r*0.2), round(cy-r*0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def ear_tri(pts, fill, inner_pts=None, inner_fill=None):
    p = [polygon(pts, fill)]
    if inner_pts:
        p.append(polygon(inner_pts, inner_fill, sw=4))
    return p

def ear_round(cx, cy, r, fill, inner_r=None, inner_fill=None):
    p = [circ(cx, cy, r, fill)]
    if inner_r:
        p.append(circ(cx, cy, inner_r, inner_fill, sw=4))
    return p

def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def eyes(y, dx, r=5):
    return eye(64 - dx, y, r) + eye(64 + dx, y, r)

def nose(x, y, rx=9, ry=7, fill=OUTLINE):
    return path_fill(f"M {x-rx} {y} A {rx} {ry} 0 1 0 {x+rx} {y} A {rx} {ry} 0 1 0 {x-rx} {y} Z", fill)

def muzzle(cx, cy, rx, ry, fill=NEUTRAL_LIGHT):
    return [path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", fill),
            path(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", "none", sw=4)]

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 dog
def dog():
    o, os_, ol = FAM["laranja"]
    p = []
    # orelhas caídas
    p.append(path_fill("M 22 44 Q 18 78 30 96 Q 44 100 44 78 L 44 44 Z", os_))
    p.append(path("M 22 44 Q 18 78 30 96 Q 44 100 44 78 L 44 44 Z", "none"))
    p.append(path_fill("M 106 44 Q 110 78 98 96 Q 84 100 84 78 L 84 44 Z", os_))
    p.append(path("M 106 44 Q 110 78 98 96 Q 84 100 84 78 L 84 44 Z", "none"))
    p += head(64, 64, 44, 40, o, os_, ol)
    p += muzzle(64, 82, 26, 16)
    p.append(nose(64, 70))
    p.append(line(64, 77, 64, 84, OUTLINE))
    p.append(eyes(56, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 cat
def cat():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += ear_tri("34,38 44,12 62,34", a, "40,32 45,20 56,30", FAM["rosa"][2])
    p += ear_tri("94,38 84,12 66,34", a, "88,32 83,20 72,30", FAM["rosa"][2])
    p += head(64, 66, 42, 38, a, a_s, a_l)
    p.append(nose(64, 74, 7, 5, FAM["rosa"][0]))
    p.append(eyes(58, 18))
    # bigodes
    p.append(line(16, 72, 36, 76, OUTLINE))
    p.append(line(16, 84, 36, 82, OUTLINE))
    p.append(line(112, 72, 92, 76, OUTLINE))
    p.append(line(112, 84, 92, 82, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 bird
def bird():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(line(56, 22, 64, 12, OUTLINE, sw=5))
    p.append(line(68, 20, 72, 10, OUTLINE, sw=5))
    p += head_circ(64, 62, 40, b, bs, bl)
    p.append(polygon("62,64 98,72 62,82", o))
    p.append(line(64, 72, 84, 72, OUTLINE))
    p.append(eye(52, 54))
    p.append(path("M 34 84 Q 48 96 64 92", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 fish
def fish():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(polygon("98,64 118,44 118,84", cs))
    p += head(60, 64, 44, 30, c, cs, cl)
    p.append(polygon("52,36 62,18 72,36", cs))
    p.append(eye(40, 56))
    p.append(path("M 66 44 Q 74 64 66 84", "none", sw=4, stroke=OUTLINE))
    p.append(line(24, 68, 32, 68, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 lion
def lion():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p += head_circ(64, 64, 50, o, os_, ol)
    p += ear_round(32, 34, 10, o, 6, ol)
    p += ear_round(96, 34, 10, o, 6, ol)
    p += head_circ(64, 66, 31, a, a_s, a_l)
    p += muzzle(64, 78, 20, 12)
    p.append(nose(64, 68))
    p.append(eyes(58, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 elephant
def elephant():
    p = []
    # orelhas grandes atrás
    p.append(path_fill("M 30 40 Q 8 60 16 88 Q 28 102 40 88 L 40 44 Z", NEUTRAL_MID))
    p.append(path("M 30 40 Q 8 60 16 88 Q 28 102 40 88 L 40 44 Z", "none"))
    p.append(path_fill("M 98 40 Q 120 60 112 88 Q 100 102 88 88 L 88 44 Z", NEUTRAL_MID))
    p.append(path("M 98 40 Q 120 60 112 88 Q 100 102 88 88 L 88 44 Z", "none"))
    p += head(64, 60, 40, 38, NEUTRAL_DARK, "#6E7A94" if False else NEUTRAL_MID, NEUTRAL_LIGHT)
    # tromba (traço duplo cinza)
    p.append(double_path("M 64 74 C 64 88 58 96 64 106", NEUTRAL_DARK, w=14, ow=24))
    p.append(eyes(52, 18))
    # presas
    p.append(polygon("44,88 52,88 48,102", WHITE, sw=4))
    p.append(polygon("84,88 76,88 80,102", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 butterfly
def butterfly():
    r, rs, rl = FAM["roxo"]
    ro, ros, rol = FAM["rosa"]
    p = []
    # asas superiores
    p.append(path_fill("M 60 30 Q 28 12 22 44 Q 20 72 58 66 Z", r))
    p.append(path("M 60 30 Q 28 12 22 44 Q 20 72 58 66 Z", "none"))
    p.append(path_fill("M 68 30 Q 100 12 106 44 Q 108 72 70 66 Z", r))
    p.append(path("M 68 30 Q 100 12 106 44 Q 108 72 70 66 Z", "none"))
    # asas inferiores
    p.append(path_fill("M 58 72 Q 30 72 30 92 Q 32 108 58 100 Z", ro))
    p.append(path("M 58 72 Q 30 72 30 92 Q 32 108 58 100 Z", "none"))
    p.append(path_fill("M 70 72 Q 98 72 98 92 Q 96 108 70 100 Z", ro))
    p.append(path("M 70 72 Q 98 72 98 92 Q 96 108 70 100 Z", "none"))
    # manchas nas asas
    p.append(circ_fill(40, 44, 6, rl))
    p.append(circ_fill(88, 44, 6, rl))
    # corpo + antenas
    p.append(rect_fill(58, 34, 12, 66, 6, OUTLINE))
    p.append(rect(58, 34, 12, 66, 6, "none", sw=4))
    p.append(line(60, 34, 48, 16, OUTLINE, sw=5))
    p.append(line(68, 34, 80, 16, OUTLINE, sw=5))
    p.append(circ_fill(48, 14, 4, OUTLINE))
    p.append(circ_fill(80, 14, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 bee
def bee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas
    p.append(path_fill("M 40 40 Q 30 18 52 20 Q 62 26 56 42 Z", WHITE))
    p.append(path("M 40 40 Q 30 18 52 20 Q 62 26 56 42 Z", "none", sw=4))
    p.append(path_fill("M 88 40 Q 98 18 76 20 Q 66 26 72 42 Z", WHITE))
    p.append(path("M 88 40 Q 98 18 76 20 Q 66 26 72 42 Z", "none", sw=4))
    p += head(64, 68, 40, 30, a, a_s, a_l)
    # listras curvas
    p.append(path("M 52 42 Q 46 68 52 94", "none", sw=8, stroke=OUTLINE))
    p.append(path("M 76 42 Q 82 68 76 94", "none", sw=8, stroke=OUTLINE))
    p.append(eye(40, 62))
    p.append(polygon("100,64 114,70 100,76", OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 snake
def snake():
    g, gs, gl = FAM["verde"]
    p = []
    # corpo em S (traço duplo verde)
    p.append(double_path("M 52 44 C 24 58 104 72 84 90 C 70 102 52 100 46 114", g, w=18, ow=28))
    # cabeça
    p += head_circ(54, 28, 17, g, gs, gl)
    p.append(eye(48, 24, 4))
    p.append(eye(60, 24, 4))
    # língua bifurcada
    p.append(line(54, 44, 48, 54, FAM["vermelho"][0], sw=4))
    p.append(line(54, 44, 60, 54, FAM["vermelho"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 horse
def horse():
    o, os_, ol = FAM["laranja"]
    p = []
    # orelhas
    p += ear_tri("48,26 52,8 64,22", o, None, None)
    p += ear_tri("80,26 76,8 64,22", o, None, None)
    # crina (lado esquerdo)
    p.append(path_fill("M 44 22 Q 30 50 36 84 L 46 84 Q 42 50 50 26 Z", os_))
    p.append(path("M 44 22 Q 30 50 36 84 L 46 84 Q 42 50 50 26 Z", "none", sw=4))
    # focinho longo
    p.append(rect_fill(44, 20, 40, 66, 14, o))
    p.append(rect_fill(40, 70, 48, 26, 12, ol))
    p.append(rect(44, 20, 40, 66, 14, "none"))
    p.append(rect(40, 70, 48, 26, 12, "none", sw=4))
    # listra branca na testa + topete
    p.append(path_fill("M 60 24 L 68 24 L 66 68 L 62 68 Z", ol))
    p.append(polygon("58,20 64,6 70,20", os_, sw=4))
    p.append(eyes(36, 18))
    p.append(circ_fill(54, 84, 4, OUTLINE))
    p.append(circ_fill(74, 84, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 cow
def cow():
    p = []
    # chifres
    p.append(path_fill("M 34 34 Q 26 18 40 16 Q 44 26 40 34 Z", FAM["amarelo"][2]))
    p.append(path("M 34 34 Q 26 18 40 16 Q 44 26 40 34 Z", "none", sw=4))
    p.append(path_fill("M 94 34 Q 102 18 88 16 Q 84 26 88 34 Z", FAM["amarelo"][2]))
    p.append(path("M 94 34 Q 102 18 88 16 Q 84 26 88 34 Z", "none", sw=4))
    # orelhas
    p += ear_round(24, 58, 12, FAM["rosa"][2], 7, FAM["rosa"][0])
    p += ear_round(104, 58, 12, FAM["rosa"][2], 7, FAM["rosa"][0])
    p += head(64, 62, 44, 38, WHITE, NEUTRAL_MID, WHITE)
    # mancha na testa
    p.append(path_fill("M 64 28 Q 78 30 76 44 Q 64 48 52 44 Q 50 30 64 28 Z", OUTLINE))
    p += muzzle(64, 84, 30, 16, FAM["rosa"][2])
    p.append(circ_fill(54, 84, 4, OUTLINE))
    p.append(circ_fill(74, 84, 4, OUTLINE))
    p.append(eyes(56, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 pig
def pig():
    r, rs, rl = FAM["rosa"]
    p = []
    p += ear_tri("36,36 30,14 54,28", rs, "38,30 35,20 48,26", rl)
    p += ear_tri("92,36 98,14 74,28", rs, "90,30 93,20 80,26", rl)
    p += head_circ(64, 66, 42, r, rs, rl)
    p += muzzle(64, 80, 20, 12, rs)
    p.append(circ_fill(58, 80, 3, OUTLINE))
    p.append(circ_fill(70, 80, 3, OUTLINE))
    p.append(eyes(58, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 rabbit
def rabbit():
    p = []
    # orelhas longas
    p.append(rect_fill(44, 8, 14, 46, 7, NEUTRAL_LIGHT))
    p.append(rect(44, 8, 14, 46, 7, "none", sw=4))
    p.append(rect_fill(70, 8, 14, 46, 7, NEUTRAL_LIGHT))
    p.append(rect(70, 8, 14, 46, 7, "none", sw=4))
    p.append(rect_fill(48, 16, 6, 30, 3, FAM["rosa"][2]))
    p.append(rect_fill(74, 16, 6, 30, 3, FAM["rosa"][2]))
    p += head(64, 72, 38, 34, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    p.append(nose(64, 76, 7, 5, FAM["rosa"][0]))
    p.append(eyes(62, 18))
    p.append(rect_fill(60, 88, 8, 10, 3, WHITE))
    p.append(rect(60, 88, 8, 10, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 fox
def fox():
    o, os_, ol = FAM["laranja"]
    p = []
    p += ear_tri("34,40 38,12 60,34", o, "40,32 42,20 54,30", WHITE)
    p += ear_tri("94,40 90,12 68,34", o, "88,32 86,20 74,30", WHITE)
    p += head(64, 66, 42, 38, o, os_, ol)
    p += muzzle(64, 82, 26, 14, WHITE)
    p.append(nose(64, 72))
    p.append(line(48, 56, 58, 60, OUTLINE, sw=5))
    p.append(line(80, 56, 70, 60, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 bear
def bear():
    o, os_, ol = FAM["laranja"]
    p = []
    p += ear_round(32, 32, 14, o, 7, os_)
    p += ear_round(96, 32, 14, o, 7, os_)
    p += head_circ(64, 66, 44, o, os_, ol)
    p += muzzle(64, 82, 26, 16, ol)
    p.append(nose(64, 72, 10, 7))
    p.append(eyes(58, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 panda
def panda():
    p = []
    p.append(circ_fill(32, 28, 13, OUTLINE))
    p.append(circ_fill(96, 28, 13, OUTLINE))
    p += head_circ(64, 66, 44, WHITE, NEUTRAL_MID, WHITE)
    # manchas dos olhos
    p.append(path_fill("M 38 50 Q 46 44 52 52 Q 54 64 46 68 Q 38 64 38 50 Z", OUTLINE))
    p.append(path_fill("M 90 50 Q 82 44 76 52 Q 74 64 82 68 Q 90 64 90 50 Z", OUTLINE))
    p.append(circ_fill(46, 58, 3, WHITE))
    p.append(circ_fill(82, 58, 3, WHITE))
    p.append(nose(64, 76, 8, 6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 monkey
def monkey():
    o, os_, ol = FAM["laranja"]
    p = []
    p += ear_round(22, 62, 12, ol, 6, o)
    p += ear_round(106, 62, 12, ol, 6, o)
    p += head_circ(64, 64, 42, o, os_, ol)
    p += head(64, 68, 30, 28, ol, os_, ol)
    p.append(eyes(58, 18))
    p.append(nose(64, 70, 6, 5))
    p.append(path("M 52 82 Q 64 90 76 82", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 penguin
def penguin():
    p = []
    p += head(64, 66, 40, 46, NEUTRAL_DARK, "#5A6579" if False else NEUTRAL_MID, NEUTRAL_LIGHT)
    # barriga branca
    p.append(path_fill("M 42 78 Q 64 70 86 78 Q 88 104 64 108 Q 40 104 42 78 Z", WHITE))
    p.append(circ_fill(52, 52, 7, WHITE))
    p.append(circ_fill(76, 52, 7, WHITE))
    p.append(circ_fill(52, 52, 3, OUTLINE))
    p.append(circ_fill(76, 52, 3, OUTLINE))
    p.append(polygon("56,62 72,62 64,74", FAM["laranja"][0]))
    p.append(path_fill("M 40 110 Q 48 104 56 110 Q 48 114 40 110 Z", FAM["laranja"][0]))
    p.append(path_fill("M 72 110 Q 80 104 88 110 Q 80 114 72 110 Z", FAM["laranja"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 owl
def owl():
    o, os_, ol = FAM["laranja"]
    p = []
    p += ear_tri("34,36 40,16 54,32", o)
    p += ear_tri("94,36 88,16 74,32", o)
    p += head(64, 66, 42, 44, o, os_, ol)
    p.append(circ_fill(48, 56, 14, WHITE))
    p.append(circ_fill(80, 56, 14, WHITE))
    p.append(circ(48, 56, 14, "none", sw=4))
    p.append(circ(80, 56, 14, "none", sw=4))
    p.append(circ_fill(48, 56, 6, OUTLINE))
    p.append(circ_fill(80, 56, 6, OUTLINE))
    p.append(polygon("58,68 70,68 64,80", FAM["amarelo"][0]))
    p.append(path("M 44 92 Q 64 100 84 92", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 frog
def frog():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(44, 32, 15, g))
    p.append(circ(44, 32, 15, "none"))
    p.append(circ_fill(84, 32, 15, g))
    p.append(circ(84, 32, 15, "none"))
    p.append(circ_fill(44, 32, 6, OUTLINE))
    p.append(circ_fill(84, 32, 6, OUTLINE))
    p.append(circ_fill(46, 30, 2, WHITE))
    p.append(circ_fill(86, 30, 2, WHITE))
    p += head(64, 70, 46, 34, g, gs, gl)
    p.append(circ_fill(54, 64, 3, OUTLINE))
    p.append(circ_fill(74, 64, 3, OUTLINE))
    p.append(path("M 40 80 Q 64 94 88 80", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 turtle
def turtle():
    g, gs, gl = FAM["verde"]
    p = []
    # cabeça
    p += head_circ(64, 28, 14, g, gs, gl)
    p.append(eye(58, 26, 4))
    p.append(eye(70, 26, 4))
    # casco
    p += head(64, 74, 46, 34, g, gs, gl)
    p.append(line(64, 42, 64, 106, OUTLINE))
    p.append(line(30, 74, 98, 74, OUTLINE))
    p.append(path("M 42 52 Q 64 42 86 52", "none", sw=4, stroke=OUTLINE))
    # patinhas
    p.append(path_fill("M 24 96 Q 30 88 38 96 Q 30 104 24 96 Z", gs))
    p.append(path_fill("M 90 96 Q 98 88 104 96 Q 98 104 90 96 Z", gs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 shark
def shark():
    p = []
    # cauda
    p.append(polygon("100,64 118,44 118,84", NEUTRAL_DARK))
    # corpo
    p += head(58, 64, 44, 26, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # barriga branca
    p.append(path_fill("M 22 70 Q 58 84 92 70 Q 58 90 22 70 Z", WHITE))
    # barbatana dorsal
    p.append(polygon("48,42 60,18 74,42", NEUTRAL_DARK))
    p.append(eye(34, 56))
    p.append(line(52, 52, 52, 76, OUTLINE))
    p.append(line(62, 52, 62, 76, OUTLINE))
    p.append(path("M 20 72 Q 30 78 40 74", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 whale
def whale():
    b, bs, bl = FAM["azul"]
    p = []
    # jato d'água
    p.append(circ_fill(52, 18, 5, FAM["ciano"][0]))
    p.append(circ_fill(64, 12, 6, FAM["ciano"][0]))
    p.append(circ_fill(76, 18, 5, FAM["ciano"][0]))
    # cauda
    p.append(polygon("100,64 118,46 116,66", b))
    p.append(polygon("100,64 118,82 116,62", b))
    p += head(60, 66, 48, 32, b, bs, bl)
    p.append(path_fill("M 20 74 Q 60 88 96 74 Q 60 96 20 74 Z", bl))
    p.append(eye(36, 58))
    p.append(path("M 22 72 Q 34 80 46 76", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 octopus
def octopus():
    r, rs, rl = FAM["roxo"]
    p = []
    # tentáculos (atrás da cabeça)
    p.append(double_path("M 38 76 C 30 92 44 100 38 114", r, w=12, ow=20))
    p.append(double_path("M 54 82 C 48 96 60 102 54 114", r, w=12, ow=20))
    p.append(double_path("M 74 82 C 80 96 68 102 74 114", r, w=12, ow=20))
    p.append(double_path("M 90 76 C 98 92 84 100 90 114", r, w=12, ow=20))
    p += head_circ(64, 50, 36, r, rs, rl)
    p.append(circ_fill(50, 48, 9, WHITE))
    p.append(circ_fill(78, 48, 9, WHITE))
    p.append(circ(50, 48, 9, "none", sw=4))
    p.append(circ(78, 48, 9, "none", sw=4))
    p.append(circ_fill(50, 48, 4, OUTLINE))
    p.append(circ_fill(78, 48, 4, OUTLINE))
    p.append(path("M 54 66 Q 64 72 74 66", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 crab
def crab():
    v, vs, vl = FAM["vermelho"]
    p = []
    # garras
    p.append(circ_fill(20, 48, 16, v))
    p.append(circ(20, 48, 16, "none"))
    p.append(circ_fill(108, 48, 16, v))
    p.append(circ(108, 48, 16, "none"))
    p.append(line(20, 34, 20, 44, OUTLINE))
    p.append(line(108, 34, 108, 44, OUTLINE))
    # olhos em hastes
    p.append(line(50, 44, 50, 28, OUTLINE, sw=5))
    p.append(line(78, 44, 78, 28, OUTLINE, sw=5))
    p.append(circ_fill(50, 24, 6, OUTLINE))
    p.append(circ_fill(78, 24, 6, OUTLINE))
    # corpo
    p += head(64, 68, 46, 26, v, vs, vl)
    # perninhas
    p.append(line(22, 74, 12, 84, OUTLINE, sw=5))
    p.append(line(22, 84, 14, 94, OUTLINE, sw=5))
    p.append(line(106, 74, 116, 84, OUTLINE, sw=5))
    p.append(line(106, 84, 114, 94, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 lobster
def lobster():
    v, vs, vl = FAM["vermelho"]
    p = []
    # garras grandes
    p.append(circ_fill(28, 38, 15, v))
    p.append(circ(28, 38, 15, "none"))
    p.append(circ_fill(100, 38, 15, v))
    p.append(circ(100, 38, 15, "none"))
    # antenas
    p.append(line(56, 24, 44, 8, OUTLINE, sw=5))
    p.append(line(72, 24, 84, 8, OUTLINE, sw=5))
    # corpo vertical
    p.append(rect_fill(50, 26, 28, 58, 12, v))
    p.append(rect_fill(50, 68, 28, 16, 8, vs))
    p.append(rect(50, 26, 28, 58, 12, "none"))
    p.append(line(50, 44, 78, 44, OUTLINE))
    p.append(line(50, 58, 78, 58, OUTLINE))
    # leque da cauda
    p.append(path_fill("M 50 84 L 40 108 Q 64 116 78 108 L 68 84 Z", vs))
    p.append(path("M 50 84 L 40 108 Q 64 116 78 108 L 68 84 Z", "none", sw=4))
    p.append(eye(58, 34, 4))
    p.append(eye(70, 34, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 snail
def snail():
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # corpo (lesma)
    p.append(path_fill("M 18 92 Q 18 82 30 82 L 96 82 Q 110 82 110 94 Q 110 104 96 104 L 30 104 Q 18 104 18 92 Z", g))
    p.append(path("M 18 92 Q 18 82 30 82 L 96 82 Q 110 82 110 94 Q 110 104 96 104 L 30 104 Q 18 104 18 92 Z", "none"))
    # concha
    p += head_circ(58, 58, 34, o, os_, ol)
    p.append(path("M 58 58 m -18 0 A 18 18 0 1 1 76 58 A 10 10 0 1 1 58 58", "none", sw=5, stroke=os_))
    # hastes dos olhos
    p.append(line(88, 74, 96, 56, OUTLINE, sw=5))
    p.append(line(100, 76, 108, 60, OUTLINE, sw=5))
    p.append(circ_fill(97, 53, 5, OUTLINE))
    p.append(circ_fill(109, 57, 5, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 ladybug
def ladybug():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += head_circ(64, 66, 42, v, vs, vl)
    # cabeça escura
    p.append(path_fill("M 26 52 A 42 42 0 0 1 102 52 L 102 40 Q 64 28 26 40 Z", OUTLINE))
    p.append(line(64, 40, 64, 106, OUTLINE))
    # bolinhas
    for (x, y) in [(44, 62), (84, 62), (40, 84), (88, 84), (52, 96), (76, 96)]:
        p.append(circ_fill(x, y, 5, OUTLINE))
    p.append(eye(52, 34, 4))
    p.append(eye(76, 34, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 ant
def ant():
    v, vs, vl = FAM["vermelho"]
    p = []
    # pernas
    for (x1, y1, x2, y2) in [(52, 66, 36, 52), (56, 76, 40, 88), (74, 60, 88, 46), (78, 72, 92, 86)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=5))
    # três segmentos
    p += head_circ(34, 86, 16, v, vs, vl)
    p += head_circ(64, 64, 18, v, vs, vl)
    p += head_circ(94, 42, 16, v, vs, vl)
    # antenas
    p.append(line(100, 30, 110, 16, OUTLINE, sw=5))
    p.append(line(88, 28, 82, 14, OUTLINE, sw=5))
    p.append(circ_fill(111, 14, 4, OUTLINE))
    p.append(circ_fill(81, 12, 4, OUTLINE))
    p.append(eye(98, 38, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 spider
def spider():
    p = []
    # pernas (8)
    for (x1, y1, x2, y2) in [(44, 58, 22, 44), (42, 70, 18, 70), (44, 82, 24, 96), (48, 92, 36, 108),
                             (84, 58, 106, 44), (86, 70, 110, 70), (84, 82, 104, 96), (80, 92, 92, 108)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=6))
    # cabeça + corpo
    p += head_circ(64, 42, 14, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += head_circ(64, 72, 26, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(58, 40, 3, WHITE))
    p.append(circ_fill(70, 40, 3, WHITE))
    p.append(circ_fill(58, 40, 1, OUTLINE))
    p.append(circ_fill(70, 40, 1, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 bat
def bat():
    r, rs, rl = FAM["roxo"]
    p = []
    # asas
    p.append(path_fill("M 56 56 Q 20 40 16 70 Q 28 66 34 78 Q 44 72 48 84 L 58 76 Z", r))
    p.append(path("M 56 56 Q 20 40 16 70 Q 28 66 34 78 Q 44 72 48 84 L 58 76 Z", "none"))
    p.append(path_fill("M 72 56 Q 108 40 112 70 Q 100 66 94 78 Q 84 72 80 84 L 70 76 Z", r))
    p.append(path("M 72 56 Q 108 40 112 70 Q 100 66 94 78 Q 84 72 80 84 L 70 76 Z", "none"))
    # corpo
    p += head(64, 66, 18, 26, rs, rs, rl)
    p += ear_tri("52,48 54,30 64,44", rs)
    p += ear_tri("76,48 74,30 64,44", rs)
    p.append(eyes(64, 18))
    p.append(polygon("58,80 62,88 66,80", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 deer
def deer():
    o, os_, ol = FAM["laranja"]
    p = []
    # chifres (galhos)
    p.append(double_path("M 44 34 C 36 22 30 16 24 12", NEUTRAL_DARK, w=8, ow=16))
    p.append(double_path("M 40 30 L 28 22", NEUTRAL_DARK, w=7, ow=14))
    p.append(double_path("M 84 34 C 92 22 98 16 104 12", NEUTRAL_DARK, w=8, ow=16))
    p.append(double_path("M 88 30 L 100 22", NEUTRAL_DARK, w=7, ow=14))
    p += ear_round(26, 52, 11, o, 6, ol)
    p += ear_round(102, 52, 11, o, 6, ol)
    p += head(64, 66, 40, 38, o, os_, ol)
    p += muzzle(64, 84, 24, 14, ol)
    p.append(nose(64, 74))
    p.append(eyes(58, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 wolf
def wolf():
    p = []
    p += ear_tri("34,40 38,12 60,34", NEUTRAL_DARK, "40,32 42,20 54,30", NEUTRAL_MID)
    p += ear_tri("94,40 90,12 68,34", NEUTRAL_DARK, "88,32 86,20 74,30", NEUTRAL_MID)
    p += head(64, 66, 42, 38, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += muzzle(64, 82, 26, 14, NEUTRAL_MID)
    p.append(nose(64, 72))
    p.append(line(48, 56, 58, 60, OUTLINE, sw=5))
    p.append(line(80, 56, 70, 60, OUTLINE, sw=5))
    p.append(line(64, 36, 64, 46, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 koala
def koala():
    p = []
    p += ear_round(26, 34, 19, NEUTRAL_DARK, 10, NEUTRAL_MID)
    p += ear_round(102, 34, 19, NEUTRAL_DARK, 10, NEUTRAL_MID)
    p += head_circ(64, 66, 44, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(path_fill("M 56 66 Q 64 58 72 66 Q 72 82 64 86 Q 56 82 56 66 Z", OUTLINE))
    p.append(eyes(56, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 kangaroo
def kangaroo():
    o, os_, ol = FAM["laranja"]
    p = []
    # orelhas longas
    p.append(rect_fill(44, 12, 13, 40, 6, o))
    p.append(rect(44, 12, 13, 40, 6, "none", sw=4))
    p.append(rect_fill(71, 12, 13, 40, 6, o))
    p.append(rect(71, 12, 13, 40, 6, "none", sw=4))
    p.append(rect_fill(48, 20, 5, 24, 2, ol))
    p.append(rect_fill(75, 20, 5, 24, 2, ol))
    p += head(64, 70, 40, 36, o, os_, ol)
    p += muzzle(64, 84, 24, 14, ol)
    p.append(nose(64, 74))
    p.append(eyes(58, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 giraffe
def giraffe():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    # ossicones
    p.append(line(54, 22, 50, 10, OUTLINE, sw=5))
    p.append(line(74, 22, 78, 10, OUTLINE, sw=5))
    p.append(circ_fill(50, 10, 5, OUTLINE))
    p.append(circ_fill(78, 10, 5, OUTLINE))
    # orelhas
    p += ear_round(26, 48, 10, a, 5, a_l)
    p += ear_round(102, 48, 10, a, 5, a_l)
    # focinho longo
    p.append(rect_fill(46, 20, 36, 56, 14, a))
    p.append(rect_fill(42, 66, 44, 26, 12, a_l))
    p.append(rect(46, 20, 36, 56, 14, "none"))
    p.append(rect(42, 66, 44, 26, 12, "none", sw=4))
    # manchas
    p.append(path_fill("M 52 32 Q 60 28 62 36 Q 56 42 50 38 Z", os_))
    p.append(path_fill("M 74 48 Q 80 46 80 54 Q 74 58 70 54 Z", os_))
    p.append(path_fill("M 56 58 Q 62 56 64 62 Q 58 66 54 62 Z", os_))
    p.append(eyes(44, 16, 6))
    p.append(circ_fill(54, 80, 4, OUTLINE))
    p.append(circ_fill(74, 80, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 zebra
def zebra():
    p = []
    # orelhas
    p += ear_tri("48,26 52,8 64,22", WHITE, "52,20 54,14 60,20", OUTLINE)
    p += ear_tri("80,26 76,8 64,22", WHITE, "76,20 74,14 68,20", OUTLINE)
    # crina escura
    p.append(path_fill("M 46 20 Q 40 48 44 76 L 52 76 Q 48 48 54 22 Z", OUTLINE))
    # focinho longo listrado
    p.append(rect_fill(46, 20, 36, 58, 14, WHITE))
    p.append(rect_fill(42, 68, 44, 26, 12, NEUTRAL_DARK))
    p.append(rect(46, 20, 36, 58, 14, "none"))
    p.append(rect(42, 68, 44, 26, 12, "none", sw=4))
    p.append(line(48, 32, 80, 32, OUTLINE, sw=5))
    p.append(line(48, 48, 80, 48, OUTLINE, sw=5))
    p.append(line(48, 62, 80, 62, OUTLINE, sw=5))
    p.append(eyes(36, 16))
    p.append(circ_fill(54, 82, 4, WHITE))
    p.append(circ_fill(74, 82, 4, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 hippo
def hippo():
    p = []
    p += ear_round(34, 34, 10, NEUTRAL_DARK, 5, NEUTRAL_MID)
    p += ear_round(94, 34, 10, NEUTRAL_DARK, 5, NEUTRAL_MID)
    p += head(64, 66, 48, 36, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # narinas grandes no focinho
    p.append(circ_fill(48, 58, 7, OUTLINE))
    p.append(circ_fill(80, 58, 7, OUTLINE))
    p.append(eyes(54, 12))
    # boca + dentes
    p.append(path("M 40 88 Q 64 100 88 88", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(56, 92, 7, 8, 2, WHITE))
    p.append(rect_fill(65, 92, 7, 8, 2, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 rhino
def rhino():
    p = []
    # chifre grande + segundo chifre
    p.append(polygon("58,44 72,12 82,44", NEUTRAL_LIGHT))
    p.append(polygon("82,48 90,30 96,48", NEUTRAL_MID, sw=4))
    p += ear_round(28, 52, 11, NEUTRAL_DARK, 6, NEUTRAL_MID)
    p += ear_round(100, 52, 11, NEUTRAL_DARK, 6, NEUTRAL_MID)
    p += head(64, 70, 46, 34, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eyes(58, 14))
    p.append(path("M 44 84 Q 64 92 84 84", "none", sw=4, stroke=OUTLINE))
    p.append(line(40, 60, 52, 60, OUTLINE))
    p.append(line(76, 60, 88, 60, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 crocodile
def crocodile():
    g, gs, gl = FAM["verde"]
    p = []
    # olhos em relevo
    p.append(circ_fill(42, 44, 11, g))
    p.append(circ(42, 44, 11, "none"))
    p.append(circ_fill(66, 44, 11, g))
    p.append(circ(66, 44, 11, "none"))
    p.append(circ_fill(42, 44, 4, OUTLINE))
    p.append(circ_fill(66, 44, 4, OUTLINE))
    # focinho comprido
    p.append(rect_fill(16, 52, 96, 30, 14, g))
    p.append(rect_fill(16, 72, 96, 10, 5, gs))
    p.append(rect(16, 52, 96, 30, 14, "none"))
    p.append(line(16, 66, 112, 66, OUTLINE))
    # dentes
    for x in (30, 48, 66, 84, 100):
        p.append(polygon(f"{x},66 {x+6},66 {x+3},76", WHITE, sw=4))
    # crista dorsal
    p.append(polygon("24,52 30,40 36,52", gs, sw=4))
    p.append(polygon("56,52 62,40 68,52", gs, sw=4))
    p.append(polygon("88,52 94,40 100,52", gs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 eagle
def eagle():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # pescoço / penas
    p.append(path_fill("M 34 84 Q 64 72 94 84 L 94 104 Q 64 114 34 104 Z", o))
    p.append(path("M 34 84 Q 64 72 94 84 L 94 104 Q 64 114 34 104 Z", "none", sw=4))
    p += head(62, 56, 38, 34, WHITE, NEUTRAL_MID, WHITE)
    # bico adunco grande, em perfil para a direita (gancho na ponta)
    p.append(polygon("72,50 108,60 98,68 84,70 72,62", a))
    p.append(polygon("80,70 96,70 88,78 80,76", a_s))
    # sobrancelha feroz + olho junto à base do bico
    p.append(line(50, 40, 76, 50, OUTLINE, sw=6))
    p.append(eye(70, 50, 6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 duck
def duck():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(line(58, 24, 62, 14, OUTLINE, sw=5))
    p.append(line(68, 22, 72, 12, OUTLINE, sw=5))
    p += head_circ(64, 62, 40, a, a_s, a_l)
    # bico achatado
    p += muzzle(64, 78, 26, 12, o)
    p.append(line(44, 78, 84, 78, OUTLINE))
    p.append(eye(50, 54))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 chicken
def chicken():
    v, vs, vl = FAM["vermelho"]
    p = []
    # crista
    p.append(circ_fill(50, 24, 10, v))
    p.append(circ(50, 24, 10, "none", sw=4))
    p.append(circ_fill(64, 18, 11, v))
    p.append(circ(64, 18, 11, "none", sw=4))
    p.append(circ_fill(78, 24, 10, v))
    p.append(circ(78, 24, 10, "none", sw=4))
    p += head_circ(64, 66, 40, WHITE, NEUTRAL_MID, WHITE)
    p.append(polygon("58,68 76,72 58,78", FAM["laranja"][0]))
    # barbelas
    p.append(path_fill("M 60 80 Q 64 92 68 80 Q 64 76 60 80 Z", v))
    p.append(eye(50, 58))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 rooster
def rooster():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    # crista grande
    p.append(circ_fill(46, 22, 11, v))
    p.append(circ(46, 22, 11, "none", sw=4))
    p.append(circ_fill(64, 14, 13, v))
    p.append(circ(64, 14, 13, "none", sw=4))
    p.append(circ_fill(82, 22, 11, v))
    p.append(circ(82, 22, 11, "none", sw=4))
    p += head_circ(64, 66, 40, WHITE, NEUTRAL_MID, WHITE)
    p.append(polygon("58,66 80,72 58,80", o))
    # barbela grande
    p.append(path_fill("M 58 80 Q 58 100 66 100 Q 74 100 72 80 Q 64 76 58 80 Z", v))
    p.append(path("M 58 80 Q 58 100 66 100 Q 74 100 72 80 Q 64 76 58 80 Z", "none", sw=4))
    # penas do pescoço
    p.append(path("M 36 92 Q 48 104 64 100", "none", sw=4, stroke=os_))
    p.append(path("M 92 92 Q 80 104 64 100", "none", sw=4, stroke=os_))
    p.append(eye(50, 56))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 goat
def goat():
    p = []
    # chifres curvos
    p.append(double_path("M 44 32 C 34 20 30 12 34 8", FAM["amarelo"][2], w=8, ow=16))
    p.append(double_path("M 84 32 C 94 20 98 12 94 8", FAM["amarelo"][2], w=8, ow=16))
    # orelhas caídas
    p += ear_round(24, 56, 11, WHITE, 6, NEUTRAL_MID)
    p += ear_round(104, 56, 11, WHITE, 6, NEUTRAL_MID)
    p += head(64, 62, 40, 36, WHITE, NEUTRAL_MID, WHITE)
    p += muzzle(64, 82, 24, 14, NEUTRAL_LIGHT)
    p.append(nose(64, 72, 8, 6))
    # barbicha
    p.append(polygon("58,96 70,96 64,110", NEUTRAL_MID, sw=4))
    p.append(line(50, 56, 60, 58, OUTLINE, sw=5))
    p.append(line(78, 56, 68, 58, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 sheep
def sheep():
    p = []
    # lã (aglomerado de círculos com contorno: lê bem sobre fundo claro)
    for (x, y, r) in [(44, 50, 17), (64, 42, 19), (84, 50, 17), (40, 68, 16), (88, 68, 16), (52, 84, 15), (76, 84, 15)]:
        p.append(circ_fill(x, y, r, WHITE))
    for (x, y, r) in [(44, 50, 17), (64, 42, 19), (84, 50, 17), (40, 68, 16), (88, 68, 16), (52, 84, 15), (76, 84, 15)]:
        p.append(circ(x, y, r, "none", sw=4))
    # rosto escuro
    p += head(64, 74, 20, 16, OUTLINE, OUTLINE, OUTLINE)
    p.append(circ_fill(57, 72, 3, WHITE))
    p.append(circ_fill(71, 72, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 donkey
def donkey():
    p = []
    # orelhas bem longas
    p.append(rect_fill(42, 6, 12, 42, 6, NEUTRAL_DARK))
    p.append(rect(42, 6, 12, 42, 6, "none", sw=4))
    p.append(rect_fill(74, 6, 12, 42, 6, NEUTRAL_DARK))
    p.append(rect(74, 6, 12, 42, 6, "none", sw=4))
    p.append(rect_fill(46, 14, 4, 26, 2, NEUTRAL_MID))
    p.append(rect_fill(78, 14, 4, 26, 2, NEUTRAL_MID))
    # focinho longo
    p.append(rect_fill(46, 44, 36, 46, 14, NEUTRAL_DARK))
    p.append(rect_fill(42, 74, 44, 24, 12, NEUTRAL_MID))
    p.append(rect(46, 44, 36, 46, 14, "none"))
    p.append(rect(42, 74, 44, 24, 12, "none", sw=4))
    p.append(eyes(36, 16))
    p.append(circ_fill(54, 86, 4, OUTLINE))
    p.append(circ_fill(74, 86, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 mouse
def mouse():
    p = []
    p += ear_round(30, 32, 20, NEUTRAL_DARK, 12, FAM["rosa"][2])
    p += ear_round(98, 32, 20, NEUTRAL_DARK, 12, FAM["rosa"][2])
    p += head_circ(64, 66, 38, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(nose(64, 76, 7, 5, FAM["rosa"][0]))
    p.append(eyes(58, 18))
    p.append(line(18, 72, 38, 76, OUTLINE))
    p.append(line(18, 84, 38, 82, OUTLINE))
    p.append(line(110, 72, 90, 76, OUTLINE))
    p.append(line(110, 84, 90, 82, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 hamster
def hamster():
    o, os_, ol = FAM["laranja"]
    p = []
    p += ear_round(34, 32, 11, o, 6, ol)
    p += ear_round(94, 32, 11, o, 6, ol)
    p += head_circ(64, 66, 42, o, os_, ol)
    # bochechas
    p.append(circ_fill(44, 84, 13, ol))
    p.append(circ(44, 84, 13, "none", sw=4))
    p.append(circ_fill(84, 84, 13, ol))
    p.append(circ(84, 84, 13, "none", sw=4))
    p.append(nose(64, 72, 7, 5, FAM["rosa"][0]))
    p.append(eyes(58, 18))
    p.append(rect_fill(60, 88, 8, 8, 3, WHITE))
    p.append(rect(60, 88, 8, 8, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 chameleon
def chameleon():
    g, gs, gl = FAM["verde"]
    p = []
    # rabo enrolado
    p.append(double_path("M 96 92 C 112 92 116 78 106 72 C 98 68 94 76 100 80", g, w=10, ow=18))
    # corpo
    p += head(58, 66, 40, 28, g, gs, gl)
    # crista (casco)
    p.append(polygon("44,42 56,20 68,42", gs))
    # olho grande
    p.append(circ_fill(78, 52, 11, WHITE))
    p.append(circ(78, 52, 11, "none", sw=4))
    p.append(circ_fill(80, 52, 5, OUTLINE))
    # perninhas
    p.append(line(36, 90, 30, 106, OUTLINE, sw=5))
    p.append(line(58, 92, 58, 108, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

ANIMALS = [
    ("dog", dog), ("cat", cat), ("bird", bird), ("fish", fish), ("lion", lion),
    ("elephant", elephant), ("butterfly", butterfly), ("bee", bee), ("snake", snake),
    ("horse", horse), ("cow", cow), ("pig", pig), ("rabbit", rabbit), ("fox", fox),
    ("bear", bear), ("panda", panda), ("monkey", monkey), ("penguin", penguin),
    ("owl", owl), ("frog", frog), ("turtle", turtle), ("shark", shark),
    ("whale", whale), ("octopus", octopus), ("crab", crab), ("lobster", lobster),
    ("snail", snail), ("ladybug", ladybug), ("ant", ant), ("spider", spider),
    ("bat", bat), ("deer", deer), ("wolf", wolf), ("koala", koala),
    ("kangaroo", kangaroo), ("giraffe", giraffe), ("zebra", zebra), ("hippo", hippo),
    ("rhino", rhino), ("crocodile", crocodile), ("eagle", eagle), ("duck", duck),
    ("chicken", chicken), ("rooster", rooster), ("goat", goat), ("sheep", sheep),
    ("donkey", donkey), ("mouse", mouse), ("hamster", hamster), ("chameleon", chameleon),
]

if __name__ == "__main__":
    assert len(ANIMALS) == 50, len(ANIMALS)
    for name, fn in ANIMALS:
        save(name, fn())
