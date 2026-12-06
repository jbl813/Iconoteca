#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de BEBÊS E INFÂNCIA (source, estilo Lineal Color).
Expansão 2. Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433
sw=6, detalhes sw=4, paleta fechada, objeto apertado 100-112.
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

SKIN, SKIN_D, SKIN_L = "#FFC9A3", "#FF8A3D", "#FFFFFF"

# ------------------------------------------------------------- auxiliares
def baby_head(cx, cy, r):
    """Cabeça de bebê: pele, sombra, luz, contorno."""
    return [circ_fill(cx, cy, r, SKIN),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, SKIN_D),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), SKIN_L, sw=8),
            circ(cx, cy, r, "none")]

def head_circ(cx, cy, r, base, shadow, light):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def baby_face(cx, cy, dx, ey, r=5):
    """Olhos, bochechas e sorriso para uma cabeça centrada em (cx, cy)."""
    p = eye(cx - dx, ey, r) + eye(cx + dx, ey, r)
    p += circ_fill(cx - dx - 9, ey + 11, 5, FAM["rosa"][2])
    p += circ_fill(cx + dx + 9, ey + 11, 5, FAM["rosa"][2])
    p += path(f"M {cx - 7} {ey + 17} Q {cx} {ey + 23} {cx + 7} {ey + 17}",
              "none", sw=4, stroke=OUTLINE)
    return p

