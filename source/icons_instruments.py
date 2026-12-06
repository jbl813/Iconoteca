#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de INSTRUMENTOS MUSICAIS: cordas e percussão (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Cada instrumento tem um traço distintivo claro (formato do corpo, teclas,
tubos, cordas, pele do tambor) para ser reconhecível em 24 px.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("PULAR (já existe):", name)
        return
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def strings_vertical(xs, y0, y1, sw=4):
    return "".join(line(x, y0, x, y1, OUTLINE, sw=sw) for x in xs)

def strings_horizontal(ys, x0, x1, sw=4):
    return "".join(line(x0, y, x1, y, OUTLINE, sw=sw) for y in ys)

# ---------------------------------------------------------------- cello
def cello():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(59, 18, 10, 30, 4, o_s))                      # braço
    p.append(rect(59, 18, 10, 30, 4, "none", sw=4))
    p.append(circ_fill(64, 15, 6, o_s))                              # voluta
    p.append(circ(64, 15, 6, "none", sw=4))
    p.append(circ_fill(64, 56, 17, o))                               # corpo superior
    p.append(circ(64, 56, 17, "none"))
    p.append(circ_fill(64, 88, 26, o))                               # corpo inferior
    p.append(shadow_cap_circle(64, 88, 26, 100, o_s))
    p.append(light_line(46, 74, 56, 68, o_l, sw=6))
    p.append(circ(64, 88, 26, "none"))
    p.append(strings_vertical((60, 64, 68), 20, 96))
    p.append(line(50, 86, 78, 86, OUTLINE, sw=4))                    # cavalete
    p.append(path("M 48 80 Q 52 86 48 92", "none", sw=4, stroke=OUTLINE))  # efes
    p.append(path("M 80 80 Q 76 86 80 92", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 112, 64, 118, OUTLINE, sw=6))                  # espigão
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- double-bass
def double_bass():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(rect_fill(57, 18, 14, 34, 5, v_s))                      # espelho largo
    p.append(rect(57, 18, 14, 34, 5, "none", sw=4))
    p.append(circ_fill(64, 15, 6, v_s))                              # voluta
    p.append(circ(64, 15, 6, "none", sw=4))
    p.append(circ_fill(64, 54, 16, v))                               # corpo superior
    p.append(circ(64, 54, 16, "none"))
    p.append(circ_fill(64, 88, 28, v))                               # corpo inferior
    p.append(shadow_cap_circle(64, 88, 28, 102, v_s))
    p.append(light_line(44, 72, 54, 66, v_l, sw=6))
    p.append(circ(64, 88, 28, "none"))
    p.append(line(56, 40, 44, 54, OUTLINE, sw=4))                    # ombros inclinados
    p.append(line(72, 40, 84, 54, OUTLINE, sw=4))
    p.append(strings_vertical((58, 62, 66, 70), 20, 100))
    p.append(line(48, 88, 80, 88, OUTLINE, sw=4))                    # cavalete
    p.append(path("M 46 82 Q 50 88 46 94", "none", sw=4, stroke=OUTLINE))  # efes
    p.append(path("M 82 82 Q 78 88 82 94", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 114, 64, 118, OUTLINE, sw=6))                  # espigão longo
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- banjo
def banjo():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(58, 14, 12, 38, 5, a_s))                      # braço
    p.append(rect(58, 14, 12, 38, 5, "none", sw=4))
    p.append(rect_fill(54, 8, 20, 10, 4, a_s))                       # mão
    p.append(rect(54, 8, 20, 10, 4, "none", sw=4))
    p.append(circ_fill(58, 86, 30, a))                               # aro redondo
    p.append(shadow_cap_circle(58, 86, 30, 100, a_s))
    p.append(light_line(38, 70, 48, 64, a_l, sw=6))
    p.append(circ(58, 86, 30, "none"))
    p.append(circ_fill(58, 86, 23, WHITE))                           # pele branca
    p.append(circ(58, 86, 23, "none", sw=4))
    p.append(strings_vertical((52, 56, 60, 64, 68), 16, 108, sw=4))
    p.append(rect_fill(48, 104, 20, 7, 3, a_s))                      # cavalete
    for cx, cy in ((58, 56), (85, 71), (85, 101), (58, 116), (31, 101), (31, 71)):
        p.append(circ_fill(cx, cy, 3, OUTLINE))                      # ganchos do aro
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- ukulele
def ukulele():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(60, 18, 8, 32, 4, g_s))                       # braço
    p.append(rect(60, 18, 8, 32, 4, "none", sw=4))
    p.append(rect_fill(56, 8, 16, 10, 4, g_s))                       # mão
    p.append(rect(56, 8, 16, 10, 4, "none", sw=4))
    p.append(circ_fill(64, 64, 14, g))                               # corpo superior
    p.append(circ(64, 64, 14, "none"))
    p.append(circ_fill(64, 92, 21, g))                               # corpo inferior
    p.append(shadow_cap_circle(64, 92, 21, 104, g_s))
    p.append(light_line(48, 80, 56, 74, g_l, sw=6))
    p.append(circ(64, 92, 21, "none"))
    p.append(circ(64, 86, 8, "none", sw=4, stroke=FAM["amarelo"][0]))  # boca
    p.append(circ_fill(64, 86, 6, OUTLINE))
    p.append(strings_vertical((59, 62, 66, 69), 18, 104))
    p.append(rect_fill(52, 100, 24, 6, 3, g_s))                      # cavalete
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- mandolin
def mandolin():
    ro, ro_s, ro_l = FAM["rosa"]
    body = ("M 64 46 C 44 46 36 66 38 84 C 40 100 50 112 64 112 "
            "C 78 112 88 100 90 84 C 92 66 84 46 64 46 Z")
    p = []
    p.append(rect_fill(60, 14, 8, 34, 4, ro_s))                      # braço
    p.append(rect(60, 14, 8, 34, 4, "none", sw=4))
    p.append(rect_fill(56, 8, 16, 10, 4, ro_s))                      # mão
    p.append(rect(56, 8, 16, 10, 4, "none", sw=4))
    p.append(path_fill(body, ro))                                     # corpo em gota
    p.append(path_fill("M 40 96 C 46 108 56 112 64 112 C 72 112 82 108 88 96 L 64 104 Z", ro_s))
    p.append(light_line(44, 62, 52, 56, ro_l, sw=6))
    p.append(path(body, "none"))
    p.append(ell(64, 84, 10, 13, "none", sw=4))                      # boca oval
    p.append(circ_fill(64, 84, 6, OUTLINE))
    p.append(strings_vertical((59, 62, 66, 69), 16, 108))
    p.append(line(50, 98, 78, 98, OUTLINE, sw=4))                    # cavalete
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- lute
def lute():
    o, o_s, o_l = FAM["laranja"]
    body = ("M 64 44 C 42 44 34 68 36 86 C 38 104 50 114 64 114 "
            "C 78 114 90 104 92 86 C 94 68 86 44 64 44 Z")
    p = []
    p.append(rect_fill(60, 16, 8, 30, 4, o_s))                       # braço
    p.append(rect(60, 16, 8, 30, 4, "none", sw=4))
    p.append(polygon("58,20 70,20 82,8 88,12 74,24", o_s, sw=4))      # cravelhal dobrado
    p.append(path_fill(body, o))                                      # corpo em pera
    p.append(path_fill("M 38 98 C 44 108 54 114 64 114 C 74 114 84 108 90 98 L 64 106 Z", o_s))
    p.append(light_line(44, 60, 52, 54, o_l, sw=6))
    p.append(path(body, "none"))
    p.append(circ(64, 82, 9, "none", sw=4, stroke=OUTLINE))          # roseta
    p.append(circ_fill(64, 82, 3, OUTLINE))
    p.append(strings_vertical((58, 61, 64, 67, 70), 18, 110))
    for y in (22, 28, 34):
        p.append(line(60, y, 68, y, OUTLINE, sw=4))                   # trastes
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- sitar
def sitar():
    ro, ro_s, ro_l = FAM["roxo"]
    p = []
    p.append(double_line(26, 102, 96, 34, ro, w=10, ow=20))           # braço longo
    p.append(circ_fill(32, 94, 22, ro))                               # cabaça grande
    p.append(shadow_cap_circle(32, 94, 22, 104, ro_s))
    p.append(light_line(20, 82, 28, 76, ro_l, sw=6))
    p.append(circ(32, 94, 22, "none"))
    p.append(circ_fill(88, 42, 14, ro))                               # cabaça pequena
    p.append(circ(88, 42, 14, "none"))
    p.append(line(38, 92, 48, 82, OUTLINE, sw=4))                     # trastes
    p.append(line(52, 80, 62, 70, OUTLINE, sw=4))
    p.append(line(66, 68, 76, 58, OUTLINE, sw=4))
    p.append(line(26, 108, 38, 96, OUTLINE, sw=4))                    # cordas
    p.append(line(32, 112, 44, 100, OUTLINE, sw=4))
    p.append(circ_fill(96, 34, 4, OUTLINE))                           # cravelhas
    p.append(circ_fill(100, 40, 4, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- koto
def koto():
    v, v_s, v_l = FAM["vermelho"]
    body = ("M 12 48 Q 64 36 116 48 L 116 76 Q 64 64 12 76 Z")
    p = []
    p.append(path_fill(body, v))                                      # corpo longo curvo
    p.append(path_fill("M 12 70 Q 64 60 116 70 L 116 76 Q 64 64 12 76 Z", v_s))
    p.append(light_line(22, 44, 38, 41, v_l, sw=6))
    p.append(path(body, "none"))
    p.append(strings_horizontal((52, 59, 66, 73), 18, 110))
    for x in (40, 64, 88):                                            # cavaletes móveis
        p.append(rect_fill(x - 5, 46, 10, 12, 2, WHITE))
        p.append(rect(x - 5, 46, 10, 12, 2, "none", sw=4))
    p.append(spark(112, 20, 6))
    return "".join(p)

# ---------------------------------------------------------------- shamisen
def shamisen():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(rect_fill(59, 10, 10, 56, 4, b_s))                      # braço longo
    p.append(rect(59, 10, 10, 56, 4, "none", sw=4))
    p.append(rect_fill(50, 14, 9, 5, 2, b_s))                        # cravelhas
    p.append(rect_fill(69, 14, 9, 5, 2, b_s))
    p.append(rect_fill(50, 26, 9, 5, 2, b_s))
    p.append(rect_fill(40, 66, 48, 44, 6, b))                        # corpo quadrado
    p.append(rect_fill(40, 96, 48, 14, 6, b_s))
    p.append(light_line(46, 72, 56, 72, b_l, sw=6))
    p.append(rect(40, 66, 48, 44, 6, "none"))
    p.append(rect_fill(46, 72, 36, 32, 4, WHITE))                    # pele
    p.append(rect(46, 72, 36, 32, 4, "none", sw=4))
    p.append(strings_vertical((60, 64, 68), 12, 104))
    p.append(polygon("84,86 96,96 86,106 78,96", FAM["amarelo"][0], sw=4))  # plectro
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- erhu
def erhu():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(double_line(64, 10, 64, 92, c, w=7, ow=16))             # braço
    p.append(line(52, 18, 76, 18, OUTLINE, sw=4))                    # cravelhas
    p.append(line(52, 28, 76, 28, OUTLINE, sw=4))
    p.append(rect_fill(48, 84, 32, 26, 6, c))                        # caixa ressonante
    p.append(rect_fill(48, 98, 32, 12, 6, c_s))
    p.append(light_line(52, 90, 60, 90, c_l, sw=5))
    p.append(rect(48, 84, 32, 26, 6, "none"))
    p.append(rect_fill(52, 88, 24, 18, 4, NEUTRAL_LIGHT))            # pele de cobra
    p.append(rect(52, 88, 24, 18, 4, "none", sw=4))
    p.append(line(61, 12, 61, 92, OUTLINE, sw=4))                    # cordas
    p.append(line(67, 12, 67, 92, OUTLINE, sw=4))
    p.append(double_line(28, 96, 104, 44, FAM["laranja"][0], w=6, ow=12))  # arco
    p.append(line(32, 100, 100, 52, OUTLINE, sw=4))                  # crina do arco
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- balalaika
def balalaika():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(60, 14, 8, 32, 4, g_s))                       # braço
    p.append(rect(60, 14, 8, 32, 4, "none", sw=4))
    p.append(rect_fill(56, 8, 16, 10, 4, g_s))                       # mão
    p.append(rect(56, 8, 16, 10, 4, "none", sw=4))
    p.append(polygon("64,44 34,112 94,112", g))                      # corpo triangular
    p.append(polygon("52,92 76,92 88,112 40,112", g_s))
    p.append(light_line(52, 60, 58, 68, g_l, sw=6))
    p.append(polygon("64,44 34,112 94,112", "none"))
    p.append(circ(64, 82, 8, "none", sw=4, stroke=FAM["amarelo"][0]))  # boca
    p.append(circ_fill(64, 82, 5, OUTLINE))
    p.append(strings_vertical((60, 64, 68), 16, 108))
    p.append(line(48, 100, 80, 100, OUTLINE, sw=4))                  # cavalete
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- bouzouki
def bouzouki():
    a, a_s, a_l = FAM["amarelo"]
    body = ("M 64 58 C 46 58 38 76 40 92 C 42 106 52 114 64 114 "
            "C 76 114 86 106 88 92 C 90 76 82 58 64 58 Z")
    p = []
    p.append(rect_fill(60, 12, 8, 48, 4, a_s))                       # braço longo
    p.append(rect(60, 12, 8, 48, 4, "none", sw=4))
    p.append(rect_fill(55, 8, 18, 10, 4, a_s))                       # mão
    p.append(rect(55, 8, 18, 10, 4, "none", sw=4))
    p.append(path_fill(body, a))                                      # corpo em gota
    p.append(path_fill("M 42 98 C 48 108 56 114 64 114 C 72 114 80 108 86 98 L 64 106 Z", a_s))
    p.append(light_line(46, 72, 54, 66, a_l, sw=6))
    p.append(path(body, "none"))
    p.append(ell(64, 90, 9, 12, "none", sw=4))                       # boca oval
    p.append(circ_fill(64, 90, 5, OUTLINE))
    p.append(strings_vertical((59, 62, 66, 69), 16, 110))
    for y in (24, 32, 40, 48):
        p.append(line(60, y, 68, y, OUTLINE, sw=4))                   # trastes
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- dulcimer
def dulcimer():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(32, 20, 48, 44, FAM["amarelo"][0], w=5, ow=11))  # martelos
    p.append(double_line(96, 20, 80, 44, FAM["amarelo"][0], w=5, ow=11))
    p.append(polygon("16,44 112,44 96,108 32,108", o))                   # corpo trapezoidal
    p.append(polygon("32,92 96,92 96,108 32,108", o_s))
    p.append(light_line(26, 54, 40, 54, o_l, sw=6))
    p.append(polygon("16,44 112,44 96,108 32,108", "none"))
    p.append(strings_horizontal((58, 68, 78, 88), 26, 102))
    p.append(circ_fill(46, 62, 4, OUTLINE))                             # bocas
    p.append(circ_fill(82, 62, 4, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- zither
def zither():
    ro, ro_s, ro_l = FAM["roxo"]
    p = []
    p.append(rect_fill(12, 36, 104, 64, 8, ro))                          # prancha
    p.append(rect_fill(12, 88, 104, 12, 8, ro_s))
    p.append(light_line(20, 44, 36, 44, ro_l, sw=6))
    p.append(rect(12, 36, 104, 64, 8, "none"))
    p.append(rect_fill(12, 36, 104, 10, 8, ro_s))                        # cravelhas
    p.append(strings_horizontal((56, 63, 70, 77, 84, 91), 18, 110))
    p.append(circ(64, 72, 10, "none", sw=4, stroke=FAM["amarelo"][0]))  # boca
    p.append(circ_fill(64, 72, 6, OUTLINE))
    for x in (24, 42, 60, 78, 96):
        p.append(circ_fill(x, 41, 3, OUTLINE))                          # pinos
    p.append(spark(112, 18, 6))
    return "".join(p)

# ---------------------------------------------------------------- harpsichord
def harpsichord():
    b, b_s, b_l = FAM["azul"]
    body = "M 16 44 L 108 44 Q 116 44 112 56 L 92 92 L 28 92 Z"
    p = []
    p.append(polygon("20,44 52,18 108,44", b_s, sw=4))                   # tampa aberta
    p.append(path_fill(body, b))                                         # corpo em asa
    p.append(path_fill("M 28 80 L 92 80 L 92 92 L 28 92 Z", b_s))
    p.append(light_line(24, 52, 40, 52, b_l, sw=6))
    p.append(path(body, "none"))
    p.append(rect_fill(24, 72, 64, 14, 3, WHITE))                       # teclas
    p.append(rect(24, 72, 64, 14, 3, "none", sw=4))
    for x in (36, 48, 60, 72):
        p.append(line(x, 72, x, 86, OUTLINE, sw=4))
    for x in (42, 66):
        p.append(rect_fill(x, 72, 6, 8, 2, OUTLINE))
    for x in (28, 64, 92):                                               # pernas
        p.append(line(x, 92, x, 112, OUTLINE, sw=6))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- organ
def organ():
    ro, ro_s, ro_l = FAM["roxo"]
    pipes = [(24, 24), (40, 16), (56, 28), (72, 16), (88, 24)]
    p = []
    for x, top in pipes:
        p.append(rect_fill(x, top, 12, 88 - top, 4, ro))                # tubos
        p.append(rect_fill(x, 76, 12, 12, 4, ro_s))
        p.append(rect(x, top, 12, 88 - top, 4, "none", sw=4))
        p.append(rect_fill(x + 3, 60, 6, 8, 2, OUTLINE))                # boca do tubo
    p.append(light_line(28, 24, 38, 24, ro_l, sw=5))
    p.append(rect_fill(24, 88, 76, 16, 4, WHITE))                       # teclas
    p.append(rect(24, 88, 76, 16, 4, "none", sw=4))
    for x in (36, 48, 60, 72, 84):
        p.append(line(x, 88, x, 96, OUTLINE, sw=4))
    p.append(rect_fill(20, 104, 88, 10, 4, ro_s))                       # base
    p.append(rect(20, 104, 88, 10, 4, "none", sw=4))
    p.append(spark(14, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- concertina
def concertina():
    v, v_s, v_l = FAM["vermelho"]
    left = "12,64 28,36 52,36 64,64 52,92 28,92"
    right = "64,64 76,36 100,36 116,64 100,92 76,92"
    p = []
    p.append(polygon(left, v))                                           # caixa esquerda
    p.append(polygon("28,80 52,80 52,92 28,92", v_s))
    p.append(light_line(20, 46, 32, 46, v_l, sw=5))
    p.append(polygon(left, "none"))
    p.append(polygon(right, v))                                          # caixa direita
    p.append(polygon("76,80 100,80 100,92 76,92", v_s))
    p.append(light_line(84, 46, 94, 46, v_l, sw=5))
    p.append(polygon(right, "none"))
    p.append(polyline("52,44 64,52 52,60 64,68 52,76 64,84", OUTLINE, 4))  # fole
    for y in (52, 64, 76):
        p.append(circ_fill(26, y, 3, WHITE))                            # botões
        p.append(circ_fill(102, y, 3, WHITE))
    p.append(line(28, 36, 28, 28, OUTLINE, sw=4))                       # alças
    p.append(line(100, 36, 100, 28, OUTLINE, sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- harmonium
def harmonium():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(40, 40, 10, 12, 4, g_s))                         # alças do fole
    p.append(rect(40, 40, 10, 12, 4, "none", sw=4))
    p.append(rect_fill(78, 40, 10, 12, 4, g_s))
    p.append(rect(78, 40, 10, 12, 4, "none", sw=4))
    p.append(rect_fill(16, 52, 96, 48, 8, g))                           # caixa
    p.append(rect_fill(16, 52, 96, 14, 8, g_s))                         # fole
    p.append(polyline("16,59 30,62 44,59 58,62 72,59 86,62 100,59 112,62", OUTLINE, 4))
    p.append(light_line(24, 70, 36, 70, g_l, sw=5))
    p.append(rect(16, 52, 96, 48, 8, "none"))
    p.append(rect_fill(24, 70, 80, 18, 4, WHITE))                       # teclas
    p.append(rect(24, 70, 80, 18, 4, "none", sw=4))
    for x in (38, 52, 66, 80, 94):
        p.append(line(x, 70, x, 79, OUTLINE, sw=4))
    p.append(circ_fill(32, 94, 3, OUTLINE))                             # registros
    p.append(circ_fill(64, 94, 3, OUTLINE))
    p.append(circ_fill(96, 94, 3, OUTLINE))
    p.append(spark(112, 18, 6))
    return "".join(p)

# ---------------------------------------------------------------- melodica
def melodica():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(double_path("M 100 70 Q 116 70 116 52 Q 116 40 108 36", c, w=8, ow=16))  # bocal curvo
    p.append(rect_fill(102, 28, 12, 10, 4, c_s))                        # boquilha
    p.append(rect(102, 28, 12, 10, 4, "none", sw=4))
    p.append(rect_fill(16, 56, 84, 28, 8, c))                           # teclado
    p.append(rect_fill(16, 72, 84, 12, 8, c_s))
    p.append(light_line(24, 62, 38, 62, c_l, sw=6))
    p.append(rect(16, 56, 84, 28, 8, "none"))
    p.append(rect_fill(22, 62, 72, 16, 3, WHITE))                       # teclas
    p.append(rect(22, 62, 72, 16, 3, "none", sw=4))
    for x in (34, 46, 58, 70, 82):
        p.append(line(x, 62, x, 70, OUTLINE, sw=4))
    for x in (40, 64):
        p.append(rect_fill(x, 62, 6, 8, 2, OUTLINE))
    p.append(spark(16, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- harmonica
def harmonica():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(12, 48, 104, 34, 10, a))                          # corpo
    p.append(rect_fill(12, 68, 104, 14, 10, a_s))
    p.append(light_line(20, 55, 36, 55, a_l, sw=6))
    p.append(rect(12, 48, 104, 34, 10, "none"))
    for x in (24, 40, 56, 72, 88, 104):                                  # furos
        p.append(rect_fill(x - 4, 54, 8, 10, 2, OUTLINE))
    p.append(line(12, 66, 116, 66, OUTLINE, sw=4))                      # boca
    p.append(spark(16, 20, 6))
    return "".join(p)

# ---------------------------------------------------------------- ocarina
def ocarina():
    b, b_s, b_l = FAM["azul"]
    body = ("M 64 24 C 88 24 104 46 104 68 C 104 94 86 112 64 112 "
            "C 42 112 24 94 24 68 C 24 46 40 24 64 24 Z")
    p = []
    p.append(rect_fill(56, 12, 16, 16, 5, b_s))                         # bocal
    p.append(rect(56, 12, 16, 16, 5, "none", sw=4))
    p.append(path_fill(body, b))                                         # corpo em ovo
    p.append(path_fill("M 30 92 C 38 104 50 112 64 112 C 78 112 90 104 98 92 L 64 102 Z", b_s))
    p.append(light_line(36, 40, 48, 34, b_l, sw=6))
    p.append(path(body, "none"))
    for cx, cy in ((56, 60), (72, 60), (56, 80), (72, 80)):             # furos
        p.append(circ_fill(cx, cy, 4, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- pan-flute
def pan_flute():
    g, g_s, g_l = FAM["verde"]
    tops = [20, 28, 36, 44, 52, 60]
    p = []
    for i, top in enumerate(tops):
        x = 14 + i * 17
        p.append(rect_fill(x, top, 15, 108 - top, 5, g if i % 2 == 0 else g_s))
        p.append(rect(x, top, 15, 108 - top, 5, "none", sw=4))
        p.append(ell_fill(x + 7, top + 5, 5, 3, WHITE))                 # abertura
    p.append(light_line(20, 26, 30, 26, g_l, sw=5))
    p.append(line(14, 108, 114, 108, OUTLINE, sw=4))                    # base
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- didgeridoo
def didgeridoo():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_path("M 18 102 L 96 36", o, w=16, ow=26))            # tubo longo
    p.append(circ_fill(102, 30, 12, o))                                 # campânula
    p.append(circ(102, 30, 12, "none"))
    p.append(circ_fill(102, 30, 5, OUTLINE))
    p.append(circ_fill(16, 104, 6, o_s))                                # bocal
    p.append(circ_fill(44, 80, 4, WHITE))                               # pintura
    p.append(circ_fill(62, 64, 4, WHITE))
    p.append(circ_fill(80, 48, 4, WHITE))
    p.append(spark(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- alphorn
def alphorn():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(14, 104, 100, 34, a, w=10, ow=20))             # tubo longíssimo
    p.append(polygon("96,26 116,14 116,54 96,42", a))                    # campânula
    p.append(line(116, 14, 116, 54, OUTLINE, sw=6))
    p.append(circ_fill(14, 104, 5, a_s))                                # bocal
    p.append(line(60, 67, 60, 112, OUTLINE, sw=5))                      # suporte
    p.append(line(48, 112, 72, 112, OUTLINE, sw=5))
    p.append(spark(18, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- bugle
def bugle():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 34 76 A 22 22 0 1 1 78 76 A 22 22 0 1 1 34 76", a, w=10, ow=20))  # volta enrolada
    p.append(double_line(34, 76, 18, 76, a, w=8, ow=16))                # tubo do bocal
    p.append(rect_fill(10, 72, 10, 8, 3, a_s))                           # bocal
    p.append(polygon("78,64 108,52 108,92 78,88", a))                    # campânula
    p.append(line(108, 52, 108, 92, OUTLINE, sw=6))
    p.append(light_line(44, 58, 54, 52, a_l, sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- cornet
def cornet():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_path("M 20 72 L 84 72", o, w=10, ow=20))             # tubo
    p.append(polygon("84,58 114,44 114,100 84,86", o))                   # campânula
    p.append(line(114, 44, 114, 100, OUTLINE, sw=6))
    for x in (40, 54, 68):                                               # pistões
        p.append(rect_fill(x, 48, 10, 18, 3, o_s))
        p.append(rect(x, 48, 10, 18, 3, "none", sw=4))
        p.append(circ_fill(x + 5, 46, 3, OUTLINE))
    p.append(double_path("M 28 72 Q 28 96 52 96 Q 76 96 76 76", o, w=8, ow=16))  # volta
    p.append(rect_fill(12, 68, 10, 8, 3, o_s))                           # bocal
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- trombone
def trombone():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(16, 52, 100, 52, a, w=8, ow=18))               # tubo superior
    p.append(double_line(16, 68, 100, 68, a, w=8, ow=18))               # vara deslizante
    p.append(double_path("M 16 52 A 8 8 0 0 0 16 68", a, w=8, ow=16))    # curva em U
    p.append(polygon("100,40 114,30 114,74 100,64", a))                  # campânula
    p.append(line(114, 30, 114, 74, OUTLINE, sw=6))
    p.append(line(40, 52, 40, 68, OUTLINE, sw=4))                       # travessas
    p.append(line(72, 52, 72, 68, OUTLINE, sw=4))
    p.append(light_line(28, 48, 44, 48, a_l, sw=5))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- tuba
def tuba():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(64, 44, 64, 50, a, w=10, ow=20))               # tubo da campânula
    p.append(polygon("42,16 86,16 78,44 50,44", a))                      # campânula
    p.append(ell(64, 16, 22, 7, a))
    p.append(ell_fill(64, 16, 14, 4, WHITE))
    p.append(double_path("M 33 78 A 31 31 0 1 1 95 78 A 31 31 0 1 1 33 78", a, w=12, ow=22))  # corpo enrolado
    for x in (50, 60, 70):                                               # válvulas
        p.append(rect_fill(x, 48, 8, 14, 3, a_s))
        p.append(rect(x, 48, 8, 14, 3, "none", sw=4))
        p.append(circ_fill(x + 4, 46, 3, OUTLINE))
    p.append(light_line(40, 62, 50, 56, a_l, sw=5))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- euphonium
def euphonium():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(polygon("44,20 84,20 78,40 50,40", o))                      # campânula
    p.append(ell(64, 20, 20, 6, o))
    p.append(ell_fill(64, 20, 13, 3, WHITE))
    p.append(rect_fill(32, 40, 64, 56, 10, o))                          # corpo
    p.append(rect_fill(32, 84, 64, 12, 10, o_s))
    p.append(light_line(38, 48, 48, 48, o_l, sw=6))
    p.append(rect(32, 40, 64, 56, 10, "none"))
    for x in (44, 56, 68):                                               # válvulas
        p.append(rect_fill(x, 48, 8, 18, 3, o_s))
        p.append(rect(x, 48, 8, 18, 3, "none", sw=4))
        p.append(circ_fill(x + 4, 46, 3, OUTLINE))
    p.append(double_path("M 32 96 Q 64 110 96 96", o, w=8, ow=16))      # curva inferior
    p.append(line(44, 100, 40, 112, OUTLINE, sw=5))                     # pés
    p.append(line(84, 100, 88, 112, OUTLINE, sw=5))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- french-horn
def french_horn():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(28, 66, 14, 66, a, w=7, ow=14))                # bocal
    p.append(double_path("M 28 66 A 30 30 0 1 1 88 66 A 30 30 0 1 1 28 66", a, w=10, ow=20))  # volta circular
    p.append(polygon("86,54 112,42 112,90 86,78", a))                    # campânula
    p.append(line(112, 42, 112, 90, OUTLINE, sw=6))
    for x in (44, 56, 68):                                               # válvulas
        p.append(rect_fill(x, 30, 8, 14, 3, a_s))
        p.append(rect(x, 30, 8, 14, 3, "none", sw=4))
        p.append(circ_fill(x + 4, 28, 3, OUTLINE))
    p.append(light_line(36, 48, 46, 42, a_l, sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- clarinet
def clarinet():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(rect_fill(58, 8, 12, 10, 4, c_s))                          # boquilha
    p.append(rect(58, 8, 12, 10, 4, "none", sw=4))
    p.append(rect_fill(56, 16, 16, 82, 7, NEUTRAL_DARK))                # corpo
    p.append(rect_fill(56, 84, 16, 14, 7, "#1B2433"))
    p.append(light_line(60, 24, 68, 24, NEUTRAL_MID, sw=5))
    p.append(rect(56, 16, 16, 82, 7, "none"))
    p.append(polygon("56,98 72,98 80,112 48,112", NEUTRAL_DARK))         # campânula
    for y in (30, 44, 58, 72, 86):                                       # chaves
        p.append(circ(64, y, 7, "none", sw=4, stroke=c))
        p.append(circ_fill(64, y, 3, c))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- oboe
def oboe():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(61, 8, 6, 10, 3, FAM["amarelo"][0]))              # palheta
    p.append(rect(61, 8, 6, 10, 3, "none", sw=4))
    p.append(polygon("58,14 70,14 76,96 52,96", NEUTRAL_DARK))           # corpo cônico
    p.append(light_line(60, 24, 66, 24, NEUTRAL_MID, sw=5))
    p.append(polygon("58,14 70,14 76,96 52,96", "none"))
    p.append(polygon("52,96 76,96 80,108 48,108", NEUTRAL_DARK))         # campânula
    for y in (32, 48, 64, 80):                                           # chaves
        p.append(circ(64, y, 6, "none", sw=4, stroke=g))
        p.append(circ_fill(64, y, 3, g))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- bassoon
def bassoon():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(double_path("M 50 16 Q 50 8 58 8", v, w=6, ow=12))          # bocal curvo
    p.append(rect_fill(44, 16, 12, 96, 6, v))                           # tubo longo
    p.append(rect_fill(44, 96, 12, 16, 6, v_s))
    p.append(rect(44, 16, 12, 96, 6, "none"))
    p.append(rect_fill(68, 40, 12, 68, 6, v))                           # tubo curto
    p.append(rect(68, 40, 12, 68, 6, "none"))
    p.append(rect_fill(44, 100, 36, 12, 6, v))                          # junta em U
    p.append(rect(44, 100, 36, 12, 6, "none", sw=4))
    p.append(polygon("66,40 82,40 86,26 62,26", v))                      # campânula
    p.append(light_line(47, 24, 53, 24, v_l, sw=5))
    for y in (36, 56, 76):                                               # chaves
        p.append(circ_fill(50, y, 3, FAM["amarelo"][0]))
        p.append(circ_fill(74, y + 8, 3, FAM["amarelo"][0]))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- english-horn
def english_horn():
    ro, ro_s, ro_l = FAM["roxo"]
    p = []
    p.append(rect_fill(61, 8, 6, 10, 3, FAM["amarelo"][0]))              # palheta
    p.append(rect(61, 8, 6, 10, 3, "none", sw=4))
    p.append(polygon("58,14 70,14 74,92 54,92", NEUTRAL_DARK))           # corpo cônico
    p.append(light_line(60, 24, 66, 24, NEUTRAL_MID, sw=5))
    p.append(polygon("58,14 70,14 74,92 54,92", "none"))
    p.append(circ_fill(64, 100, 12, NEUTRAL_DARK))                      # sino bulboso
    p.append(circ(64, 100, 12, "none"))
    p.append(circ_fill(64, 100, 5, ro))
    for y in (32, 48, 64, 80):                                           # chaves
        p.append(circ(64, y, 6, "none", sw=4, stroke=ro))
        p.append(circ_fill(64, y, 3, ro))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- piccolo
def piccolo():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(double_path("M 16 64 L 112 64", c, w=9, ow=19))             # tubo fino
    p.append(rect_fill(104, 58, 8, 12, 3, c_s))                         # tampa
    p.append(circ_fill(22, 64, 4, OUTLINE))                             # embocadura
    for x in (38, 54, 70, 86):                                           # furos
        p.append(circ_fill(x, 64, 3, OUTLINE))
    p.append(light_line(28, 60, 44, 60, c_l, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- recorder
def recorder():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(58, 8, 12, 8, 3, o_s))                           # bocal
    p.append(rect(58, 8, 12, 8, 3, "none", sw=4))
    p.append(polygon("58,12 70,12 76,108 52,108", o))                    # corpo cônico
    p.append(polygon("52,96 76,96 76,108 52,108", o_s))
    p.append(light_line(60, 22, 66, 22, o_l, sw=5))
    p.append(polygon("58,12 70,12 76,108 52,108", "none"))
    p.append(rect_fill(60, 16, 8, 6, 2, OUTLINE))                       # janela
    for y in (34, 46, 58, 70, 82):                                       # furos
        p.append(circ_fill(64, y, 3, OUTLINE))
    p.append(circ_fill(60, 94, 3, OUTLINE))                             # furo duplo
    p.append(circ_fill(68, 94, 3, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- tin-whistle
def tin_whistle():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(rect_fill(56, 8, 16, 12, 4, c_s))                          # bocal
    p.append(rect(56, 8, 16, 12, 4, "none", sw=4))
    p.append(rect_fill(58, 16, 12, 94, 6, c))                           # tubo fino
    p.append(rect_fill(58, 96, 12, 14, 6, c_s))
    p.append(light_line(61, 24, 67, 24, c_l, sw=5))
    p.append(rect(58, 16, 12, 94, 6, "none"))
    for y in (30, 42, 54, 66, 78, 90):                                  # furos
        p.append(circ_fill(64, y, 3, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- bagpipes
def bagpipes():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(double_line(40, 56, 32, 20, g, w=7, ow=14))                # bordões
    p.append(double_line(56, 52, 56, 14, g, w=7, ow=14))
    p.append(double_line(72, 56, 80, 20, g, w=7, ow=14))
    p.append(circ_fill(32, 20, 5, g_s))
    p.append(circ_fill(56, 14, 5, g_s))
    p.append(circ_fill(80, 20, 5, g_s))
    p.append(double_line(76, 58, 96, 40, g, w=6, ow=12))                # tubo de sopro
    p.append(ell_fill(56, 74, 30, 24, g))                               # bolsa
    p.append(ell_fill(56, 86, 20, 10, g_s))
    p.append(light_line(36, 60, 48, 54, g_l, sw=6))
    p.append(ell(56, 74, 30, 24, "none"))
    p.append(line(36, 66, 76, 66, OUTLINE, sw=4))                       # xadrez
    p.append(line(56, 52, 56, 96, OUTLINE, sw=4))
    p.append(double_line(48, 92, 40, 116, NEUTRAL_DARK, w=6, ow=12))    # ponteiro
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- drum-kit
def drum_kit():
    v, v_s, v_l = FAM["vermelho"]
    a = FAM["amarelo"][0]
    p = []
    p.append(double_line(60, 20, 74, 44, FAM["laranja"][0], w=5, ow=11))  # baquetas
    p.append(double_line(96, 20, 84, 44, FAM["laranja"][0], w=5, ow=11))
    p.append(ell(88, 40, 20, 6, a))                                     # prato
    p.append(ell_fill(88, 40, 8, 3, a))
    p.append(line(88, 46, 88, 66, OUTLINE, sw=5))                       # suporte do prato
    p.append(ell(20, 44, 11, 5, a))                                     # chimbal
    p.append(line(20, 49, 20, 86, OUTLINE, sw=5))
    p.append(rect_fill(28, 48, 26, 14, 5, v))                           # tom
    p.append(rect(28, 48, 26, 14, 5, "none", sw=4))
    p.append(rect_fill(78, 66, 34, 16, 5, v))                           # caixa
    p.append(rect_fill(78, 66, 34, 6, 5, WHITE))
    p.append(rect(78, 66, 34, 16, 5, "none", sw=4))
    p.append(circ_fill(48, 88, 24, v))                                  # bumbo
    p.append(shadow_cap_circle(48, 88, 24, 100, v_s))
    p.append(light_line(32, 74, 42, 68, v_l, sw=6))
    p.append(circ(48, 88, 24, "none"))
    p.append(circ_fill(48, 88, 17, WHITE))                              # pele
    p.append(circ(48, 88, 17, "none", sw=4))
    p.append(circ_fill(48, 88, 4, OUTLINE))
    p.append(line(28, 110, 24, 114, OUTLINE, sw=5))                     # pés
    p.append(line(68, 110, 72, 114, OUTLINE, sw=5))
    p.append(spark(112, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- snare-drum
def snare_drum():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(double_line(34, 16, 56, 40, FAM["laranja"][0], w=6, ow=12))  # baquetas
    p.append(double_line(94, 16, 72, 40, FAM["laranja"][0], w=6, ow=12))
    p.append(path_fill("M 24 48 L 104 48 L 104 88 A 8 8 0 0 1 96 96 L 32 96 A 8 8 0 0 1 24 88 Z", v))
    p.append(rect_fill(24, 84, 80, 12, 7, v_s))
    p.append(light_line(32, 58, 48, 58, v_l, sw=6))
    p.append(path("M 24 48 L 104 48 L 104 88 A 8 8 0 0 1 96 96 L 32 96 A 8 8 0 0 1 24 88 Z", "none"))
    p.append(polyline("24,68 36,76 48,68 60,76 72,68 84,76 96,68", OUTLINE, 4))  # esteiras
    p.append(ell_fill(64, 48, 40, 12, WHITE))                           # pele
    p.append(ell(64, 48, 40, 12, "none"))
    p.append(line(40, 96, 32, 114, OUTLINE, sw=5))                      # suporte
    p.append(line(64, 96, 64, 114, OUTLINE, sw=5))
    p.append(line(88, 96, 96, 114, OUTLINE, sw=5))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- bass-drum
def bass_drum():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(24, 20, 48, 48, FAM["amarelo"][0], w=6, ow=12))  # macetas
    p.append(circ_fill(24, 20, 5, FAM["amarelo"][0]))
    p.append(double_line(104, 20, 80, 48, FAM["amarelo"][0], w=6, ow=12))
    p.append(circ_fill(104, 20, 5, FAM["amarelo"][0]))
    p.append(circ_fill(64, 66, 40, o))                                  # tambor grande
    p.append(shadow_cap_circle(64, 66, 40, 92, o_s))
    p.append(light_line(36, 44, 50, 36, o_l, sw=7))
    p.append(circ(64, 66, 40, "none"))
    p.append(circ_fill(64, 66, 32, WHITE))                              # pele
    p.append(circ(64, 66, 32, "none", sw=4))
    p.append(circ_fill(64, 66, 6, OUTLINE))
    p.append(line(40, 102, 34, 116, OUTLINE, sw=6))                     # pernas
    p.append(line(88, 102, 94, 116, OUTLINE, sw=6))
    p.append(spark(64, 14, 5))
    return "".join(p)

# ---------------------------------------------------------------- tom-tom
def tom_tom():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(double_line(90, 14, 72, 40, FAM["laranja"][0], w=6, ow=12))  # baqueta
    p.append(path_fill("M 28 44 L 100 44 L 100 84 A 8 8 0 0 1 92 92 L 36 92 A 8 8 0 0 1 28 84 Z", b))
    p.append(rect_fill(28, 80, 72, 12, 7, b_s))
    p.append(light_line(36, 54, 50, 54, b_l, sw=6))
    p.append(path("M 28 44 L 100 44 L 100 84 A 8 8 0 0 1 92 92 L 36 92 A 8 8 0 0 1 28 84 Z", "none"))
    p.append(polyline("28,64 40,72 52,64 64,72 76,64 88,72 100,64", OUTLINE, 4))
    p.append(ell_fill(64, 44, 36, 11, WHITE))                           # pele
    p.append(ell(64, 44, 36, 11, "none"))
    p.append(line(36, 92, 30, 112, OUTLINE, sw=5))                      # pernas
    p.append(line(64, 92, 64, 112, OUTLINE, sw=5))
    p.append(line(92, 92, 98, 112, OUTLINE, sw=5))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- cymbals
def cymbals():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(30, 44, 26, 36, OUTLINE, sw=4))                       # impacto
    p.append(line(98, 44, 102, 36, OUTLINE, sw=4))
    p.append(ell_fill(46, 64, 34, 12, a))                               # prato esquerdo
    p.append(ell_fill(46, 72, 22, 6, a_s))
    p.append(light_line(26, 58, 38, 54, a_l, sw=5))
    p.append(ell(46, 64, 34, 12, "none"))
    p.append(ell_fill(82, 64, 34, 12, a))                               # prato direito
    p.append(ell_fill(82, 72, 22, 6, a_s))
    p.append(ell(82, 64, 34, 12, "none"))
    p.append(circ_fill(46, 60, 6, a_s))                                 # cúpulas
    p.append(circ_fill(82, 60, 6, a_s))
    p.append(line(46, 76, 38, 96, OUTLINE, sw=4))                       # alças
    p.append(line(82, 76, 90, 96, OUTLINE, sw=4))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- hi-hat
def hi_hat():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(ell_fill(64, 40, 34, 9, a))                                # prato superior
    p.append(ell_fill(64, 45, 20, 5, a_s))
    p.append(light_line(38, 36, 50, 33, a_l, sw=5))
    p.append(ell(64, 40, 34, 9, "none"))
    p.append(circ_fill(64, 34, 5, a_s))
    p.append(ell_fill(64, 54, 34, 9, a))                                # prato inferior
    p.append(ell(64, 54, 34, 9, "none"))
    p.append(line(64, 58, 64, 112, OUTLINE, sw=6))                      # suporte
    p.append(line(44, 112, 84, 112, OUTLINE, sw=6))                     # base
    p.append(rect_fill(56, 100, 16, 8, 3, a_s))                         # pedal
    p.append(rect(56, 100, 16, 8, 3, "none", sw=4))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- tambourine
def tambourine():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(circ_fill(64, 64, 44, g))                                   # aro
    p.append(shadow_cap_circle(64, 64, 44, 88, g_s))
    p.append(light_line(34, 40, 48, 32, g_l, sw=7))
    p.append(circ(64, 64, 44, "none"))
    p.append(circ_fill(64, 64, 33, WHITE))                              # pele
    p.append(circ(64, 64, 33, "none", sw=4))
    for cx, cy in ((64, 20), (102, 42), (102, 86), (64, 108), (26, 86), (26, 42)):
        p.append(circ_fill(cx, cy, 5, FAM["ciano"][0]))                  # soalhas
        p.append(circ(cx, cy, 5, "none", sw=4))
    p.append(spark(112, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- maracas
def maracas():
    ro, ro_s, ro_l = FAM["rosa"]
    p = []
    p.append(double_line(56, 58, 78, 102, FAM["laranja"][0], w=7, ow=13))  # cabos
    p.append(double_line(72, 58, 50, 102, FAM["laranja"][0], w=7, ow=13))
    p.append(circ_fill(42, 42, 22, ro))                                 # cabeça esquerda
    p.append(shadow_cap_circle(42, 42, 22, 54, ro_s))
    p.append(light_line(30, 32, 38, 28, ro_l, sw=5))
    p.append(circ(42, 42, 22, "none"))
    p.append(circ_fill(86, 42, 22, ro))                                 # cabeça direita
    p.append(shadow_cap_circle(86, 42, 22, 54, ro_s))
    p.append(light_line(74, 32, 82, 28, ro_l, sw=5))
    p.append(circ(86, 42, 22, "none"))
    p.append(line(28, 34, 56, 50, WHITE, sw=4))                         # faixas
    p.append(line(72, 34, 100, 50, WHITE, sw=4))
    p.append(spark(64, 14, 5))
    return "".join(p)

# ---------------------------------------------------------------- castanets
def castanets():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(circ(42, 20, 6, "none", sw=4, stroke=OUTLINE))             # cordões
    p.append(circ(94, 20, 6, "none", sw=4, stroke=OUTLINE))
    p.append(path_fill("M 18 54 A 24 24 0 0 1 66 54 Z", v))               # concha sup. esq.
    p.append(light_line(28, 40, 38, 36, v_l, sw=5))
    p.append(path("M 18 54 A 24 24 0 0 1 66 54 Z", "none"))
    p.append(path_fill("M 18 62 A 24 24 0 0 0 66 62 Z", v_s))             # concha inf. esq.
    p.append(path("M 18 62 A 24 24 0 0 0 66 62 Z", "none"))
    p.append(path_fill("M 70 54 A 24 24 0 0 1 118 54 Z", v))              # concha sup. dir.
    p.append(path("M 70 54 A 24 24 0 0 1 118 54 Z", "none"))
    p.append(path_fill("M 70 62 A 24 24 0 0 0 118 62 Z", v_s))            # concha inf. dir.
    p.append(path("M 70 62 A 24 24 0 0 0 118 62 Z", "none"))
    p.append(line(66, 58, 70, 58, OUTLINE, sw=4))                        # corda entre elas
    p.append(spark(16, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- claves
def claves():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(16, 100, 108, 32, o, w=10, ow=20))              # bastão 1
    p.append(double_line(20, 32, 112, 100, o, w=10, ow=20))              # bastão 2
    p.append(line(24, 92, 40, 80, o_l, sw=5))                           # luz
    p.append(line(88, 40, 104, 52, o_l, sw=5))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- triangle-instrument
def triangle_instrument():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(line(64, 18, 64, 14, OUTLINE, sw=4))                       # gancho
    p.append(circ(64, 11, 3, "none", sw=4, stroke=OUTLINE))
    p.append(double_path("M 64 18 L 18 108 L 110 108", c, w=8, ow=16))   # triângulo aberto
    p.append(double_line(78, 74, 108, 104, FAM["amarelo"][0], w=5, ow=11))  # baqueta
    p.append(spark(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- xylophone
def xylophone():
    bars = [(14, 30, 100, FAM["rosa"][0]), (20, 46, 88, FAM["laranja"][0]),
            (26, 62, 76, FAM["amarelo"][0]), (32, 78, 64, FAM["verde"][0]),
            (38, 94, 52, FAM["ciano"][0])]
    p = []
    p.append(double_line(20, 18, 38, 34, FAM["amarelo"][0], w=5, ow=11))  # baquetas
    p.append(circ_fill(20, 18, 5, FAM["amarelo"][0]))
    p.append(double_line(108, 18, 90, 34, FAM["amarelo"][0], w=5, ow=11))
    p.append(circ_fill(108, 18, 5, FAM["amarelo"][0]))
    for x, y, w, color in bars:
        p.append(rect_fill(x, y, w, 12, 4, color))                      # lâminas
        p.append(rect(x, y, w, 12, 4, "none", sw=4))
        p.append(circ_fill(x + 6, y + 6, 3, OUTLINE))                   # pinos
        p.append(circ_fill(x + w - 6, y + 6, 3, OUTLINE))
    p.append(spark(64, 14, 5))
    return "".join(p)

ICONS = [
    ("cello", cello), ("double-bass", double_bass), ("banjo", banjo),
    ("ukulele", ukulele), ("mandolin", mandolin), ("lute", lute),
    ("sitar", sitar), ("koto", koto), ("shamisen", shamisen), ("erhu", erhu),
    ("balalaika", balalaika), ("bouzouki", bouzouki), ("dulcimer", dulcimer),
    ("zither", zither), ("harpsichord", harpsichord), ("organ", organ),
    ("concertina", concertina), ("harmonium", harmonium), ("melodica", melodica),
    ("harmonica", harmonica), ("ocarina", ocarina), ("pan-flute", pan_flute),
    ("didgeridoo", didgeridoo), ("alphorn", alphorn), ("bugle", bugle),
    ("cornet", cornet), ("trombone", trombone), ("tuba", tuba),
    ("euphonium", euphonium), ("french-horn", french_horn),
    ("clarinet", clarinet), ("oboe", oboe), ("bassoon", bassoon),
    ("english-horn", english_horn), ("piccolo", piccolo), ("recorder", recorder),
    ("tin-whistle", tin_whistle), ("bagpipes", bagpipes), ("drum-kit", drum_kit),
    ("snare-drum", snare_drum), ("bass-drum", bass_drum), ("tom-tom", tom_tom),
    ("cymbals", cymbals), ("hi-hat", hi_hat), ("tambourine", tambourine),
    ("maracas", maracas), ("castanets", castanets), ("claves", claves),
    ("triangle-instrument", triangle_instrument), ("xylophone", xylophone),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
