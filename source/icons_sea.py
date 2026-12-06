#!/usr/bin/env python3
"""ICONOTECA — fonte: Mar e Praia (50 icones).
Estilo Lineal Color (mesmo kit do Pacote 1): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada de kit.py, objeto APERTADO (100-112).
Gera source/svg/<nome>.svg (so a fonte; os 10 estilos sao outro passo).
Nao sobrescreve arquivos existentes.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("PULAR (ja existe):", name)
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

def wave(y, x0=16, x1=112):
    c = FAM["ciano"][0]
    return path("M %s %s Q %s %s %s %s T %s %s" % (x0, y, x0 + 16, y - 8, x0 + 32, y, x1, y),
                "none", sw=4, stroke=c)

def hull(y0, y1, x0, x1, fill, shadow):
    d = "M %s %s L %s %s L %s %s L %s %s Z" % (x0, y0, x1, y0, x1 - 10, y1, x0 + 10, y1)
    ds = "M %s %s L %s %s L %s %s L %s %s Z" % (x0 + 6, y1 - 12, x1 - 6, y1 - 12, x1 - 10, y1, x0 + 10, y1)
    return [path_fill(d, fill), path_fill(ds, shadow), path(d, "none")]

def mast(x, y0, y1):
    return line(x, y0, x, y1, OUTLINE, sw=6)

# ================================================================ 1 bodyboard
def bodyboard():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 18 64 Q 18 56 30 56 L 102 56 Q 114 56 114 68 Q 114 80 102 80 L 30 80 Q 18 80 18 64 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 18 72 L 114 72 Q 114 80 102 80 L 30 80 Q 18 80 18 72 Z", cs))
    p.append(light_line(28, 62, 52, 62, cl, sw=6))
    p.append(path(d, "none"))
    p.append(line(30, 68, 100, 68, WHITE, sw=4))
    p.append(line(96, 80, 108, 96, OUTLINE, sw=4))
    p.append(wave(104))
    p.append(spark(110, 22, 8))
    return "".join(p)

# ================================================================ 2 paddleboard
def paddleboard():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 14 84 Q 14 78 26 78 L 102 78 Q 114 78 114 86 Q 114 94 102 94 L 26 94 Q 14 94 14 84 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 14 88 L 114 88 Q 114 94 102 94 L 26 94 Q 14 94 14 88 Z", a_s))
    p.append(light_line(24, 83, 48, 83, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(line(64, 44, 64, 78, OUTLINE, sw=6))
    p.append(line(56, 58, 72, 58, OUTLINE, sw=5))
    p.append(line(64, 78, 54, 78, OUTLINE, sw=5))
    p.append(circ_fill(64, 34, 9, WHITE))
    p.append(circ(64, 34, 9, "none"))
    p.append(line(88, 16, 100, 80, OUTLINE, sw=6))
    p.append(polygon("96,12 110,22 98,30 88,20", FAM["ciano"][0]))
    p.append(wave(108))
    p.append(spark(20, 22, 8))
    return "".join(p)

# ================================================================ 3 kayak
def kayak():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 12 70 Q 12 60 30 60 L 98 60 Q 116 60 116 70 Q 116 80 98 80 L 30 80 Q 12 80 12 70 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 12 74 L 116 74 Q 116 80 98 80 L 30 80 Q 12 80 12 74 Z", vs))
    p.append(light_line(24, 65, 46, 65, vl, sw=5))
    p.append(path(d, "none"))
    p.append(circ_fill(64, 70, 12, OUTLINE))
    p.append(circ(64, 70, 12, "none"))
    p.append(circ_fill(64, 66, 6, WHITE))
    p.append(circ(64, 66, 6, "none"))
    p.append(line(28, 44, 100, 92, OUTLINE, sw=6))
    p.append(polygon("20,38 34,44 28,54 16,48", FAM["amarelo"][0]))
    p.append(polygon("94,86 108,92 102,102 90,96", FAM["amarelo"][0]))
    p.append(wave(106))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ================================================================ 4 canoe
def canoe():
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 16 64 L 112 64 L 100 90 L 28 90 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 26 80 L 102 80 L 100 90 L 28 90 Z", os_))
    p.append(light_line(28, 70, 50, 70, ol, sw=5))
    p.append(path(d, "none"))
    p.append(line(16, 64, 112, 64, OUTLINE, sw=6))
    p.append(line(44, 64, 44, 88, OUTLINE, sw=4))
    p.append(line(84, 64, 84, 88, OUTLINE, sw=4))
    p.append(line(34, 34, 52, 76, OUTLINE, sw=6))
    p.append(polygon("28,26 44,34 38,48 24,40", FAM["verde"][0]))
    p.append(wave(106))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 5 jet-ski
def jet_ski():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 20 80 Q 20 66 42 64 L 72 62 Q 102 62 110 72 L 110 82 Q 102 92 72 92 L 38 92 Q 20 92 20 80 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 20 84 L 110 84 Q 102 92 72 92 L 38 92 Q 20 92 20 84 Z", bs))
    p.append(light_line(30, 70, 52, 68, bl, sw=5))
    p.append(path(d, "none"))
    p.append(rect(52, 48, 34, 16, 7, NEUTRAL_DARK))
    p.append(line(88, 52, 100, 40, OUTLINE, sw=6))
    p.append(line(100, 40, 110, 40, OUTLINE, sw=6))
    p.append(circ_fill(28, 76, 5, WHITE))
    p.append(wave(108))
    p.append(spark(112, 20, 8))
    return "".join(p)

# ================================================================ 6 yacht
def yacht():
    p = []
    p.append(mast(64, 12, 88))
    p.append(polygon("68,18 68,82 102,82", WHITE))
    p.append(polygon("60,24 60,82 30,82", FAM["ciano"][0]))
    p.append(light_line(72, 28, 84, 44, FAM["ciano"][2], sw=5))
    p += hull(88, 106, 20, 108, FAM["azul"][0], FAM["azul"][1])
    p.append(line(30, 96, 98, 96, WHITE, sw=4))
    p.append(wave(116))
    p.append(spark(112, 20, 8))
    return "".join(p)

# ================================================================ 7 cruise-ship
def cruise_ship():
    p = []
    p.append(rect(52, 14, 24, 22, 6, FAM["vermelho"][0]))
    p.append(rect_fill(52, 28, 24, 8, 4, FAM["vermelho"][1]))
    p.append(rect(30, 36, 68, 16, 7, WHITE))
    p.append(rect(24, 52, 80, 16, 7, FAM["ciano"][0]))
    p.append(rect(18, 68, 92, 16, 7, FAM["azul"][0]))
    for x in (34, 50, 66, 82):
        p.append(circ_fill(x, 60, 4, WHITE))
    for x in (30, 46, 62, 78, 94):
        p.append(circ_fill(x, 76, 4, WHITE))
    p += hull(84, 106, 12, 116, FAM["azul"][0], FAM["azul"][1])
    p.append(wave(116))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ================================================================ 8 ferry
def ferry():
    p = []
    p.append(rect(28, 40, 72, 26, 7, WHITE))
    p.append(rect(20, 66, 88, 18, 7, FAM["verde"][0]))
    p.append(rect_fill(20, 76, 88, 8, 4, FAM["verde"][1]))
    for x in (40, 56, 72, 88):
        p.append(rect(x, 48, 10, 10, 3, FAM["ciano"][0]))
    p.append(line(64, 40, 64, 22, OUTLINE, sw=5))
    p.append(polygon("64,14 82,26 64,26", FAM["vermelho"][0]))
    p += hull(84, 106, 14, 114, FAM["azul"][0], FAM["azul"][1])
    p.append(wave(116))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 9 speedboat
def speedboat():
    r, rs, rl = FAM["vermelho"]
    p = []
    d = "M 16 82 L 100 68 L 114 76 L 100 96 L 30 96 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 22 88 L 104 88 L 100 96 L 30 96 Z", rs))
    p.append(light_line(28, 80, 52, 76, rl, sw=5))
    p.append(path(d, "none"))
    p.append(polygon("58,68 88,68 80,80 52,80", FAM["ciano"][0]))
    p.append(rect(16, 78, 12, 20, 5, NEUTRAL_DARK))
    p.append(line(22, 98, 22, 108, OUTLINE, sw=5))
    p.append(wave(114))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ================================================================ 10 rowboat
def rowboat():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(line(30, 30, 84, 96, OUTLINE, sw=6))
    p.append(polygon("22,24 36,30 30,44 18,38", FAM["verde"][0]))
    p.append(line(98, 30, 44, 96, OUTLINE, sw=6))
    p.append(polygon("106,24 110,38 98,44 92,30", FAM["verde"][0]))
    d = "M 20 74 L 108 74 L 98 98 L 30 98 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 26 88 L 102 88 L 98 98 L 30 98 Z", os_))
    p.append(light_line(30, 79, 52, 79, ol, sw=5))
    p.append(path(d, "none"))
    p.append(line(44, 74, 84, 74, OUTLINE, sw=4))
    p.append(wave(112))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ================================================================ 11 life-jacket
def life_jacket():
    o, os_, ol = FAM["laranja"]
    p = []
    d = ("M 40 16 Q 40 10 50 10 L 56 10 Q 56 26 64 26 Q 72 26 72 10 L 78 10 "
         "Q 88 10 88 16 L 102 32 L 102 102 Q 102 114 90 114 L 38 114 Q 26 114 26 102 L 26 32 Z")
    p.append(path_fill(d, o))
    p.append(path_fill("M 26 96 L 102 96 L 102 102 Q 102 114 90 114 L 38 114 Q 26 114 26 102 Z", os_))
    p.append(light_line(34, 40, 34, 60, ol, sw=6))
    p.append(path(d, "none"))
    p.append(line(26, 56, 102, 56, OUTLINE, sw=4))
    p.append(line(26, 78, 102, 78, OUTLINE, sw=4))
    p.append(rect(56, 48, 16, 16, 4, WHITE))
    p.append(rect(56, 70, 16, 16, 4, WHITE))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ================================================================ 12 buoy
def buoy():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(64, 14, 64, 34, OUTLINE, sw=6))
    p.append(circ_fill(64, 12, 7, FAM["amarelo"][0]))
    p.append(circ(64, 12, 7, "none"))
    p.append(polygon("52,34 76,34 64,48", NEUTRAL_DARK))
    p.append(circ_fill(64, 78, 30, v))
    p.append(path_fill("M 36 70 L 92 70 L 92 86 L 36 86 Z", WHITE))
    p.append(path_fill("M 40 92 A 30 30 0 0 0 88 92 L 84 100 A 30 30 0 0 1 44 100 Z", vs))
    p.append(light_line(44, 58, 54, 50, vl, sw=6))
    p.append(circ(64, 78, 30, "none"))
    p.append(line(36, 70, 92, 70, OUTLINE, sw=4))
    p.append(line(36, 86, 92, 86, OUTLINE, sw=4))
    p.append(wave(114))
    p.append(spark(110, 22, 8))
    return "".join(p)

# ================================================================ 13 anchor
def anchor():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(64, 22, 11, b))
    p.append(circ(64, 22, 11, "none"))
    p.append(circ_fill(64, 22, 4, WHITE))
    p.append(double_line(64, 32, 64, 96, b, w=10, ow=20))
    p.append(line(40, 46, 88, 46, OUTLINE, sw=6))
    p.append(line(40, 46, 88, 46, b, sw=10))
    p.append(double_path("M 36 72 Q 36 100 64 100 Q 92 100 92 72", b, w=10, ow=20))
    p.append(polygon("28,66 44,70 34,84", b))
    p.append(polygon("100,66 84,70 94,84", b))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ================================================================ 14 sextant
def sextant():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 64 100 L 26 46 A 58 58 0 0 1 102 46 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 64 100 L 40 78 L 88 78 Z", a_s))
    p.append(light_line(40, 56, 52, 44, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 34 62 A 44 44 0 0 1 94 62", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 100, 64, 52, OUTLINE, sw=5))
    p.append(line(64, 52, 92, 76, OUTLINE, sw=5))
    p.append(circ_fill(64, 100, 6, OUTLINE))
    p.append(rect(88, 30, 24, 10, 5, NEUTRAL_DARK))
    p.append(spark(112, 18, 8))
    return "".join(p)

# ================================================================ 15 spyglass
def spyglass():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect(10, 60, 12, 12, 4, NEUTRAL_DARK))
    d = "M 22 58 L 66 58 L 66 74 L 22 74 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 22 68 L 66 68 L 66 74 L 22 74 Z", os_))
    p.append(path(d, "none"))
    d2 = "M 66 52 L 92 52 L 92 80 L 66 80 Z"
    p.append(path_fill(d2, o))
    p.append(path_fill("M 66 70 L 92 70 L 92 80 L 66 80 Z", os_))
    p.append(light_line(28, 62, 48, 62, ol, sw=5))
    p.append(path(d2, "none"))
    p.append(circ_fill(100, 66, 15, FAM["ciano"][0]))
    p.append(circ(100, 66, 15, "none"))
    p.append(circ_fill(100, 66, 7, WHITE))
    p.append(circ(100, 66, 7, "none"))
    p.append(line(22, 66, 66, 66, OUTLINE, sw=4))
    p.append(spark(112, 20, 8))
    return "".join(p)

# ================================================================ 16 treasure-map
def treasure_map():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(20, 28, 88, 72, 8, a_l))
    p.append(rect_fill(20, 84, 88, 16, 8, a_s))
    p.append(rect(20, 28, 88, 72, 8, "none"))
    p.append(path("M 34 84 Q 50 60 66 70 T 96 44", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(34, 84, 6, FAM["ciano"][0]))
    p.append(circ(34, 84, 6, "none"))
    p.append(line(88, 38, 100, 50, FAM["vermelho"][0], sw=6))
    p.append(line(100, 38, 88, 50, FAM["vermelho"][0], sw=6))
    p.append(circ_fill(52, 44, 8, FAM["verde"][0]))
    p.append(circ(52, 44, 8, "none"))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 17 treasure-chest
def treasure_chest():
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 22 56 A 42 26 0 0 1 106 56 L 106 58 L 22 58 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 22 56 A 42 26 0 0 1 106 56 L 106 58 L 88 58 A 42 26 0 0 0 40 58 Z", ol))
    p.append(path(d, "none"))
    p.append(rect_fill(22, 58, 84, 48, 8, o))
    p.append(rect_fill(22, 92, 84, 14, 8, os_))
    p.append(rect(22, 58, 84, 48, 8, "none"))
    p.append(line(22, 74, 106, 74, OUTLINE, sw=4))
    p.append(rect(56, 66, 16, 18, 4, FAM["amarelo"][0]))
    p.append(circ_fill(64, 75, 3, OUTLINE))
    p.append(circ_fill(38, 48, 6, FAM["amarelo"][0]))
    p.append(circ_fill(90, 46, 6, FAM["amarelo"][0]))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 18 pirate-flag
def pirate_flag():
    p = []
    p.append(rect_fill(30, 12, 12, 102, 6, NEUTRAL_DARK))
    p.append(rect(30, 12, 12, 102, 6, "none"))
    p.append(circ_fill(36, 12, 5, FAM["amarelo"][0]))
    p.append(circ(36, 12, 5, "none"))
    d = "M 42 18 L 110 34 L 110 82 L 42 66 Z"
    p.append(path_fill(d, OUTLINE))
    p.append(path(d, "none"))
    p.append(circ_fill(76, 46, 13, WHITE))
    p.append(circ(76, 46, 13, "none"))
    p.append(rect_fill(70, 56, 12, 9, 3, WHITE))
    p.append(rect(70, 56, 12, 9, 3, "none"))
    p.append(circ_fill(71, 45, 3, OUTLINE))
    p.append(circ_fill(81, 45, 3, OUTLINE))
    p.append(line(58, 70, 94, 80, WHITE, sw=5))
    p.append(line(94, 70, 58, 80, WHITE, sw=5))
    p.append(spark(112, 100, 8))
    return "".join(p)

# ================================================================ 19 pirate-ship
def pirate_ship():
    p = []
    p.append(mast(64, 16, 86))
    p.append(polygon("64,14 88,22 64,30", OUTLINE))
    p.append(circ_fill(70, 22, 3, WHITE))
    p.append(polygon("68,30 68,80 100,80", WHITE))
    p.append(polygon("60,34 60,80 32,80", FAM["ciano"][0]))
    p.append(circ_fill(76, 58, 5, OUTLINE))
    p.append(circ_fill(84, 58, 5, OUTLINE))
    p += hull(86, 106, 18, 110, FAM["laranja"][0], FAM["laranja"][1])
    p.append(line(28, 94, 100, 94, WHITE, sw=4))
    p.append(wave(116))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ================================================================ 20 mermaid
def mermaid():
    p = []
    p.append(circ_fill(64, 26, 15, FAM["rosa"][0]))
    p.append(circ(64, 26, 15, "none"))
    p.append(circ_fill(64, 28, 11, WHITE))
    p.append(circ(64, 28, 11, "none"))
    p.append(circ_fill(68, 26, 2, OUTLINE))
    p.append(path("M 50 30 Q 46 52 56 58", "none", sw=4, stroke=FAM["rosa"][0]))
    p.append(path("M 78 30 Q 82 52 72 58", "none", sw=4, stroke=FAM["rosa"][0]))
    d = "M 50 46 Q 64 40 78 46 L 80 62 L 78 76 L 50 76 L 48 62 Z"
    p.append(path_fill(d, FAM["rosa"][2]))
    p.append(path(d, "none"))
    p.append(line(48, 58, 36, 72, OUTLINE, sw=5))
    p.append(line(80, 58, 92, 72, OUTLINE, sw=5))
    d2 = "M 50 76 L 78 76 Q 94 84 98 102 Q 88 110 76 100 Q 64 92 60 76 Z"
    p.append(path_fill(d2, FAM["ciano"][0]))
    p.append(path_fill("M 60 76 Q 64 92 76 100 Q 88 110 98 102 Q 92 94 80 88 Q 68 82 60 76 Z", FAM["ciano"][1]))
    p.append(light_line(56, 82, 66, 86, FAM["ciano"][2], sw=5))
    p.append(path(d2, "none"))
    p.append(polygon("94,98 114,92 112,112 96,112", FAM["ciano"][0]))
    p.append(line(66, 84, 82, 90, WHITE, sw=4))
    p.append(wave(118))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 21 seahorse
def seahorse():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = ("M 62 14 Q 84 12 86 28 Q 87 40 76 42 L 82 54 Q 94 68 88 86 "
         "Q 82 104 64 106 Q 50 106 52 94 Q 54 86 62 88 Q 72 88 72 76 "
         "Q 72 62 62 58 L 54 50 Q 48 40 52 28 Q 55 16 62 14 Z")
    p.append(path_fill(d, a))
    p.append(path_fill("M 72 76 Q 72 88 62 88 Q 54 86 52 94 Q 50 106 64 106 Q 82 104 88 86 L 84 96 Q 76 104 64 106 Q 50 106 52 94 Z", a_s))
    p.append(light_line(58, 22, 58, 38, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(polygon("82,26 96,30 82,36", a))
    p.append(circ_fill(72, 26, 3, OUTLINE))
    p.append(polygon("86,52 98,58 86,64", FAM["laranja"][0]))
    p.append(line(58, 62, 74, 62, OUTLINE, sw=4))
    p.append(line(60, 74, 74, 74, OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 22 jellyfish
def jellyfish():
    r, rs, rl = FAM["rosa"]
    p = []
    d = "M 24 64 A 40 40 0 0 1 104 64 L 104 70 L 24 70 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 24 64 A 40 40 0 0 1 104 64 L 104 70 L 88 70 A 40 40 0 0 0 40 70 Z", rs))
    p.append(light_line(40, 40, 52, 30, rl, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(52, 48, 4, WHITE))
    p.append(circ_fill(76, 44, 4, WHITE))
    p.append(circ_fill(64, 58, 4, WHITE))
    p.append(double_path("M 40 72 Q 34 90 40 106", r, w=6, ow=12))
    p.append(double_path("M 64 72 Q 70 90 64 108", r, w=6, ow=12))
    p.append(double_path("M 88 72 Q 82 90 88 104", r, w=6, ow=12))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 23 sea-urchin
def sea_urchin():
    r, rs, rl = FAM["roxo"]
    p = []
    for (x1, y1, x2, y2) in [(64, 10, 64, 26), (34, 22, 44, 36), (94, 22, 84, 36),
                            (16, 52, 32, 58), (112, 52, 96, 58), (22, 86, 36, 78),
                            (106, 86, 92, 78), (40, 108, 50, 94), (88, 108, 78, 94)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=5))
    p.append(circ_fill(64, 64, 34, r))
    p.append(shadow_cap_circle(64, 64, 34, 78, rs))
    p.append(light_line(44, 46, 54, 38, rl, sw=6))
    p.append(circ(64, 64, 34, "none"))
    p.append(circ_fill(52, 58, 4, WHITE))
    p.append(circ_fill(72, 70, 4, WHITE))
    p.append(circ_fill(64, 46, 3, WHITE))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 24 sea-turtle
def sea_turtle():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(polygon("30,74 12,88 30,90", g))
    p.append(polygon("34,84 20,100 38,96", g))
    p.append(polygon("94,84 110,98 92,98", g))
    p.append(circ_fill(102, 66, 12, g))
    p.append(circ(102, 66, 12, "none"))
    p.append(circ_fill(106, 62, 2, OUTLINE))
    p.append(path_fill("M 26 76 A 38 26 0 0 1 102 76 L 102 82 L 26 82 Z", g))
    p.append(path_fill("M 26 76 A 38 26 0 0 1 102 76 L 102 82 L 60 82 L 40 82 Z", gs))
    p.append(light_line(40, 58, 52, 50, gl, sw=6))
    p.append(path("M 26 76 A 38 26 0 0 1 102 76", "none", sw=6, stroke=OUTLINE))
    p.append(line(26, 82, 102, 82, OUTLINE, sw=6))
    p.append(polygon("52,56 64,50 76,56 64,66", gl))
    p.append(line(44, 66, 84, 66, OUTLINE, sw=4))
    p.append(wave(112))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 25 dolphin
def dolphin():
    c, cs, cl = FAM["ciano"]
    p = []
    d = ("M 14 86 Q 34 56 70 54 Q 100 52 112 34 Q 110 58 96 72 "
         "Q 78 90 50 92 Q 26 94 14 86 Z")
    p.append(path_fill(d, c))
    p.append(path_fill("M 30 84 Q 52 92 78 82 Q 60 92 50 92 Q 26 94 14 86 Z", cs))
    p.append(light_line(36, 64, 56, 58, cl, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("56,56 66,36 76,56", c))
    p.append(polygon("104,40 118,30 114,48", c))
    p.append(polygon("16,84 26,80 22,92", c))
    p.append(circ_fill(92, 56, 3, OUTLINE))
    p.append(path("M 84 66 Q 92 70 100 64", "none", sw=4, stroke=OUTLINE))
    p.append(wave(110))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 26 seal
def seal():
    n = NEUTRAL_MID
    p = []
    d = "M 20 88 Q 20 64 48 60 L 82 60 Q 106 64 108 82 Q 109 98 90 98 L 40 98 Q 20 98 20 88 Z"
    p.append(path_fill(d, n))
    p.append(path_fill("M 20 88 L 108 88 Q 109 98 90 98 L 40 98 Q 20 98 20 88 Z", NEUTRAL_DARK))
    p.append(light_line(30, 70, 48, 66, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(96, 52, 14, n))
    p.append(circ(96, 52, 14, "none"))
    p.append(circ_fill(100, 48, 2, OUTLINE))
    p.append(circ_fill(108, 54, 4, OUTLINE))
    p.append(line(108, 58, 116, 62, OUTLINE, sw=4))
    p.append(line(108, 62, 116, 64, OUTLINE, sw=4))
    p.append(polygon("30,92 48,86 48,98", NEUTRAL_DARK))
    p.append(wave(112))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 27 puffin
def puffin():
    p = []
    p.append(path_fill("M 34 34 A 30 36 0 0 1 94 34 L 94 96 A 30 18 0 0 1 34 96 Z", OUTLINE))
    p.append(path("M 34 34 A 30 36 0 0 1 94 34 L 94 96 A 30 18 0 0 1 34 96 Z", "none"))
    p.append(path_fill("M 44 52 A 22 30 0 0 1 84 52 L 84 92 A 22 12 0 0 1 44 92 Z", WHITE))
    p.append(circ_fill(58, 40, 9, WHITE))
    p.append(circ_fill(60, 38, 3, OUTLINE))
    p.append(polygon("88,36 116,48 88,60", FAM["laranja"][0]))
    p.append(line(88, 48, 104, 48, OUTLINE, sw=4))
    p.append(line(52, 112, 52, 118, FAM["laranja"][0], sw=5))
    p.append(line(76, 112, 76, 118, FAM["laranja"][0], sw=5))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ================================================================ 28 albatross
def albatross():
    p = []
    d = "M 12 62 Q 38 38 64 56 Q 90 38 116 62 Q 90 68 64 62 Q 38 68 12 62 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 12 62 Q 38 68 64 62 Q 90 68 116 62 L 110 66 Q 90 70 64 66 Q 38 70 18 66 Z", NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(circ_fill(64, 66, 11, WHITE))
    p.append(circ(64, 66, 11, "none"))
    p.append(circ_fill(68, 64, 2, OUTLINE))
    p.append(polygon("74,64 88,68 74,72", FAM["amarelo"][0]))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 29 seagull
def seagull():
    p = []
    p.append(double_path("M 16 66 Q 40 44 64 66 Q 88 44 112 66", NEUTRAL_DARK, w=8, ow=16))
    p.append(circ_fill(64, 76, 12, WHITE))
    p.append(circ(64, 76, 12, "none"))
    p.append(circ_fill(68, 74, 2, OUTLINE))
    p.append(polygon("75,74 88,78 75,82", FAM["amarelo"][0]))
    p.append(line(58, 86, 70, 86, OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 30 pelican
def pelican():
    p = []
    p.append(path_fill("M 30 62 A 32 30 0 0 1 94 62 L 94 96 A 32 16 0 0 1 30 96 Z", WHITE))
    p.append(path_fill("M 30 90 A 32 16 0 0 0 94 90 L 94 96 A 32 16 0 0 1 30 96 Z", NEUTRAL_MID))
    p.append(path("M 30 62 A 32 30 0 0 1 94 62 L 94 96 A 32 16 0 0 1 30 96 Z", "none"))
    p.append(circ_fill(92, 46, 13, WHITE))
    p.append(circ(92, 46, 13, "none"))
    p.append(circ_fill(96, 44, 2, OUTLINE))
    p.append(polygon("102,42 122,50 102,56", FAM["laranja"][0]))
    p.append(path("M 102 56 Q 112 70 98 72 Q 92 66 102 56 Z", FAM["laranja"][1], sw=4))
    p.append(line(52, 110, 52, 118, FAM["laranja"][0], sw=5))
    p.append(line(74, 110, 74, 118, FAM["laranja"][0], sw=5))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 31 sandcastle
def sandcastle():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(18, 108, 92, 8, 4, a_s))
    d = ("M 24 108 L 24 66 L 34 66 L 34 56 L 44 56 L 44 66 L 54 66 L 54 56 "
         "L 74 56 L 74 66 L 84 66 L 84 56 L 94 56 L 94 66 L 104 66 L 104 108 Z")
    p.append(path_fill(d, a))
    p.append(path_fill("M 24 92 L 104 92 L 104 108 L 24 108 Z", a_s))
    p.append(light_line(32, 62, 44, 62, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(rect(52, 20, 24, 40, 6, a))
    p.append(polygon("50,20 78,20 64,6", FAM["vermelho"][0]))
    p.append(line(64, 6, 64, 22, OUTLINE, sw=4))
    p.append(polygon("64,2 78,8 64,12", FAM["vermelho"][0]))
    p.append(path("M 56 108 A 8 10 0 0 1 72 108 L 72 108 L 56 108 Z", OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 32 beach-ball
def beach_ball():
    p = []
    p.append(circ_fill(64, 64, 50, WHITE))
    p.append(path_fill("M 64 14 A 50 50 0 0 1 114 64 L 64 64 Z", FAM["vermelho"][0]))
    p.append(path_fill("M 14 64 A 50 50 0 0 1 64 114 L 64 64 Z", FAM["azul"][0]))
    p.append(path_fill("M 64 114 A 50 50 0 0 1 14 64 L 64 64 Z", FAM["amarelo"][0]))
    p.append(shadow_cap_circle(64, 64, 50, 92, FAM["azul"][1]))
    p.append(light_line(34, 36, 48, 26, WHITE, sw=7))
    p.append(circ(64, 64, 50, "none"))
    p.append(line(64, 14, 64, 114, OUTLINE, sw=4))
    p.append(line(14, 64, 114, 64, OUTLINE, sw=4))
    p.append(circ_fill(64, 64, 12, WHITE))
    p.append(circ(64, 64, 12, "none"))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 33 beach-umbrella
def beach_umbrella():
    r, rs, rl = FAM["vermelho"]
    p = []
    p.append(line(64, 30, 64, 104, OUTLINE, sw=6))
    d = "M 16 62 A 48 40 0 0 1 112 62 L 104 62 A 40 34 0 0 0 24 62 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 16 62 A 48 40 0 0 1 112 62 L 104 62 L 24 62 Z", rs))
    p.append(path(d, "none"))
    p.append(path_fill("M 48 24 A 48 40 0 0 1 80 24 L 64 62 Z", WHITE))
    p.append(path("M 48 24 A 48 40 0 0 1 80 24", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 22, 64, 62, OUTLINE, sw=4))
    p.append(line(40, 34, 52, 62, OUTLINE, sw=4))
    p.append(line(88, 34, 76, 62, OUTLINE, sw=4))
    p.append(circ_fill(64, 20, 5, FAM["amarelo"][0]))
    p.append(circ(64, 20, 5, "none"))
    p.append(path_fill("M 20 104 Q 64 88 108 104 L 108 112 L 20 112 Z", FAM["amarelo"][0]))
    p.append(path("M 20 104 Q 64 88 108 104", "none", sw=5, stroke=OUTLINE))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 34 beach-towel
def beach_towel():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 24 30 Q 64 22 104 30 L 104 96 Q 64 104 24 96 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 24 88 Q 64 96 104 88 L 104 96 Q 64 104 24 96 Z", NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(path_fill("M 24 46 Q 64 38 104 46 L 104 58 Q 64 50 24 58 Z", c))
    p.append(path_fill("M 24 66 Q 64 58 104 66 L 104 78 Q 64 70 24 78 Z", FAM["vermelho"][0]))
    p.append(light_line(32, 36, 48, 34, cl, sw=5))
    for x in (34, 46, 58, 70, 82, 94):
        p.append(line(x, 100, x, 110, OUTLINE, sw=4))
    p.append(spark(110, 14, 8))
    return "".join(p)

# ================================================================ 35 snorkel
def snorkel():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 92 16 V 66 Q 92 88 70 88 L 56 88", c, w=10, ow=20))
    p.append(rect(84, 12, 16, 12, 5, FAM["amarelo"][0]))
    d = "M 28 52 Q 28 42 40 42 L 68 42 Q 80 42 80 52 L 80 76 Q 80 88 64 88 L 44 88 Q 28 88 28 76 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 28 76 Q 28 88 44 88 L 64 88 Q 80 88 80 76 L 80 76 L 28 76 Z", cs))
    p.append(light_line(36, 50, 48, 50, cl, sw=5))
    p.append(path(d, "none"))
    p.append(circ_fill(54, 64, 12, WHITE))
    p.append(circ(54, 64, 12, "none"))
    p.append(circ_fill(54, 64, 5, OUTLINE))
    p.append(line(80, 56, 92, 56, OUTLINE, sw=4))
    p.append(line(28, 56, 16, 56, OUTLINE, sw=4))
    p.append(spark(112, 92, 8))
    return "".join(p)

# ================================================================ 36 diving-mask
def diving_mask():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 22 46 Q 22 36 34 36 L 94 36 Q 106 36 106 46 L 106 78 Q 106 90 94 90 L 34 90 Q 22 90 22 78 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 22 78 Q 22 90 34 90 L 94 90 Q 106 90 106 78 L 106 78 L 22 78 Z", cs))
    p.append(light_line(30, 44, 46, 44, cl, sw=5))
    p.append(path(d, "none"))
    p.append(circ_fill(46, 62, 12, WHITE))
    p.append(circ(46, 62, 12, "none"))
    p.append(circ_fill(82, 62, 12, WHITE))
    p.append(circ(82, 62, 12, "none"))
    p.append(line(22, 62, 10, 56, OUTLINE, sw=5))
    p.append(line(106, 62, 118, 56, OUTLINE, sw=5))
    p.append(line(58, 62, 70, 62, OUTLINE, sw=4))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 37 flippers
def flippers():
    b, bs, bl = FAM["azul"]
    p = []
    d1 = "M 32 14 L 58 14 L 62 66 Q 64 96 46 112 Q 28 96 30 66 Z"
    d2 = "M 70 24 L 94 30 L 90 82 Q 88 106 72 116 Q 58 100 60 74 Z"
    p.append(path_fill(d1, b))
    p.append(path_fill(d2, FAM["verde"][0]))
    p.append(path_fill("M 30 88 Q 32 104 46 112 Q 60 104 62 88 L 46 88 Z", bs))
    p.append(path_fill("M 60 96 Q 62 110 72 116 Q 84 110 88 96 L 74 96 Z", FAM["verde"][1]))
    p.append(light_line(38, 22, 38, 44, bl, sw=5))
    p.append(path(d1, "none"))
    p.append(path(d2, "none"))
    p.append(rect(30, 14, 30, 18, 6, NEUTRAL_DARK))
    p.append(rect(68, 24, 28, 18, 6, NEUTRAL_DARK))
    p.append(line(46, 40, 46, 100, WHITE, sw=4))
    p.append(line(76, 48, 74, 102, WHITE, sw=4))
    p.append(spark(112, 18, 8))
    return "".join(p)

# ================================================================ 38 scuba-tank
def scuba_tank():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect(58, 12, 12, 12, 4, NEUTRAL_DARK))
    p.append(line(52, 18, 76, 18, OUTLINE, sw=5))
    d = "M 52 24 Q 52 16 64 16 Q 76 16 76 24 L 76 100 Q 76 112 64 112 Q 52 112 52 100 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 52 88 L 76 88 L 76 100 Q 76 112 64 112 Q 52 112 52 100 Z", cs))
    p.append(light_line(58, 30, 58, 52, cl, sw=6))
    p.append(path(d, "none"))
    p.append(double_path("M 76 30 Q 100 30 100 52 Q 100 68 88 72", c, w=7, ow=15))
    p.append(circ_fill(88, 78, 10, WHITE))
    p.append(circ(88, 78, 10, "none"))
    p.append(line(88, 78, 88, 70, OUTLINE, sw=4))
    p.append(line(88, 78, 94, 78, OUTLINE, sw=4))
    p.append(line(52, 60, 76, 60, OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 39 wetsuit
def wetsuit():
    n = NEUTRAL_DARK
    p = []
    d = ("M 46 14 L 82 14 L 82 30 L 104 44 L 96 62 L 82 52 L 82 112 L 70 112 "
         "L 64 66 L 58 112 L 46 112 L 46 52 L 32 62 L 24 44 L 46 30 Z")
    p.append(path_fill(d, n))
    p.append(path_fill("M 46 96 L 82 96 L 82 112 L 70 112 L 64 66 L 58 112 L 46 112 Z", OUTLINE))
    p.append(light_line(52, 22, 52, 40, NEUTRAL_MID, sw=5))
    p.append(path(d, "none"))
    p.append(line(64, 30, 64, 62, FAM["ciano"][0], sw=5))
    p.append(circ_fill(64, 30, 4, FAM["ciano"][0]))
    p.append(line(46, 44, 82, 44, OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 40 fishing-rod
def fishing_rod():
    p = []
    p.append(double_line(18, 104, 110, 20, FAM["laranja"][0], w=7, ow=15))
    p.append(circ_fill(52, 72, 11, FAM["ciano"][0]))
    p.append(circ(52, 72, 11, "none"))
    p.append(circ_fill(52, 72, 4, WHITE))
    p.append(path("M 110 20 Q 104 52 96 76 Q 92 88 82 88", "none", sw=4, stroke=OUTLINE))
    p.append(double_path("M 82 88 A 9 9 0 1 0 92 80", FAM["ciano"][0], w=6, ow=12))
    p.append(line(92, 80, 100, 74, OUTLINE, sw=4))
    p.append(spark(20, 20, 8))
    return "".join(p)

# ================================================================ 41 fishing-net
def fishing_net():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(line(64, 12, 64, 40, OUTLINE, sw=6))
    d = "M 28 40 L 100 40 L 82 104 Q 64 114 46 104 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 50 92 L 78 92 L 82 104 Q 64 114 46 104 Z", gs))
    p.append(light_line(36, 48, 46, 48, gl, sw=5))
    p.append(path(d, "none"))
    p.append(line(28, 40, 100, 40, OUTLINE, sw=6))
    p.append(line(40, 40, 52, 102, WHITE, sw=4))
    p.append(line(88, 40, 76, 102, WHITE, sw=4))
    p.append(line(64, 40, 64, 108, WHITE, sw=4))
    p.append(line(34, 62, 94, 62, WHITE, sw=4))
    p.append(line(40, 84, 88, 84, WHITE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ================================================================ 42 bait
def bait():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(double_path("M 26 92 Q 44 68 62 82 Q 80 96 102 72", r, w=14, ow=24))
    p.append(line(38, 76, 46, 88, OUTLINE, sw=4))
    p.append(line(56, 76, 62, 90, OUTLINE, sw=4))
    p.append(line(76, 80, 82, 92, OUTLINE, sw=4))
    p.append(circ_fill(102, 72, 5, OUTLINE))
    p.append(line(102, 40, 102, 66, OUTLINE, sw=5))
    p.append(circ_fill(102, 34, 6, FAM["amarelo"][0]))
    p.append(circ(102, 34, 6, "none"))
    p.append(spark(16, 22, 8))
    return "".join(p)

# ================================================================ 43 hook
def hook():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(64, 20, 9, c))
    p.append(circ(64, 20, 9, "none"))
    p.append(circ_fill(64, 20, 3, WHITE))
    p.append(double_path("M 64 30 V 82 A 18 18 0 1 0 84 64", c, w=10, ow=20))
    p.append(line(84, 64, 96, 54, OUTLINE, sw=5))
    p.append(line(84, 64, 96, 54, c, sw=9))
    p.append(light_line(58, 40, 58, 60, cl, sw=5))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ================================================================ 44 tackle-box
def tackle_box():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(path("M 44 22 A 20 16 0 0 1 84 22", "none", sw=6, stroke=OUTLINE))
    p.append(rect(28, 34, 72, 18, 7, g))
    p.append(rect_fill(28, 46, 72, 6, 3, gs))
    p.append(rect(22, 52, 84, 54, 8, FAM["azul"][0]))
    p.append(rect_fill(22, 90, 84, 16, 8, FAM["azul"][1]))
    p.append(light_line(30, 40, 46, 40, gl, sw=5))
    p.append(rect(56, 70, 16, 14, 4, FAM["amarelo"][0]))
    p.append(line(50, 52, 50, 106, OUTLINE, sw=4))
    p.append(line(78, 52, 78, 106, OUTLINE, sw=4))
    p.append(circ_fill(36, 78, 4, WHITE))
    p.append(circ_fill(92, 78, 4, WHITE))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 45 lighthouse
def lighthouse():
    r, rs, rl = FAM["vermelho"]
    p = []
    p.append(polygon("52,14 76,14 76,34 52,34", FAM["amarelo"][0]))
    p.append(circ_fill(64, 24, 6, WHITE))
    p.append(polygon("46,10 82,10 76,14 52,14", OUTLINE))
    p.append(line(52, 34, 76, 34, OUTLINE, sw=5))
    d = "M 48 34 L 80 34 L 88 108 L 40 108 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 48 34 L 80 34 L 82 52 L 46 52 Z", r))
    p.append(path_fill("M 44 72 L 84 72 L 86 90 L 42 90 Z", r))
    p.append(path_fill("M 40 96 L 88 96 L 88 108 L 40 108 Z", rs))
    p.append(light_line(52, 40, 54, 48, rl, sw=4))
    p.append(path(d, "none"))
    p.append(line(46, 52, 82, 52, OUTLINE, sw=4))
    p.append(line(44, 72, 84, 72, OUTLINE, sw=4))
    p.append(line(42, 90, 86, 90, OUTLINE, sw=4))
    p.append(polygon("16,18 44,24 16,30", FAM["amarelo"][1]))
    p.append(polygon("112,18 84,24 112,30", FAM["amarelo"][1]))
    p.append(path_fill("M 28 108 Q 64 98 100 108 L 100 114 L 28 114 Z", NEUTRAL_DARK))
    p.append(spark(110, 52, 7))
    return "".join(p)

# ================================================================ 46 pier
def pier():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect(14, 34, 100, 16, 6, o))
    p.append(rect_fill(14, 44, 100, 6, 3, os_))
    p.append(light_line(22, 39, 48, 39, ol, sw=5))
    for x in (26, 50, 78, 102):
        p.append(line(x, 50, x, 96, OUTLINE, sw=6))
        p.append(line(x, 50, x, 96, o, sw=10))
    p.append(line(14, 34, 114, 34, OUTLINE, sw=6))
    p.append(line(14, 50, 114, 50, OUTLINE, sw=6))
    p.append(wave(104))
    p.append(line(96, 34, 96, 16, OUTLINE, sw=5))
    p.append(circ_fill(96, 12, 6, FAM["amarelo"][0]))
    p.append(circ(96, 12, 6, "none"))
    p.append(spark(16, 16, 8))
    return "".join(p)

# ================================================================ 47 dock
def dock():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect(16, 52, 96, 26, 7, o))
    p.append(rect_fill(16, 68, 96, 10, 4, os_))
    p.append(light_line(24, 58, 48, 58, ol, sw=5))
    p.append(rect(16, 52, 96, 26, 7, "none"))
    p.append(line(40, 52, 40, 78, OUTLINE, sw=4))
    p.append(line(64, 52, 64, 78, OUTLINE, sw=4))
    p.append(line(88, 52, 88, 78, OUTLINE, sw=4))
    p.append(rect(24, 32, 10, 22, 4, NEUTRAL_DARK))
    p.append(rect(94, 32, 10, 22, 4, NEUTRAL_DARK))
    p.append(path("M 34 40 Q 64 58 94 40", "none", sw=4, stroke=OUTLINE))
    p.append(wave(102))
    p.append(spark(110, 16, 8))
    return "".join(p)

# ================================================================ 48 harbor
def harbor():
    p = []
    p.append(rect(16, 44, 26, 30, 5, FAM["vermelho"][0]))
    p.append(polygon("14,44 29,28 44,44", FAM["amarelo"][0]))
    p.append(rect(48, 36, 26, 38, 5, FAM["azul"][0]))
    p.append(polygon("46,36 61,20 76,36", FAM["laranja"][0]))
    p.append(rect(82, 48, 24, 26, 5, FAM["verde"][0]))
    p.append(polygon("80,48 94,34 108,48", FAM["vermelho"][0]))
    p.append(rect_fill(16, 74, 92, 12, 4, NEUTRAL_MID))
    p.append(line(16, 74, 108, 74, OUTLINE, sw=5))
    p.append(path_fill("M 16 86 L 112 86 L 104 104 L 24 104 Z", FAM["ciano"][0]))
    p.append(path("M 16 86 L 112 86 L 104 104 L 24 104 Z", "none"))
    p.append(line(64, 86, 64, 62, OUTLINE, sw=5))
    p.append(polygon("64,62 84,86 64,86", WHITE))
    p.append(wave(114))
    p.append(spark(112, 16, 8))
    return "".join(p)

# ================================================================ 49 tide
def tide():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(100, 26, 13, FAM["amarelo"][0]))
    p.append(circ(100, 26, 13, "none"))
    p.append(path_fill("M 14 56 Q 34 42 54 56 T 94 56 T 114 56 L 114 72 Q 94 86 74 72 T 34 72 T 14 72 Z", c))
    p.append(path("M 14 56 Q 34 42 54 56 T 94 56 T 114 56", "none", sw=5, stroke=OUTLINE))
    p.append(path_fill("M 14 84 Q 34 70 54 84 T 94 84 T 114 84 L 114 100 Q 94 114 74 100 T 34 100 T 14 100 Z", cs))
    p.append(path("M 14 84 Q 34 70 54 84 T 94 84 T 114 84", "none", sw=5, stroke=OUTLINE))
    p.append(light_line(24, 62, 40, 62, cl, sw=5))
    p.append(line(28, 108, 28, 96, OUTLINE, sw=5))
    p.append(polygon("28,88 20,100 36,100", OUTLINE))
    p.append(spark(16, 20, 8))
    return "".join(p)

# ================================================================ 50 tsunami
def tsunami():
    c, cs, cl = FAM["ciano"]
    p = []
    d = ("M 14 110 Q 12 52 52 36 Q 88 22 102 48 Q 110 62 100 72 Q 92 78 84 72 "
         "Q 92 62 82 56 Q 64 48 48 60 Q 32 72 34 110 Z")
    p.append(path_fill(d, c))
    p.append(path_fill("M 14 96 L 34 96 Q 32 72 48 60 Q 40 78 40 96 Z", cs))
    p.append(light_line(26, 66, 38, 50, cl, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(96, 42, 6, WHITE))
    p.append(circ_fill(104, 56, 5, WHITE))
    p.append(circ_fill(84, 40, 4, WHITE))
    p.append(circ_fill(58, 92, 5, WHITE))
    p.append(path_fill("M 44 110 L 44 98 L 52 98 L 52 110 Z", NEUTRAL_DARK))
    p.append(polygon("42,98 54,98 48,88", FAM["vermelho"][0]))
    p.append(spark(110, 16, 8))
    return "".join(p)

ICONS = [
    ("bodyboard", bodyboard), ("paddleboard", paddleboard), ("kayak", kayak),
    ("canoe", canoe), ("jet-ski", jet_ski), ("yacht", yacht),
    ("cruise-ship", cruise_ship), ("ferry", ferry), ("speedboat", speedboat),
    ("rowboat", rowboat), ("life-jacket", life_jacket), ("buoy", buoy),
    ("anchor", anchor), ("sextant", sextant), ("spyglass", spyglass),
    ("treasure-map", treasure_map), ("treasure-chest", treasure_chest),
    ("pirate-flag", pirate_flag), ("pirate-ship", pirate_ship),
    ("mermaid", mermaid), ("seahorse", seahorse), ("jellyfish", jellyfish),
    ("sea-urchin", sea_urchin), ("sea-turtle", sea_turtle), ("dolphin", dolphin),
    ("seal", seal), ("puffin", puffin), ("albatross", albatross),
    ("seagull", seagull), ("pelican", pelican), ("sandcastle", sandcastle),
    ("beach-ball", beach_ball), ("beach-umbrella", beach_umbrella),
    ("beach-towel", beach_towel), ("snorkel", snorkel),
    ("diving-mask", diving_mask), ("flippers", flippers),
    ("scuba-tank", scuba_tank), ("wetsuit", wetsuit),
    ("fishing-rod", fishing_rod), ("fishing-net", fishing_net),
    ("bait", bait), ("hook", hook), ("tackle-box", tackle_box),
    ("lighthouse", lighthouse), ("pier", pier), ("dock", dock),
    ("harbor", harbor), ("tide", tide), ("tsunami", tsunami),
]

if __name__ == "__main__":
    n = 0
    for name, fn in ICONS:
        if save(name, fn()):
            n += 1
    print("gravados:", n, "de", len(ICONS))