def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def hair_tuft(cx, top_y):
    """Topete: dois arcos sobre a cabeça."""
    return (path(f"M {cx - 8} {top_y + 4} Q {cx - 4} {top_y - 6} {cx + 2} {top_y + 2}",
                 "none", sw=4, stroke=OUTLINE) +
            path(f"M {cx + 2} {top_y + 2} Q {cx + 6} {top_y - 6} {cx + 10} {top_y + 2}",
                 "none", sw=4, stroke=OUTLINE))

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 newborn
def newborn():
    r, rs, rl = FAM["rosa"]
    p = []
    # corpo enrolado na manta
    p.append(path_fill("M 32 64 Q 64 52 96 64 L 98 96 Q 98 112 84 112 L 44 112 Q 30 112 30 96 Z", r))
    p.append(path_fill("M 32 94 Q 64 104 96 94 L 97 98 Q 97 110 84 110 L 44 110 Q 31 110 31 98 Z", rs))
    p.append(light_line(38, 66, 52, 60, rl, sw=8))
    p.append(path("M 32 64 Q 64 52 96 64 L 98 96 Q 98 112 84 112 L 44 112 Q 30 112 30 96 Z", "none"))
    # faixas cruzadas da manta
    p.append(line(40, 68, 88, 104, rl, sw=8))
    p.append(line(88, 68, 40, 104, rl, sw=8))
    # cabeça
    p += baby_head(64, 38, 20)
    p.append(hair_tuft(64, 20))
    # olhos fechados + boquinha
    p.append(path("M 52 38 Q 56 42 60 38", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 68 38 Q 72 42 76 38", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 60 48 Q 64 51 68 48", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 infant
def infant():
    b, bs, bl = FAM["azul"]
    p = []
    # braços
    p.append(circ(34, 74, 8, SKIN))
    p.append(circ(94, 74, 8, SKIN))
    # macacão
    p.append(rect_fill(40, 56, 48, 52, 16, b))
    p.append(rect_fill(40, 92, 48, 16, 8, bs))
    p.append(light_line(48, 64, 58, 58, bl, sw=8))
    p.append(rect(40, 56, 48, 52, 16, "none"))
    # botões
    p.append(circ_fill(58, 86, 3, OUTLINE))
    p.append(circ_fill(70, 86, 3, OUTLINE))
    # pezinhos
    p.append(circ(50, 110, 7, SKIN, sw=4))
    p.append(circ(78, 110, 7, SKIN, sw=4))
    # cabeça
    p += baby_head(64, 36, 22)
    p.append(hair_tuft(64, 16))
    p += baby_face(64, 36, 10, 34)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 toddler
def toddler():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    # cabelo (meia-lua escura)
    p.append(path_fill("M 46 32 A 18 18 0 0 1 82 32 Z", OUTLINE))
    p += baby_head(64, 32, 18)
    p.append(path("M 46 32 A 18 18 0 0 1 82 32 Z", "none", sw=4))
    p += baby_face(64, 32, 8, 30, r=4)
    # camiseta
    p.append(rect_fill(42, 48, 44, 34, 10, g))
    p.append(rect_fill(42, 70, 44, 12, 6, gs))
    p.append(light_line(50, 56, 60, 50, gl, sw=8))
    p.append(rect(42, 48, 44, 34, 10, "none"))
    # braços
    p.append(double_line(46, 56, 38, 74, SKIN, w=9, ow=17))
    p.append(double_line(82, 56, 90, 74, SKIN, w=9, ow=17))
    # shorts
    p.append(rect_fill(46, 82, 36, 16, 6, b))
    p.append(rect(46, 82, 36, 16, 6, "none", sw=4))
    p.append(line(64, 84, 64, 96, OUTLINE))
    # pernas + sapatos
    p.append(double_line(54, 98, 54, 108, SKIN, w=8, ow=15))
    p.append(double_line(74, 98, 74, 108, SKIN, w=8, ow=15))
    p.append(rect_fill(47, 106, 14, 9, 4, FAM["vermelho"][0]))
    p.append(rect(47, 106, 14, 9, 4, "none", sw=4))
    p.append(rect_fill(67, 106, 14, 9, 4, FAM["vermelho"][0]))
    p.append(rect(67, 106, 14, 9, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 child
def child():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path_fill("M 48 28 A 16 16 0 0 1 80 28 Z", OUTLINE))
    p += baby_head(64, 28, 16)
    p.append(path("M 48 28 A 16 16 0 0 1 80 28 Z", "none", sw=4))
    p += baby_face(64, 28, 7, 26, r=4)
    # camiseta
    p.append(rect_fill(44, 44, 40, 36, 10, a))
    p.append(rect_fill(44, 68, 40, 12, 6, a_s))
    p.append(light_line(52, 52, 60, 46, a_l, sw=8))
    p.append(rect(44, 44, 40, 36, 10, "none"))
    # braços
    p.append(double_line(47, 52, 40, 72, SKIN, w=9, ow=17))
    # calça
    p.append(rect_fill(46, 80, 36, 28, 8, b))
    p.append(rect_fill(46, 96, 36, 12, 6, bs))
    p.append(rect(46, 80, 36, 28, 8, "none"))
    p.append(line(64, 84, 64, 106, OUTLINE))
    # sapatos
    p.append(rect_fill(48, 106, 13, 9, 4, FAM["vermelho"][0]))
    p.append(rect(48, 106, 13, 9, 4, "none", sw=4))
    p.append(rect_fill(67, 106, 13, 9, 4, FAM["vermelho"][0]))
    p.append(rect(67, 106, 13, 9, 4, "none", sw=4))
    # bola na mão direita
    p.append(double_line(81, 52, 90, 72, SKIN, w=9, ow=17))
    p.append(circ(94, 82, 10, FAM["vermelho"][0]))
    p.append(path("M 86 78 Q 94 84 102 78", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 children
def children():
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["rosa"]
    p = []
    # criança da esquerda (menor)
    p.append(path_fill("M 26 42 A 13 13 0 0 1 52 42 Z", OUTLINE))
    p += baby_head(39, 42, 13)
    p.append(path("M 26 42 A 13 13 0 0 1 52 42 Z", "none", sw=4))
    p += baby_face(39, 42, 6, 40, r=4)
    p.append(rect_fill(25, 55, 28, 30, 8, g))
    p.append(rect(25, 55, 28, 30, 8, "none"))
    p.append(double_line(32, 85, 32, 102, SKIN, w=7, ow=14))
    p.append(double_line(46, 85, 46, 102, SKIN, w=7, ow=14))
    # criança da direita (maior)
    p.append(path_fill("M 76 38 A 15 15 0 0 1 106 38 Z", OUTLINE))
    p += baby_head(91, 38, 15)
    p.append(path("M 76 38 A 15 15 0 0 1 106 38 Z", "none", sw=4))
    p += baby_face(91, 38, 6, 36, r=4)
    p.append(rect_fill(77, 53, 28, 32, 8, r))
    p.append(rect(77, 53, 28, 32, 8, "none"))
    p.append(double_line(84, 85, 84, 102, SKIN, w=7, ow=14))
    p.append(double_line(98, 85, 98, 102, SKIN, w=7, ow=14))
    # mãos dadas no meio
    p.append(double_line(53, 68, 77, 68, SKIN, w=8, ow=15))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 kid
def kid():
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    p += baby_head(64, 36, 18)
    p += baby_face(64, 36, 8, 34, r=4)
    # boné
    p.append(path_fill("M 46 34 A 18 18 0 0 1 82 34 Z", v))
    p.append(path("M 46 34 A 18 18 0 0 1 82 34 Z", "none", sw=4))
    p.append(rect_fill(80, 30, 18, 8, 4, v))
    p.append(rect(80, 30, 18, 8, 4, "none", sw=4))
    p.append(circ_fill(64, 20, 3, OUTLINE))
    # camiseta
    p.append(rect_fill(42, 54, 44, 32, 10, c))
    p.append(rect_fill(42, 74, 44, 12, 6, cs))
    p.append(light_line(50, 62, 60, 56, cl, sw=8))
    p.append(rect(42, 54, 44, 32, 10, "none"))
    # braço acenando + braço baixo
    p.append(double_line(84, 60, 100, 42, SKIN, w=9, ow=17))
    p.append(double_line(46, 60, 38, 76, SKIN, w=9, ow=17))
    # shorts, pernas, sapatos
    p.append(rect_fill(46, 86, 36, 14, 6, FAM["laranja"][0]))
    p.append(rect(46, 86, 36, 14, 6, "none", sw=4))
    p.append(line(64, 88, 64, 98, OUTLINE))
    p.append(double_line(54, 100, 54, 108, SKIN, w=8, ow=15))
    p.append(double_line(74, 100, 74, 108, SKIN, w=8, ow=15))
    p.append(rect_fill(47, 106, 14, 9, 4, v))
    p.append(rect(47, 106, 14, 9, 4, "none", sw=4))
    p.append(rect_fill(67, 106, 14, 9, 4, v))
    p.append(rect(67, 106, 14, 9, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 kids
def kids():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    for cx, cy, rr, col in [(32, 42, 12, g), (64, 36, 13, a), (96, 42, 12, r)]:
        p.append(path_fill(f"M {cx - rr} {cy} A {rr} {rr} 0 0 1 {cx + rr} {cy} Z", OUTLINE))
        p += baby_head(cx, cy, rr)
        p.append(path(f"M {cx - rr} {cy} A {rr} {rr} 0 0 1 {cx + rr} {cy} Z", "none", sw=4))
        p += baby_face(cx, cy, 5, cy - 2, r=3)
    # corpos
    p.append(rect_fill(20, 54, 24, 28, 8, g))
    p.append(rect(20, 54, 24, 28, 8, "none"))
    p.append(rect_fill(50, 49, 28, 33, 8, a))
    p.append(rect(50, 49, 28, 33, 8, "none"))
    p.append(rect_fill(84, 54, 24, 28, 8, r))
    p.append(rect(84, 54, 24, 28, 8, "none"))
    # perninhas
    for x in (28, 38, 58, 70, 90, 100):
        p.append(double_line(x, 82, x, 100, SKIN, w=6, ow=13))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 baby-bottle
def baby_bottle():
    b, bs, bl = FAM["azul"]
    p = []
    # bico
    p.append(path_fill("M 52 36 L 55 18 Q 64 10 73 18 L 76 36 Z", SKIN))
    p.append(path("M 52 36 L 55 18 Q 64 10 73 18 L 76 36 Z", "none", sw=4))
    p.append(circ_fill(64, 14, 4, SKIN))
    # anel
    p.append(rect_fill(42, 36, 44, 11, 5, b))
    p.append(rect(42, 36, 44, 11, 5, "none", sw=4))
    # corpo + leite
    p.append(rect_fill(38, 47, 52, 61, 12, WHITE))
    p.append(rect_fill(38, 78, 52, 30, 10, bl))
    p.append(light_line(46, 56, 54, 52, WHITE, sw=8))
    p.append(rect(38, 47, 52, 61, 12, "none"))
    # medidas
    p.append(line(48, 58, 56, 58, OUTLINE))
    p.append(line(48, 68, 56, 68, OUTLINE))
    p.append(line(48, 88, 56, 88, OUTLINE))
    p.append(line(48, 98, 56, 98, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 baby-food
def baby_food():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # colher
    p.append(double_line(88, 58, 106, 22, NEUTRAL_MID, w=8, ow=16))
    p.append(path_fill("M 100 14 Q 112 10 114 20 Q 112 28 102 26 Q 98 20 100 14 Z", NEUTRAL_MID))
    p.append(path("M 100 14 Q 112 10 114 20 Q 112 28 102 26 Q 98 20 100 14 Z", "none", sw=4))
    # tigela
    p.append(path_fill("M 26 64 L 102 64 Q 102 98 64 104 Q 26 98 26 64 Z", o))
    p.append(path_fill("M 30 92 Q 64 102 98 92 L 98 96 Q 96 104 64 104 Q 32 104 30 96 Z", os_))
    p.append(light_line(34, 72, 46, 66, ol, sw=8))
    p.append(path("M 26 64 L 102 64 Q 102 98 64 104 Q 26 98 26 64 Z", "none"))
    # papinha
    p.append(path_fill("M 32 64 Q 64 54 96 64 Q 64 72 32 64 Z", a))
    p.append(path("M 32 64 Q 64 54 96 64 Q 64 72 32 64 Z", "none", sw=4))
    # vapor
    p.append(path("M 48 48 Q 52 42 48 36", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 48 Q 68 42 64 36", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 baby-food-jar
def baby_food_jar():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    # tampa
    p.append(rect_fill(36, 16, 56, 16, 6, a))
    p.append(rect(36, 16, 56, 16, 6, "none"))
    p.append(line(48, 18, 48, 30, OUTLINE))
    p.append(line(64, 18, 64, 30, OUTLINE))
    p.append(line(80, 18, 80, 30, OUTLINE))
    # pote
    p.append(rect_fill(34, 32, 60, 76, 10, WHITE))
    p.append(rect_fill(34, 94, 60, 14, 8, NEUTRAL_MID))
    p.append(light_line(42, 40, 50, 34, WHITE, sw=8))
    p.append(rect(34, 32, 60, 76, 10, "none"))
    # rótulo com maçã
    p.append(rect_fill(34, 60, 60, 28, 4, g))
    p.append(rect(34, 60, 60, 28, 4, "none", sw=4))
    p.append(circ_fill(64, 76, 8, FAM["vermelho"][0]))
    p.append(circ(64, 76, 8, "none", sw=4))
    p.append(line(64, 68, 64, 62, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 pacifier
def pacifier():
    r, rs, rl = FAM["rosa"]
    p = []
    # bico
    p.append(path_fill("M 54 42 L 57 20 Q 64 10 71 20 L 74 42 Z", SKIN))
    p.append(path("M 54 42 L 57 20 Q 64 10 71 20 L 74 42 Z", "none", sw=4))
    p.append(circ_fill(64, 16, 4, SKIN))
    # escudo
    p.append(path_fill("M 26 52 Q 64 38 102 52 Q 106 68 90 72 L 38 72 Q 22 68 26 52 Z", r))
    p.append(path_fill("M 30 66 Q 64 72 98 66 L 96 70 Q 90 72 64 72 Q 38 72 32 70 Z", rs))
    p.append(light_line(34, 52, 46, 47, rl, sw=8))
    p.append(path("M 26 52 Q 64 38 102 52 Q 106 68 90 72 L 38 72 Q 22 68 26 52 Z", "none"))
    p.append(circ_fill(40, 56, 4, rl))
    p.append(circ_fill(88, 56, 4, rl))
    # argola
    p.append(rect_fill(58, 72, 12, 10, 4, rs))
    p.append(rect(58, 72, 12, 10, 4, "none", sw=4))
    p.append(circ(64, 94, 14, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 pacifier-clip
def pacifier_clip():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    p = []
    # prendedor
    p.append(rect_fill(52, 12, 24, 20, 6, a))
    p.append(rect(52, 12, 24, 20, 6, "none"))
    p.append(line(52, 22, 76, 22, OUTLINE))
    p.append(circ_fill(64, 22, 4, OUTLINE))
    p.append(line(58, 32, 58, 40, OUTLINE, sw=5))
    p.append(line(70, 32, 70, 40, OUTLINE, sw=5))
    # cordão
    p.append(double_path("M 64 40 Q 88 58 64 76", c, w=7, ow=15))
    # chupeta pequena embaixo
    p.append(path_fill("M 58 80 L 60 68 Q 64 62 68 68 L 70 80 Z", SKIN))
    p.append(path("M 58 80 L 60 68 Q 64 62 68 68 L 70 80 Z", "none", sw=4))
    p.append(path_fill("M 44 84 Q 64 76 84 84 Q 86 94 76 96 L 52 96 Q 42 94 44 84 Z", r))
    p.append(path("M 44 84 Q 64 76 84 84 Q 86 94 76 96 L 52 96 Q 42 94 44 84 Z", "none", sw=4))
    p.append(circ(64, 108, 9, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 diaper
def diaper():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # abas laterais
    p.append(rect_fill(22, 46, 12, 12, 4, a))
    p.append(rect(22, 46, 12, 12, 4, "none", sw=4))
    p.append(rect_fill(94, 46, 12, 12, 4, a))
    p.append(rect(94, 46, 12, 12, 4, "none", sw=4))
    # corpo
    p.append(path_fill("M 28 40 L 100 40 L 96 66 Q 88 92 64 92 Q 40 92 32 66 Z", WHITE))
    p.append(path_fill("M 34 82 Q 64 92 94 82 L 92 86 Q 86 92 64 92 Q 42 92 36 86 Z", NEUTRAL_MID))
    p.append(path("M 28 40 L 100 40 L 96 66 Q 88 92 64 92 Q 40 92 32 66 Z", "none"))
    # cintura
    p.append(rect_fill(28, 40, 72, 14, 6, b))
    p.append(rect(28, 40, 72, 14, 6, "none", sw=4))
    p.append(line(46, 42, 46, 52, OUTLINE))
    p.append(line(64, 42, 64, 52, OUTLINE))
    p.append(line(82, 42, 82, 52, OUTLINE))
    # bolinhas
    p.append(circ_fill(52, 70, 4, bl))
    p.append(circ_fill(76, 70, 4, bl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 diaper-bag
def diaper_bag():
    r, rs, rl = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    p = []
    # mamadeira saindo da bolsa
    p.append(path_fill("M 78 26 L 80 14 Q 84 10 88 14 L 90 26 Z", SKIN))
    p.append(path("M 78 26 L 80 14 Q 84 10 88 14 L 90 26 Z", "none", sw=4))
    p.append(rect_fill(76, 26, 16, 18, 5, c))
    p.append(rect(76, 26, 16, 18, 5, "none", sw=4))
    # alças
    p.append(path("M 44 44 Q 44 22 64 22 Q 84 22 84 44", "none", sw=6, stroke=OUTLINE))
    p.append(path("M 50 44 Q 50 30 64 30 Q 78 30 78 44", "none", sw=5, stroke=rs))
    # corpo
    p.append(rect_fill(26, 42, 76, 66, 12, r))
    p.append(rect_fill(26, 94, 76, 14, 10, rs))
    p.append(light_line(34, 52, 46, 46, rl, sw=8))
    p.append(rect(26, 42, 76, 66, 12, "none"))
    # aba
    p.append(rect_fill(26, 42, 76, 22, 10, rs))
    p.append(rect(26, 42, 76, 22, 10, "none", sw=4))
    p.append(circ_fill(64, 53, 5, rl))
    p.append(circ(64, 53, 5, "none", sw=4))
    # bolso frontal
    p.append(rect_fill(40, 76, 48, 28, 8, rl))
    p.append(rect(40, 76, 48, 28, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 baby-room
def baby_room():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # parede
    p.append(rect_fill(14, 14, 100, 100, 10, NEUTRAL_LIGHT))
    p.append(rect(14, 14, 100, 100, 10, "none"))
    # piso
    p.append(rect_fill(14, 94, 100, 20, 8, FAM["laranja"][2]))
    p.append(rect(14, 94, 100, 20, 8, "none", sw=4))
    # janela com sol
    p.append(rect_fill(26, 26, 32, 32, 6, c))
    p.append(rect(26, 26, 32, 32, 6, "none", sw=4))
    p.append(line(42, 26, 42, 58, OUTLINE))
    p.append(line(26, 42, 58, 42, OUTLINE))
    p.append(circ_fill(36, 34, 5, a))
    # berço
    p.append(rect_fill(66, 66, 40, 36, 6, WHITE))
    p.append(rect(66, 66, 40, 36, 6, "none", sw=4))
    for x in (74, 82, 90, 98):
        p.append(line(x, 66, x, 96, OUTLINE))
    p.append(rect_fill(68, 86, 36, 12, 4, r))
    p.append(rect(68, 86, 36, 12, 4, "none", sw=4))
    # tapete
    p.append(path_fill("M 24 106 Q 44 98 64 106 Q 44 114 24 106 Z", FAM["verde"][2]))
    p.append(path("M 24 106 Q 44 98 64 106 Q 44 114 24 106 Z", "none", sw=4))
    p.append(spark(100, 26, 6))
    return "".join(p)

# ---------------------------------------------------------------- 16 crib
def crib():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["rosa"]
    p = []
    # postes
    p.append(rect_fill(16, 28, 8, 80, 4, bs))
    p.append(rect(16, 28, 8, 80, 4, "none", sw=4))
    p.append(rect_fill(104, 28, 8, 80, 4, bs))
    p.append(rect(104, 28, 8, 80, 4, "none", sw=4))
    p.append(circ_fill(20, 26, 6, b))
    p.append(circ(20, 26, 6, "none", sw=4))
    p.append(circ_fill(108, 26, 6, b))
    p.append(circ(108, 26, 6, "none", sw=4))
    # trilhos
    p.append(rect_fill(16, 32, 96, 10, 5, b))
    p.append(rect(16, 32, 96, 10, 5, "none", sw=4))
    p.append(rect_fill(16, 96, 96, 10, 5, b))
    p.append(rect(16, 96, 96, 10, 5, "none", sw=4))
    # grades
    for x in (32, 44, 56, 68, 80, 92):
        p.append(line(x, 42, x, 96, OUTLINE))
    # colchão + manta + travesseiro
    p.append(rect_fill(26, 78, 76, 16, 6, WHITE))
    p.append(rect(26, 78, 76, 16, 6, "none", sw=4))
    p.append(rect_fill(26, 78, 42, 16, 6, rl))
    p.append(rect(26, 78, 42, 16, 6, "none", sw=4))
    p.append(rect_fill(72, 80, 24, 12, 5, WHITE))
    p.append(rect(72, 80, 24, 12, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 cradle
def cradle():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # capota
    p.append(path_fill("M 24 70 Q 24 34 62 34 L 62 70 Z", bl))
    p.append(path("M 24 70 Q 24 34 62 34 L 62 70 Z", "none"))
    # cesto
    p.append(rect_fill(22, 70, 84, 26, 10, o))
    p.append(rect_fill(22, 84, 84, 12, 8, os_))
    p.append(light_line(30, 76, 42, 72, ol, sw=8))
    p.append(rect(22, 70, 84, 26, 10, "none"))
    for x in (40, 58, 76, 92):
        p.append(line(x, 70, x, 94, OUTLINE))
    # balanço (arco)
    p.append(path("M 16 104 Q 64 120 112 104", "none", sw=6, stroke=OUTLINE))
    p.append(line(30, 96, 30, 108, OUTLINE, sw=5))
    p.append(line(98, 96, 98, 108, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 bassinet
def bassinet():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # cesto
    p.append(path_fill("M 26 36 Q 64 28 102 36 L 98 62 Q 64 70 30 62 Z", a))
    p.append(path_fill("M 30 56 Q 64 62 98 56 L 97 60 Q 64 68 31 60 Z", a_s))
    p.append(light_line(34, 42, 46, 38, a_l, sw=8))
    p.append(path("M 26 36 Q 64 28 102 36 L 98 62 Q 64 70 30 62 Z", "none"))
    p.append(line(40, 38, 38, 58, OUTLINE))
    p.append(line(64, 36, 64, 60, OUTLINE))
    p.append(line(88, 38, 90, 58, OUTLINE))
    # travesseiro
    p.append(path_fill("M 34 44 Q 46 36 58 44 Q 46 50 34 44 Z", WHITE))
    p.append(path("M 34 44 Q 46 36 58 44 Q 46 50 34 44 Z", "none", sw=4))
    # suporte em X
    p.append(double_line(42, 64, 28, 108, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(86, 64, 100, 108, FAM["azul"][0], w=6, ow=14))
    p.append(line(34, 88, 94, 88, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 stroller
def stroller():
    r, rs, rl = FAM["roxo"]
    ro, ros, rol = FAM["rosa"]
    p = []
    # capota
    p.append(path_fill("M 32 62 Q 32 24 70 24 Q 98 24 98 52 L 98 62 Z", r))
    p.append(path_fill("M 32 52 Q 32 28 66 26 L 70 26 Q 96 26 96 50 L 96 52 Q 64 44 32 52 Z", rs))
    p.append(light_line(40, 36, 52, 30, rl, sw=8))
    p.append(path("M 32 62 Q 32 24 70 24 Q 98 24 98 52 L 98 62 Z", "none"))
    # assento
    p.append(rect_fill(38, 58, 46, 32, 10, ro))
    p.append(rect_fill(38, 78, 46, 12, 6, ros))
    p.append(rect(38, 58, 46, 32, 10, "none"))
    # alça
    p.append(line(96, 52, 114, 32, OUTLINE, sw=6))
    p.append(line(92, 60, 106, 42, OUTLINE, sw=5))
    # estrutura + cesto
    p.append(line(44, 90, 40, 100, OUTLINE, sw=5))
    p.append(line(84, 90, 92, 100, OUTLINE, sw=5))
    p.append(path_fill("M 44 92 Q 64 86 84 92 L 80 100 L 48 100 Z", NEUTRAL_MID))
    p.append(path("M 44 92 Q 64 86 84 92 L 80 100 L 48 100 Z", "none", sw=4))
    # rodas
    p.append(circ(42, 102, 10, NEUTRAL_DARK))
    p.append(circ_fill(42, 102, 4, WHITE))
    p.append(circ(90, 102, 10, NEUTRAL_DARK))
    p.append(circ_fill(90, 102, 4, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 baby-bouncer
def baby_bouncer():
    g, gs, gl = FAM["verde"]
    p = []
    # estrutura em A
    p.append(double_line(34, 108, 64, 28, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(94, 108, 64, 28, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(42, 92, 86, 92, FAM["azul"][0], w=5, ow=12))
    # arco de brinquedos
    p.append(path("M 42 36 Q 64 18 86 36", "none", sw=5, stroke=OUTLINE))
    p.append(line(64, 22, 64, 32, OUTLINE))
    p.append(spark_no_stroke(64, 38, 6, fill="#FFE59A"))
    # assento tipo rede, baixo e largo
    p.append(path_fill("M 38 96 Q 64 58 90 96 Q 64 104 38 96 Z", g))
    p.append(path_fill("M 42 90 Q 64 64 86 90 Q 64 96 42 90 Z", gs))
    p.append(path("M 38 96 Q 64 58 90 96 Q 64 104 38 96 Z", "none"))
    # cabeça do bebê
    p += baby_head(64, 52, 14)
    p.append(hair_tuft(64, 39))
    p += baby_face(64, 52, 6, 50, r=4)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 baby-carrier
def baby_carrier():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # alças
    p.append(double_path("M 48 28 Q 40 64 46 98", b, w=10, ow=18))
    p.append(double_path("M 80 28 Q 88 64 82 98", b, w=10, ow=18))
    # bolsa
    p.append(rect_fill(44, 54, 40, 50, 12, c))
    p.append(rect_fill(44, 90, 40, 14, 10, cs))
    p.append(light_line(50, 62, 58, 58, cl, sw=8))
    p.append(rect(44, 54, 40, 50, 12, "none"))
    # cinto
    p.append(rect_fill(40, 96, 48, 10, 5, bs))
    p.append(rect(40, 96, 48, 10, 5, "none", sw=4))
    # cabeça do bebê
    p += baby_head(64, 44, 16)
    p.append(hair_tuft(64, 29))
    p += baby_face(64, 44, 6, 42, r=4)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 baby-car-seat
def baby_car_seat():
    b, bs, bl = FAM["azul"]
    p = []
    # alça
    p.append(path("M 40 28 Q 64 8 88 28", "none", sw=6, stroke=OUTLINE))
    # casco
    p.append(path_fill("M 30 42 Q 30 24 48 24 L 80 24 Q 98 24 98 44 L 98 92 Q 98 108 82 108 L 46 108 Q 30 108 30 92 Z", b))
    p.append(path_fill("M 30 92 Q 30 108 46 108 L 82 108 Q 98 108 98 92 L 98 94 Q 64 102 30 94 Z", bs))
    p.append(light_line(38, 34, 48, 28, bl, sw=8))
    p.append(path("M 30 42 Q 30 24 48 24 L 80 24 Q 98 24 98 44 L 98 92 Q 98 108 82 108 L 46 108 Q 30 108 30 92 Z", "none"))
    # assento interno
    p.append(path_fill("M 42 44 Q 42 34 52 34 L 76 34 Q 86 34 86 44 L 86 86 Q 86 96 76 96 L 52 96 Q 42 96 42 86 Z", bl))
    p.append(path("M 42 44 Q 42 34 52 34 L 76 34 Q 86 34 86 44 L 86 86 Q 86 96 76 96 L 52 96 Q 42 96 42 86 Z", "none", sw=4))
    # cabeça do bebê + cinto
    p += baby_head(64, 52, 13)
    p += baby_face(64, 52, 5, 50, r=3)
    p.append(line(56, 66, 64, 80, OUTLINE))
    p.append(line(72, 66, 64, 80, OUTLINE))
    p.append(rect_fill(60, 78, 8, 8, 3, FAM["amarelo"][0]))
    p.append(rect(60, 78, 8, 8, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 baby-monitor
def baby_monitor():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # antena
    p.append(line(92, 24, 102, 14, OUTLINE, sw=5))
    p.append(circ_fill(103, 13, 4, OUTLINE))
    # tela
    p.append(rect_fill(30, 22, 68, 56, 10, NEUTRAL_DARK))
    p.append(rect(30, 22, 68, 56, 10, "none"))
    p.append(rect_fill(36, 28, 56, 44, 6, cl))
    p.append(rect(36, 28, 56, 44, 6, "none", sw=4))
    # bebê na tela
    p.append(circ_fill(64, 48, 12, SKIN))
    p.append(circ(64, 48, 12, "none", sw=4))
    p.append(circ_fill(59, 46, 2, OUTLINE))
    p.append(circ_fill(69, 46, 2, OUTLINE))
    p.append(path("M 60 54 Q 64 57 68 54", "none", sw=4, stroke=OUTLINE))
    # base
    p.append(rect_fill(58, 78, 12, 10, 3, b))
    p.append(rect_fill(40, 88, 48, 14, 6, b))
    p.append(rect(40, 88, 48, 14, 6, "none", sw=4))
    p.append(circ_fill(50, 95, 3, WHITE))
    p.append(circ_fill(64, 95, 3, WHITE))
    p.append(circ_fill(78, 95, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 baby-soft-toy
def baby_soft_toy():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # orelhas
    p.append(circ(40, 30, 10, o))
    p.append(circ_fill(40, 30, 5, ol))
    p.append(circ(88, 30, 10, o))
    p.append(circ_fill(88, 30, 5, ol))
    # cabeça + focinho
    p += head_circ(64, 48, 22, o, os_, ol)
    p.append(path_fill("M 52 54 Q 64 48 76 54 Q 76 66 64 68 Q 52 66 52 54 Z", ol))
    p.append(path("M 52 54 Q 64 48 76 54 Q 76 66 64 68 Q 52 66 52 54 Z", "none", sw=4))
    p.append(path_fill("M 60 56 Q 64 53 68 56 Q 68 61 64 62 Q 60 61 60 56 Z", OUTLINE))
    p += baby_face(64, 48, 9, 42, r=4)
    # corpo + barriga
    p.append(path_fill("M 40 86 Q 64 74 88 86 Q 92 104 64 106 Q 36 104 40 86 Z", o))
    p.append(path_fill("M 50 90 Q 64 84 78 90 Q 78 102 64 103 Q 50 102 50 90 Z", ol))
    p.append(path("M 40 86 Q 64 74 88 86 Q 92 104 64 106 Q 36 104 40 86 Z", "none"))
    # braços e pés
    p.append(circ(36, 84, 9, o))
    p.append(circ(92, 84, 9, o))
    p.append(circ(48, 106, 8, o, sw=4))
    p.append(circ(80, 106, 8, o, sw=4))
    # laço
    p.append(polygon("58,70 64,74 58,78", v, sw=4))
    p.append(polygon("70,70 64,74 70,78", v, sw=4))
    p.append(circ_fill(64, 74, 3, vs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 rattle
def rattle():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    # bola
    p.append(circ_fill(64, 32, 20, a))
    p.append(path_fill("M 46 32 A 20 20 0 0 0 82 32 A 20 20 0 0 0 46 32 Z", a_s))
    p.append(light_line(50, 22, 58, 16, a_l, sw=8))
    p.append(circ(64, 32, 20, "none"))
    p.append(path("M 47 26 Q 64 34 81 26", "none", sw=4, stroke=v))
    p.append(path("M 47 40 Q 64 48 81 40", "none", sw=4, stroke=v))
    # colarinho
    p.append(rect_fill(54, 50, 20, 10, 5, v))
    p.append(rect(54, 50, 20, 10, 5, "none", sw=4))
    # cabo + ponta
    p.append(rect_fill(58, 60, 12, 40, 6, c))
    p.append(rect_fill(58, 88, 12, 12, 6, cs))
    p.append(rect(58, 60, 12, 40, 6, "none"))
    p.append(circ(64, 106, 10, c))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 baby-blanket
def baby_blanket():
    r, rs, rl = FAM["rosa"]
    p = []
    # manta dobrada
    p.append(rect_fill(24, 40, 80, 56, 10, r))
    p.append(rect_fill(24, 82, 80, 14, 8, rs))
    p.append(light_line(32, 48, 44, 44, rl, sw=8))
    p.append(rect(24, 40, 80, 56, 10, "none"))
    # dobra superior
    p.append(rect_fill(24, 40, 80, 18, 10, rl))
    p.append(rect(24, 40, 80, 18, 10, "none", sw=4))
    # vincos
    p.append(line(24, 66, 104, 66, OUTLINE))
    p.append(line(24, 82, 104, 82, OUTLINE))
    # estrelinhas
    p.append(spark_no_stroke(44, 74, 5, fill="#FFE59A"))
    p.append(spark_no_stroke(84, 74, 5, fill="#FFE59A"))
    p.append(spark_no_stroke(64, 90, 5, fill="#FFE59A"))
    # canto dobrado
    p.append(polygon("104,96 88,96 104,80", rs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 swaddle
def swaddle():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    p = []
    # rolo
    p.append(rect_fill(22, 52, 84, 34, 17, c))
    p.append(path_fill("M 24 70 Q 24 86 40 86 L 88 86 Q 104 86 104 70 L 104 74 Q 104 86 88 86 L 40 86 Q 24 86 24 74 Z", cs))
    p.append(light_line(32, 60, 46, 56, cl, sw=8))
    p.append(rect(22, 52, 84, 34, 17, "none"))
    # faixas
    p.append(line(46, 52, 46, 86, OUTLINE))
    p.append(line(82, 52, 82, 86, OUTLINE))
    # laço em cima
    p.append(polygon("50,40 62,48 50,56", r, sw=4))
    p.append(polygon("78,40 66,48 78,56", r, sw=4))
    p.append(circ(64, 48, 5, rs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 baby-onesie
def baby_onesie():
    g, gs, gl = FAM["verde"]
    p = []
    # mangas
    p.append(rect_fill(22, 34, 20, 16, 6, g))
    p.append(rect(22, 34, 20, 16, 6, "none", sw=4))
    p.append(rect_fill(86, 34, 20, 16, 6, g))
    p.append(rect(86, 34, 20, 16, 6, "none", sw=4))
    # tronco
    p.append(rect_fill(40, 30, 48, 54, 10, g))
    p.append(rect_fill(40, 70, 48, 14, 6, gs))
    p.append(light_line(48, 38, 58, 34, gl, sw=8))
    p.append(rect(40, 30, 48, 54, 10, "none"))
    # parte de baixo com abertura das pernas
    p.append(path_fill("M 40 80 L 40 92 Q 40 104 52 104 L 58 104 Q 64 94 70 104 L 76 104 Q 88 104 88 92 L 88 80 Z", g))
    p.append(path("M 40 80 L 40 92 Q 40 104 52 104 L 58 104 Q 64 94 70 104 L 76 104 Q 88 104 88 92 L 88 80 Z", "none", sw=4))
    # gola + botões + estrela
    p.append(path("M 52 30 Q 64 40 76 30", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(64, 52, 3, OUTLINE))
    p.append(circ_fill(64, 64, 3, OUTLINE))
    p.append(spark_no_stroke(64, 76, 5, fill="#FFE59A"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 baby-romper
def baby_romper():
    r, rs, rl = FAM["rosa"]
    p = []
    # alças
    p.append(rect_fill(46, 14, 8, 16, 4, rs))
    p.append(rect(46, 14, 8, 16, 4, "none", sw=4))
    p.append(rect_fill(74, 14, 8, 16, 4, rs))
    p.append(rect(74, 14, 8, 16, 4, "none", sw=4))
    # mangas curtas
    p.append(rect_fill(18, 32, 20, 16, 6, r))
    p.append(rect(18, 32, 20, 16, 6, "none", sw=4))
    p.append(rect_fill(90, 32, 20, 16, 6, r))
    p.append(rect(90, 32, 20, 16, 6, "none", sw=4))
    # parte de cima
    p.append(rect_fill(36, 26, 56, 36, 10, r))
    p.append(rect_fill(36, 52, 56, 10, 5, rs))
    p.append(light_line(44, 34, 54, 30, rl, sw=8))
    p.append(rect(36, 26, 56, 36, 10, "none"))
    # shorts
    p.append(rect_fill(36, 62, 56, 34, 10, r))
    p.append(rect_fill(36, 88, 56, 8, 4, rs))
    p.append(rect(36, 62, 56, 34, 10, "none"))
    p.append(line(64, 66, 64, 96, OUTLINE))
    # botões + bolso
    p.append(circ_fill(64, 38, 3, OUTLINE))
    p.append(circ_fill(64, 50, 3, OUTLINE))
    p.append(rect_fill(76, 68, 10, 10, 3, rl))
    p.append(rect(76, 68, 10, 10, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 baby-shoes
def baby_shoes():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # sapato de trás
    p.append(path_fill("M 52 62 Q 52 50 66 50 L 88 50 Q 100 50 100 64 L 100 76 Q 100 84 90 84 L 62 84 Q 52 84 52 74 Z", c))
    p.append(path("M 52 62 Q 52 50 66 50 L 88 50 Q 100 50 100 64 L 100 76 Q 100 84 90 84 L 62 84 Q 52 74 52 74 Z", "none"))
    p.append(rect_fill(52, 76, 48, 8, 4, WHITE))
    p.append(rect(52, 76, 48, 8, 4, "none", sw=4))
    # sapato da frente
    p.append(path_fill("M 28 78 Q 28 66 42 66 L 64 66 Q 76 66 76 80 L 76 92 Q 76 100 66 100 L 38 100 Q 28 100 28 90 Z", b))
    p.append(path_fill("M 28 90 Q 28 100 38 100 L 66 100 Q 76 100 76 92 L 76 94 Q 76 100 66 100 L 38 100 Q 28 100 28 92 Z", bs))
    p.append(light_line(36, 74, 46, 70, bl, sw=8))
    p.append(path("M 28 78 Q 28 66 42 66 L 64 66 Q 76 66 76 80 L 76 92 Q 76 100 66 100 L 38 100 Q 28 100 28 90 Z", "none"))
    p.append(rect_fill(28, 92, 48, 8, 4, WHITE))
    p.append(rect(28, 92, 48, 8, 4, "none", sw=4))
    # tira
    p.append(rect_fill(48, 66, 10, 12, 4, a))
    p.append(rect(48, 66, 10, 12, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 baby-socks
def baby_socks():
    r, rs, rl = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    p = []
    # meia de trás (ciano, deslocada)
    p.append(path_fill("M 62 34 L 78 34 L 78 80 L 94 80 Q 106 80 106 90 Q 106 100 94 100 L 72 100 Q 62 100 62 90 Z", c))
    p.append(path("M 62 34 L 78 34 L 78 80 L 94 80 Q 106 80 106 90 Q 106 100 94 100 L 72 100 Q 62 100 62 90 Z", "none"))
    p.append(rect_fill(62, 34, 16, 12, 4, cs))
    p.append(rect(62, 34, 16, 12, 4, "none", sw=4))
    # meia da frente (rosa)
    p.append(path_fill("M 26 28 L 42 28 L 42 74 L 58 74 Q 70 74 70 84 Q 70 94 58 94 L 36 94 Q 26 94 26 84 Z", r))
    p.append(path_fill("M 26 84 Q 26 94 36 94 L 58 94 Q 70 94 70 84 L 70 86 Q 70 94 58 94 L 36 94 Q 26 94 26 86 Z", rs))
    p.append(light_line(30, 36, 38, 32, rl, sw=8))
    p.append(path("M 26 28 L 42 28 L 42 74 L 58 74 Q 70 74 70 84 Q 70 94 58 94 L 36 94 Q 26 94 26 84 Z", "none"))
    p.append(rect_fill(26, 28, 16, 12, 4, rs))
    p.append(rect(26, 28, 16, 12, 4, "none", sw=4))
    p.append(circ_fill(52, 82, 4, rl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 baby-hat
def baby_hat():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # pompom
    p.append(circ(64, 24, 10, WHITE))
    # gorro
    p.append(path_fill("M 34 66 Q 34 30 64 30 Q 94 30 94 66 Z", a))
    p.append(path_fill("M 34 56 Q 64 48 94 56 L 94 66 L 34 66 Z", a_s))
    p.append(light_line(42, 44, 52, 38, a_l, sw=8))
    p.append(path("M 34 66 Q 34 30 64 30 Q 94 30 94 66 Z", "none"))
    p.append(path("M 40 52 Q 64 44 88 52", "none", sw=4, stroke=OUTLINE))
    # barra dobrada
    p.append(rect_fill(30, 66, 68, 16, 8, a_s))
    p.append(rect(30, 66, 68, 16, 8, "none"))
    p.append(line(48, 68, 48, 80, OUTLINE))
    p.append(line(64, 68, 64, 80, OUTLINE))
    p.append(line(80, 68, 80, 80, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 baby-bib
def baby_bib():
    c, cs, cl = FAM["ciano"]
    p = []
    # amarras
    p.append(line(44, 28, 30, 16, OUTLINE, sw=5))
    p.append(line(84, 28, 98, 16, OUTLINE, sw=5))
    # corpo
    p.append(path_fill("M 44 26 Q 64 18 84 26 L 92 46 Q 96 80 84 96 Q 64 106 44 96 Q 32 80 36 46 Z", c))
    p.append(path_fill("M 38 88 Q 64 100 90 88 L 90 92 Q 84 100 64 104 Q 44 100 38 92 Z", cs))
    p.append(light_line(44, 40, 54, 34, cl, sw=8))
    p.append(path("M 44 26 Q 64 18 84 26 L 92 46 Q 96 80 84 96 Q 64 106 44 96 Q 32 80 36 46 Z", "none"))
    # decote
    p.append(path_fill("M 50 26 Q 64 40 78 26 Q 64 32 50 26 Z", WHITE))
    p.append(path("M 50 26 Q 64 40 78 26", "none", sw=4, stroke=OUTLINE))
    # bolso
    p.append(path_fill("M 44 80 Q 64 72 84 80 L 84 90 Q 64 98 44 90 Z", cs))
    p.append(path("M 44 80 Q 64 72 84 80 L 84 90 Q 64 98 44 90 Z", "none", sw=4))
    # bolinhas
    p.append(circ_fill(52, 56, 4, cl))
    p.append(circ_fill(76, 56, 4, cl))
    p.append(circ_fill(64, 66, 4, cl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 baby-spoon
def baby_spoon():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # concha
    p.append(path_fill("M 48 34 Q 48 20 64 20 Q 80 20 80 34 Q 80 46 64 46 Q 48 46 48 34 Z", c))
    p.append(path_fill("M 52 36 Q 52 26 64 26 Q 76 26 76 36 Q 76 42 64 42 Q 52 42 52 36 Z", cl))
    p.append(path("M 48 34 Q 48 20 64 20 Q 80 20 80 34 Q 80 46 64 46 Q 48 46 48 34 Z", "none"))
    # cabo
    p.append(rect_fill(58, 46, 12, 62, 6, a))
    p.append(rect_fill(58, 96, 12, 12, 6, a_s))
    p.append(rect(58, 46, 12, 62, 6, "none"))
    p.append(circ_fill(64, 60, 3, OUTLINE))
    p.append(circ_fill(64, 72, 3, OUTLINE))
    p.append(circ_fill(64, 84, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 baby-bath
def baby_bath():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # bolhas
    p.append(circ_fill(40, 46, 5, WHITE))
    p.append(circ(40, 46, 5, "none", sw=4))
    p.append(circ_fill(90, 44, 4, WHITE))
    p.append(circ(90, 44, 4, "none", sw=4))
    # banheira
    p.append(path_fill("M 24 56 L 104 56 L 98 100 Q 96 110 84 110 L 44 110 Q 32 110 30 100 Z", c))
    p.append(path_fill("M 32 96 Q 64 104 96 96 L 95 100 Q 93 108 84 108 L 44 108 Q 35 108 33 100 Z", cs))
    p.append(light_line(32, 64, 44, 60, cl, sw=8))
    p.append(path("M 24 56 L 104 56 L 98 100 Q 96 110 84 110 L 44 110 Q 32 110 30 100 Z", "none"))
    # água
    p.append(path_fill("M 28 68 L 100 68 L 99 74 L 29 74 Z", bl))
    # borda
    p.append(rect_fill(20, 52, 88, 10, 5, cs))
    p.append(rect(20, 52, 88, 10, 5, "none", sw=4))
    # pezinhos
    p.append(rect_fill(36, 110, 10, 6, 3, OUTLINE))
    p.append(rect_fill(82, 110, 10, 6, 3, OUTLINE))
    # patinho por cima da borda
    p.append(path_fill("M 52 50 Q 52 40 62 40 Q 72 40 72 50 Q 72 56 62 56 Q 52 56 52 50 Z", a))
    p.append(path("M 52 50 Q 52 40 62 40 Q 72 40 72 50 Q 72 56 62 56 Q 52 56 52 50 Z", "none", sw=4))
    p.append(polygon("70,48 80,51 70,54", FAM["laranja"][0], sw=4))
    p.append(circ_fill(58, 46, 2, OUTLINE))
    p.append(path_fill("M 44 60 Q 62 54 80 60 Q 78 66 62 66 Q 46 66 44 60 Z", a))
    p.append(path("M 44 60 Q 62 54 80 60 Q 78 66 62 66 Q 46 66 44 60 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 baby-towel
def baby_towel():
    r, rs, rl = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    p = []
    # capuz
    p.append(polygon("64,14 42,46 86,46", r))
    p.append(polygon("64,24 52,42 76,42", rl, sw=4))
    # toalha
    p.append(rect_fill(34, 46, 60, 62, 10, WHITE))
    p.append(rect_fill(34, 94, 60, 14, 8, NEUTRAL_MID))
    p.append(light_line(42, 54, 52, 50, WHITE, sw=8))
    p.append(rect(34, 46, 60, 62, 10, "none"))
    # listras
    p.append(rect_fill(34, 64, 60, 8, 0, cl))
    p.append(rect_fill(34, 80, 60, 8, 0, cl))
    # estrelinha
    p.append(spark_no_stroke(64, 56, 5, fill="#FFE59A"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 baby-lotion
def baby_lotion():
    r, rs, rl = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    p = []
    # bomba
    p.append(rect_fill(56, 12, 12, 12, 3, NEUTRAL_DARK))
    p.append(rect(56, 12, 12, 12, 3, "none", sw=4))
    p.append(rect_fill(56, 12, 28, 8, 4, NEUTRAL_DARK))
    p.append(rect(56, 12, 28, 8, 4, "none", sw=4))
    p.append(rect_fill(58, 24, 12, 8, 3, WHITE))
    p.append(rect(58, 24, 12, 8, 3, "none", sw=4))
    # frasco
    p.append(rect_fill(42, 32, 44, 76, 12, r))
    p.append(rect_fill(42, 94, 44, 14, 10, rs))
    p.append(light_line(50, 40, 58, 36, rl, sw=8))
    p.append(rect(42, 32, 44, 76, 12, "none"))
    # rótulo com gota
    p.append(rect_fill(42, 60, 44, 28, 4, WHITE))
    p.append(rect(42, 60, 44, 28, 4, "none", sw=4))
    p.append(path_fill("M 64 64 Q 72 74 64 80 Q 56 74 64 64 Z", c))
    p.append(path("M 64 64 Q 72 74 64 80 Q 56 74 64 64 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 baby-powder
def baby_powder():
    c, cs, cl = FAM["ciano"]
    p = []
    # tampa dosadora
    p.append(rect_fill(42, 20, 44, 16, 6, cs))
    p.append(rect(42, 20, 44, 16, 6, "none", sw=4))
    p.append(circ_fill(56, 28, 3, OUTLINE))
    p.append(circ_fill(64, 28, 3, OUTLINE))
    p.append(circ_fill(72, 28, 3, OUTLINE))
    # frasco
    p.append(rect_fill(46, 36, 36, 72, 12, c))
    p.append(rect_fill(46, 94, 36, 14, 10, cs))
    p.append(light_line(52, 44, 58, 40, cl, sw=8))
    p.append(rect(46, 36, 36, 72, 12, "none"))
    # rótulo com nuvem
    p.append(rect_fill(46, 62, 36, 28, 4, WHITE))
    p.append(rect(46, 62, 36, 28, 4, "none", sw=4))
    p.append(path_fill("M 54 80 Q 54 72 62 72 Q 64 66 70 70 Q 76 68 78 74 Q 82 78 76 80 L 58 80 Q 54 80 54 80 Z", cl))
    p.append(path("M 54 80 Q 54 72 62 72 Q 64 66 70 70 Q 76 68 78 74 Q 82 78 76 80 L 58 80 Q 54 80 54 80 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 baby-shampoo
def baby_shampoo():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    # tampa
    p.append(rect_fill(52, 16, 24, 18, 6, gs))
    p.append(rect(52, 16, 24, 18, 6, "none", sw=4))
    p.append(line(52, 25, 76, 25, OUTLINE))
    # frasco
    p.append(rect_fill(44, 34, 40, 74, 12, g))
    p.append(rect_fill(44, 94, 40, 14, 10, gs))
    p.append(light_line(50, 42, 58, 38, gl, sw=8))
    p.append(rect(44, 34, 40, 74, 12, "none"))
    # rótulo com bolhas
    p.append(rect_fill(44, 62, 40, 28, 4, WHITE))
    p.append(rect(44, 62, 40, 28, 4, "none", sw=4))
    p.append(circ_fill(56, 76, 5, c))
    p.append(circ(56, 76, 5, "none", sw=4))
    p.append(circ_fill(68, 70, 4, c))
    p.append(circ(68, 70, 4, "none", sw=4))
    p.append(circ_fill(74, 82, 3, c))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 baby-toys
def baby_toys():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    # blocos
    p.append(rect_fill(28, 66, 30, 30, 6, a))
    p.append(rect(28, 66, 30, 30, 6, "none"))
    p.append(circ_fill(43, 81, 7, WHITE))
    p.append(circ(43, 81, 7, "none", sw=4))
    p.append(rect_fill(70, 66, 30, 30, 6, v))
    p.append(rect(70, 66, 30, 30, 6, "none"))
    p.append(polygon("85,72 93,88 77,88", WHITE, sw=4))
    p.append(rect_fill(49, 36, 30, 30, 6, b))
    p.append(rect(49, 36, 30, 30, 6, "none"))
    p.append(spark_no_stroke(64, 51, 7, fill=WHITE))
    # bola
    p.append(circ(100, 92, 12, g))
    p.append(path("M 90 88 Q 100 94 110 88", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 baby-mobile
def baby_mobile():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # suporte
    p.append(line(64, 12, 64, 22, OUTLINE, sw=5))
    p.append(circ(64, 15, 4, "none", sw=4))
    # barra colorida
    p.append(rect_fill(26, 22, 76, 9, 4, a))
    p.append(rect(26, 22, 76, 9, 4, "none", sw=4))
    p.append(circ_fill(26, 26, 4, OUTLINE))
    p.append(circ_fill(102, 26, 4, OUTLINE))
    # fios mais longos
    p.append(line(36, 31, 36, 66, OUTLINE))
    p.append(line(64, 31, 64, 58, OUTLINE))
    p.append(line(92, 31, 92, 66, OUTLINE))
    # estrela
    p.append(spark(36, 78, 11, fill=a))
    # lua
    p.append(path_fill("M 64 58 A 11 11 0 1 0 64 80 A 9 9 0 1 1 64 58 Z", a_l))
    p.append(path("M 64 58 A 11 11 0 1 0 64 80 A 9 9 0 1 1 64 58 Z", "none", sw=4))
    # nuvem
    p.append(path_fill("M 78 78 Q 78 66 90 66 Q 94 58 102 66 Q 108 66 108 76 Q 108 84 98 84 L 86 84 Q 78 84 78 78 Z", WHITE))
    p.append(path("M 78 78 Q 78 66 90 66 Q 94 58 102 66 Q 108 66 108 76 Q 108 84 98 84 L 86 84 Q 78 84 78 78 Z", "none", sw=4))
    p.append(sp(108, 20, 6))
    return "".join(p)

# ---------------------------------------------------------------- 42 baby-gym
def baby_gym():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    # arcos coloridos (legíveis no fundo escuro)
    p.append(double_path("M 30 96 Q 30 28 64 28 Q 98 28 98 96", g, w=8, ow=16))
    p.append(double_path("M 46 96 Q 46 46 64 46 Q 82 46 82 96", c, w=6, ow=13))
    # brinquedos pendurados
    p.append(line(64, 28, 64, 42, OUTLINE))
    p.append(circ(64, 50, 8, "none", sw=5, stroke=c))
    p.append(line(48, 46, 48, 54, OUTLINE))
    p.append(spark_no_stroke(48, 62, 6, fill="#FFE59A"))
    # tapete
    p.append(rect_fill(24, 96, 80, 14, 7, g))
    p.append(rect(24, 96, 80, 14, 7, "none"))
    p.append(line(40, 98, 40, 108, OUTLINE))
    p.append(line(64, 98, 64, 108, OUTLINE))
    p.append(line(88, 98, 88, 108, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 baby-swing
def baby_swing():
    r, rs, rl = FAM["rosa"]
    p = []
    # estrutura em A + base (coloridas para ler no escuro)
    p.append(double_line(36, 108, 64, 20, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(92, 108, 64, 20, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(30, 108, 98, 108, FAM["azul"][0], w=6, ow=14))
    p.append(double_line(44, 44, 84, 44, FAM["azul"][0], w=5, ow=12))
    # pendurais
    p.append(line(52, 44, 52, 70, OUTLINE))
    p.append(line(76, 44, 76, 70, OUTLINE))
    # assento
    p.append(rect_fill(44, 70, 40, 20, 8, r))
    p.append(rect_fill(44, 82, 40, 8, 6, rs))
    p.append(rect(44, 70, 40, 20, 8, "none"))
    # cabeça do bebê
    p += baby_head(64, 56, 13)
    p.append(hair_tuft(64, 44))
    p += baby_face(64, 56, 5, 54, r=3)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 high-chair
def high_chair():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # encosto + assento
    p.append(rect_fill(44, 20, 40, 30, 8, g))
    p.append(rect(44, 20, 40, 30, 8, "none"))
    p.append(rect_fill(40, 50, 48, 14, 6, g))
    p.append(rect_fill(40, 58, 48, 6, 4, gs))
    p.append(rect(40, 50, 48, 14, 6, "none"))
    # bandeja
    p.append(rect_fill(32, 64, 64, 10, 5, a))
    p.append(rect(32, 64, 64, 10, 5, "none", sw=4))
    # pernas + apoio
    p.append(line(48, 74, 38, 108, OUTLINE, sw=6))
    p.append(line(80, 74, 90, 108, OUTLINE, sw=6))
    p.append(line(44, 92, 84, 92, OUTLINE, sw=5))
    p.append(line(40, 106, 88, 106, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 baby-walker
def baby_walker():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    # base
    p.append(path_fill("M 26 100 Q 64 88 102 100 Q 102 110 64 112 Q 26 110 26 100 Z", b))
    p.append(path("M 26 100 Q 64 88 102 100 Q 102 110 64 112 Q 26 110 26 100 Z", "none"))
    p.append(circ_fill(34, 110, 5, OUTLINE))
    p.append(circ_fill(94, 110, 5, OUTLINE))
    # postes
    p.append(line(40, 92, 48, 66, OUTLINE, sw=5))
    p.append(line(88, 92, 80, 66, OUTLINE, sw=5))
    # bandeja
    p.append(path_fill("M 34 60 Q 64 50 94 60 Q 94 70 64 72 Q 34 70 34 60 Z", a))
    p.append(path("M 34 60 Q 64 50 94 60 Q 94 70 64 72 Q 34 70 34 60 Z", "none"))
    # brinquedinhos na bandeja
    p.append(circ_fill(44, 56, 4, r))
    p.append(circ_fill(84, 56, 4, FAM["ciano"][0]))
    # cabeça do bebê
    p += baby_head(64, 44, 14)
    p.append(hair_tuft(64, 31))
    p += baby_face(64, 44, 6, 42, r=4)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 booster-seat
def booster_seat():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # encosto
    p.append(rect_fill(38, 26, 52, 40, 10, o))
    p.append(rect_fill(38, 56, 52, 10, 5, os_))
    p.append(light_line(46, 34, 56, 30, ol, sw=8))
    p.append(rect(38, 26, 52, 40, 10, "none"))
    # assento
    p.append(rect_fill(34, 66, 60, 28, 10, o))
    p.append(rect_fill(34, 84, 60, 10, 8, os_))
    p.append(rect(34, 66, 60, 28, 10, "none"))
    # cinto
    p.append(line(50, 32, 64, 72, OUTLINE))
    p.append(line(78, 32, 64, 72, OUTLINE))
    p.append(rect_fill(60, 70, 8, 8, 3, a))
    p.append(rect(60, 70, 8, 8, 3, "none", sw=4))
    # porta-copo
    p.append(circ(88, 80, 7, os_, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 potty
def potty():
    c, cs, cl = FAM["ciano"]
    p = []
    # encosto
    p.append(rect_fill(44, 26, 40, 34, 10, c))
    p.append(rect(44, 26, 40, 34, 10, "none"))
    # assento
    p.append(path_fill("M 36 60 Q 64 50 92 60 Q 92 68 64 70 Q 36 68 36 60 Z", WHITE))
    p.append(path("M 36 60 Q 64 50 92 60 Q 92 68 64 70 Q 36 68 36 60 Z", "none", sw=4))
    # base
    p.append(path_fill("M 34 70 Q 34 60 44 60 L 84 60 Q 94 60 94 70 L 94 96 Q 94 106 84 106 L 44 106 Q 34 106 34 96 Z", c))
    p.append(path_fill("M 36 94 Q 64 102 92 94 L 92 98 Q 92 106 84 106 L 44 106 Q 36 106 36 98 Z", cs))
    p.append(light_line(42, 76, 52, 72, cl, sw=8))
    p.append(path("M 34 70 Q 34 60 44 60 L 84 60 Q 94 60 94 70 L 94 96 Q 94 106 84 106 L 44 106 Q 34 106 34 96 Z", "none"))
    # alças laterais
    p.append(circ(30, 74, 6, cs, sw=4))
    p.append(circ(98, 74, 6, cs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 baby-toilet
def baby_toilet():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # caixa
    p.append(rect_fill(34, 30, 28, 26, 6, WHITE))
    p.append(rect(34, 30, 28, 26, 6, "none"))
    p.append(rect_fill(42, 34, 12, 6, 3, FAM["azul"][2]))
    p.append(rect(42, 34, 12, 6, 3, "none", sw=4))
    # assento infantil
    p.append(path_fill("M 38 56 Q 64 48 90 56 Q 90 64 64 66 Q 38 64 38 56 Z", r))
    p.append(path("M 38 56 Q 64 48 90 56 Q 90 64 64 66 Q 38 64 38 56 Z", "none", sw=4))
    # vaso
    p.append(path_fill("M 34 56 L 94 56 L 90 96 Q 88 106 78 106 L 50 106 Q 40 106 38 96 Z", WHITE))
    p.append(path_fill("M 40 94 Q 64 102 88 94 L 87 98 Q 85 106 78 106 L 50 106 Q 43 106 41 98 Z", NEUTRAL_MID))
    p.append(path("M 34 56 L 94 56 L 90 96 Q 88 106 78 106 L 50 106 Q 40 106 38 96 Z", "none"))
    # base + banquinho
    p.append(rect_fill(40, 106, 44, 6, 3, NEUTRAL_MID))
    p.append(rect(40, 106, 44, 6, 3, "none", sw=4))
    p.append(rect_fill(86, 94, 24, 14, 4, a))
    p.append(rect(86, 94, 24, 14, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 baby-teether
def baby_teether():
    g, gs, gl = FAM["verde"]
    p = []
    # anel duplo
    p.append(circ(64, 64, 26, "none", sw=16, stroke=OUTLINE))
    p.append(circ(64, 64, 26, "none", sw=10, stroke=g))
    # bolinhas ao redor
    import math as _m
    for i in range(6):
        ang = _m.radians(30 + i * 60)
        x = round(64 + 26 * _m.cos(ang))
        y = round(64 + 26 * _m.sin(ang))
        p.append(circ_fill(x, y, 5, gs))
    # estrela central
    p.append(spark_no_stroke(64, 64, 9, fill="#FFE59A"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 baby-brush
def baby_brush():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    # cabeça da escova
    p.append(path_fill("M 38 42 Q 38 20 64 20 Q 90 20 90 42 Q 90 62 64 62 Q 38 62 38 42 Z", a))
    p.append(path_fill("M 38 50 Q 64 58 90 50 L 90 54 Q 90 62 64 62 Q 38 62 38 54 Z", a_s))
    p.append(light_line(46, 30, 56, 26, a_l, sw=8))
    p.append(path("M 38 42 Q 38 20 64 20 Q 90 20 90 42 Q 90 62 64 62 Q 38 62 38 42 Z", "none"))
    # cerdas
    for (x, y) in [(48, 32), (64, 28), (80, 32), (48, 46), (64, 42), (80, 46)]:
        p.append(circ_fill(x, y, 3, OUTLINE))
    # cabo
    p.append(rect_fill(56, 62, 16, 46, 8, r))
    p.append(rect_fill(56, 96, 16, 12, 6, rs))
    p.append(rect(56, 62, 16, 46, 8, "none"))
    p.append(sp())
    return "".join(p)

BABIES = [
    ("newborn", newborn), ("infant", infant), ("toddler", toddler),
    ("child", child), ("children", children), ("kid", kid), ("kids", kids),
    ("baby-bottle", baby_bottle), ("baby-food", baby_food),
    ("baby-food-jar", baby_food_jar), ("pacifier", pacifier),
    ("pacifier-clip", pacifier_clip), ("diaper", diaper),
    ("diaper-bag", diaper_bag), ("baby-room", baby_room), ("crib", crib),
    ("cradle", cradle), ("bassinet", bassinet), ("stroller", stroller),
    ("baby-bouncer", baby_bouncer), ("baby-carrier", baby_carrier),
    ("baby-car-seat", baby_car_seat), ("baby-monitor", baby_monitor),
    ("baby-soft-toy", baby_soft_toy), ("rattle", rattle),
    ("baby-blanket", baby_blanket), ("swaddle", swaddle),
    ("baby-onesie", baby_onesie), ("baby-romper", baby_romper),
    ("baby-shoes", baby_shoes), ("baby-socks", baby_socks),
    ("baby-hat", baby_hat), ("baby-bib", baby_bib), ("baby-spoon", baby_spoon),
    ("baby-bath", baby_bath), ("baby-towel", baby_towel),
    ("baby-lotion", baby_lotion), ("baby-powder", baby_powder),
    ("baby-shampoo", baby_shampoo), ("baby-toys", baby_toys),
    ("baby-mobile", baby_mobile), ("baby-gym", baby_gym),
    ("baby-swing", baby_swing), ("high-chair", high_chair),
    ("baby-walker", baby_walker), ("booster-seat", booster_seat),
    ("potty", potty), ("baby-toilet", baby_toilet),
    ("baby-teether", baby_teether), ("baby-brush", baby_brush),
]

if __name__ == "__main__":
    assert len(BABIES) == 50, len(BABIES)
    for name, fn in BABIES:
        save(name, fn())
