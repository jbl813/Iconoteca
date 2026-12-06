#!/usr/bin/env python3
"""ICONOTECA — ícones-fonte (estilo Lineal Color, Pacote 1).
Lote: CASA, EDUCAÇÃO, NEGÓCIOS e SAÚDE — 50 ícones.
Importa o kit de ~/workspace/emojis-p1/kit.py. Gera source/svg/<nome>.svg
(nomes kebab-case, sem renderizar os 10 estilos — outro passo fará isso).
Técnica: base sem traço -> sombra -> luz -> contorno redesenhado
(fill none) -> detalhes sw=4 -> 1 faísca amarela. Objeto apertado 100-112.
"""
import os
import sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def circle_icon(fill, shadow, light):
    return [circ_fill(64, 64, 52, fill),
            shadow_cap_circle(64, 64, 52, 84, shadow),
            light_line(34, 42, 50, 28, light, sw=10),
            circ(64, 64, 52, "none")]

# ================================================================ CASA
def house():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    # corpo
    p.append(rect_fill(24, 58, 80, 52, 10, a))
    p.append(rect_fill(24, 92, 80, 18, 8, a_s))
    p.append(light_line(32, 66, 46, 66, a_l, sw=7))
    p.append(rect(24, 58, 80, 52, 10, "none"))
    # telhado (sombra só na vertente direita)
    p.append(polygon("10,62 64,12 118,62", v))
    p.append(polygon("64,12 118,62 92,62 64,36", vs, stroke=None))
    # porta + janela
    p.append(rect(54, 80, 20, 30, 6, b))
    p.append(rect(32, 68, 14, 14, 4, WHITE))
    p.append(circ_fill(70, 96, 3, a_l))
    p.append(spark(110, 16, 7))
    return "".join(p)

def bed():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    # cabeceira
    p.append(rect_fill(14, 34, 14, 66, 7, b))
    p.append(rect(14, 34, 14, 66, 7, "none"))
    # base / colchão
    p.append(rect_fill(24, 72, 92, 24, 8, NEUTRAL_MID))
    p.append(rect_fill(24, 58, 92, 18, 8, WHITE))
    p.append(rect_fill(24, 88, 92, 8, 4, NEUTRAL_DARK))
    p.append(rect(24, 58, 92, 38, 8, "none"))
    # travesseiro + cobertor
    p.append(rect_fill(32, 62, 22, 12, 6, bl))
    p.append(rect(32, 62, 22, 12, 6, "none", sw=4))
    p.append(rect_fill(60, 58, 56, 18, 8, g))
    p.append(rect(60, 58, 56, 18, 8, "none", sw=4))
    # pés
    p.append(line(32, 96, 32, 110, OUTLINE, sw=6))
    p.append(line(108, 96, 108, 110, OUTLINE, sw=6))
    p.append(spark(110, 18, 7))
    return "".join(p)

def sofa():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(20, 32, 88, 38, 12, r))
    p.append(rect_fill(20, 56, 88, 14, 6, rs))
    p.append(light_line(28, 40, 44, 40, rl, sw=7))
    p.append(rect(20, 32, 88, 38, 12, "none"))
    p.append(rect_fill(16, 66, 96, 28, 10, r))
    p.append(rect_fill(16, 84, 96, 10, 5, rs))
    p.append(rect(16, 66, 96, 28, 10, "none"))
    p.append(line(52, 72, 52, 88, OUTLINE))
    p.append(line(76, 72, 76, 88, OUTLINE))
    p.append(line(28, 94, 28, 108, OUTLINE, sw=6))
    p.append(line(100, 94, 100, 108, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

def lamp():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    d = "M 38 18 H 90 L 100 54 H 28 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 28 44 H 100 L 96 54 H 32 Z", a_s))
    p.append(light_line(44, 26, 58, 26, a_l, sw=7))
    p.append(path(d, "none"))
    p.append(rect_fill(60, 54, 8, 36, 4, NEUTRAL_DARK))
    p.append(rect_fill(42, 88, 44, 14, 7, b))
    p.append(rect(42, 88, 44, 14, 7, "none"))
    p.append(line(64, 54, 64, 88, OUTLINE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

def chair():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(34, 14, 60, 46, 10, b))
    p.append(rect_fill(34, 46, 60, 14, 6, bs))
    p.append(light_line(42, 22, 56, 22, bl, sw=7))
    p.append(rect(34, 14, 60, 46, 10, "none"))
    p.append(rect_fill(28, 60, 72, 16, 8, b))
    p.append(rect(28, 60, 72, 16, 8, "none"))
    p.append(line(36, 76, 30, 110, OUTLINE, sw=6))
    p.append(line(92, 76, 98, 110, OUTLINE, sw=6))
    p.append(line(36, 92, 92, 92, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def table():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(14, 42, 100, 16, 8, o))
    p.append(rect_fill(14, 52, 100, 6, 3, o_s))
    p.append(light_line(22, 48, 40, 48, o_l, sw=6))
    p.append(rect(14, 42, 100, 16, 8, "none"))
    p.append(rect_fill(22, 58, 12, 52, 6, o))
    p.append(rect_fill(94, 58, 12, 52, 6, o))
    p.append(rect(22, 58, 12, 52, 6, "none"))
    p.append(rect(94, 58, 12, 52, 6, "none"))
    p.append(line(34, 66, 94, 66, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

def door():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(38, 12, 52, 102, 10, b))
    p.append(rect_fill(38, 96, 52, 18, 8, bs))
    p.append(light_line(46, 22, 46, 44, bl, sw=6))
    p.append(rect(38, 12, 52, 102, 10, "none"))
    p.append(rect(48, 26, 32, 28, 6, "none", sw=4))
    p.append(rect(48, 62, 32, 28, 6, "none", sw=4))
    p.append(circ(80, 66, 6, a))
    p.append(spark(110, 16, 7))
    return "".join(p)

def window():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(24, 18, 80, 88, 12, c))
    p.append(rect_fill(24, 92, 80, 14, 6, cs))
    p.append(light_line(32, 28, 48, 28, cl, sw=7))
    p.append(rect(24, 18, 80, 88, 12, "none"))
    p.append(line(64, 18, 64, 106, OUTLINE, sw=6))
    p.append(line(24, 62, 104, 62, OUTLINE, sw=6))
    p.append(rect_fill(16, 106, 96, 10, 5, NEUTRAL_MID))
    p.append(rect(16, 106, 96, 10, 5, "none"))
    p.append(spark(110, 14, 6))
    return "".join(p)

def key_house():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(42, 64, 24, a))
    p.append(path_fill("M 22 76 A 24 24 0 0 0 62 76 A 18 18 0 0 1 22 76 Z", a_s))
    p.append(light_line(30, 48, 40, 40, a_l, sw=7))
    p.append(circ(42, 64, 24, "none"))
    p.append(circ_fill(42, 64, 9, WHITE))
    p.append(circ(42, 64, 9, "none", sw=4))
    # haste + dentes
    p.append(rect_fill(62, 58, 48, 12, 6, a))
    p.append(rect(62, 58, 48, 12, 6, "none"))
    p.append(rect_fill(88, 70, 8, 14, 4, a))
    p.append(rect_fill(100, 70, 8, 14, 4, a))
    p.append(spark(110, 18, 7))
    return "".join(p)

def kitchen():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(22, 28, 84, 80, 12, NEUTRAL_MID))
    p.append(rect_fill(22, 92, 84, 16, 8, NEUTRAL_DARK))
    p.append(light_line(30, 36, 46, 36, NEUTRAL_LIGHT, sw=7))
    p.append(rect(22, 28, 84, 80, 12, "none"))
    # bocas do fogão
    p.append(circ(44, 48, 10, NEUTRAL_DARK))
    p.append(circ(84, 48, 10, NEUTRAL_DARK))
    # forno
    p.append(rect_fill(32, 64, 64, 32, 8, b))
    p.append(rect(32, 64, 64, 32, 8, "none"))
    p.append(line(38, 70, 90, 70, WHITE, sw=4))
    p.append(circ_fill(44, 82, 4, WHITE))
    p.append(circ_fill(84, 82, 4, WHITE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def shower():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    # cano
    p.append(double_path("M 34 14 V 38 H 86", c, w=10, ow=20))
    # chuveiro (cabeça trapezoidal virada para baixo)
    d = "M 84 38 H 112 L 106 64 H 90 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 90 56 H 106 L 104 64 H 92 Z", cs))
    p.append(path(d, "none"))
    # gotas
    p.append(line(94, 74, 94, 86, b, sw=6))
    p.append(line(106, 74, 106, 86, b, sw=6))
    p.append(line(100, 90, 100, 100, b, sw=6))
    p.append(circ_fill(94, 92, 3, b))
    p.append(spark(110, 14, 6))
    return "".join(p)

def toilet():
    p = []
    p.append(rect_fill(28, 14, 60, 30, 8, WHITE))
    p.append(rect_fill(28, 36, 60, 8, 4, NEUTRAL_MID))
    p.append(light_line(36, 22, 50, 22, NEUTRAL_LIGHT, sw=6))
    p.append(rect(28, 14, 60, 30, 8, "none"))
    p.append(circ_fill(76, 29, 4, FAM["azul"][0]))
    # assento + base
    p.append(rect_fill(24, 50, 76, 18, 9, WHITE))
    p.append(rect(24, 50, 76, 18, 9, "none"))
    p.append(path_fill("M 40 68 H 84 L 78 104 H 46 Z", WHITE))
    p.append(path("M 40 68 H 84 L 78 104 H 46 Z", "none"))
    p.append(line(40, 76, 84, 76, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def mirror():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 64 14 A 40 46 0 1 1 64 106 A 40 46 0 1 1 64 14 Z", cl))
    p.append(path_fill("M 30 78 A 40 46 0 0 0 98 78 A 40 46 0 0 1 64 106 A 40 46 0 0 1 30 78 Z", cs))
    # elipse: contorno via path aproximado com dois arcos
    p.append(path("M 64 14 A 40 46 0 1 1 64 106 A 40 46 0 1 1 64 14 Z", "none"))
    p.append(line(44, 30, 58, 52, WHITE, sw=8))
    p.append(line(64, 106, 64, 114, OUTLINE, sw=6))
    p.append(rect_fill(44, 110, 40, 8, 4, NEUTRAL_DARK))
    p.append(spark(110, 18, 7))
    return "".join(p)

def plant_pot():
    g, gs, gl = FAM["verde"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # folhas
    p.append(circ_fill(48, 32, 14, g))
    p.append(circ_fill(64, 22, 16, g))
    p.append(circ_fill(82, 34, 13, gl))
    p.append(circ(48, 32, 14, "none", sw=4))
    p.append(circ(64, 22, 16, "none", sw=4))
    p.append(circ(82, 34, 13, "none", sw=4))
    # vaso
    d = "M 34 62 H 94 L 86 106 H 42 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 42 92 H 86 L 84 106 H 44 Z", o_s))
    p.append(light_line(42, 70, 54, 70, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(30, 56, 68, 10, 5, o))
    p.append(rect(30, 56, 68, 10, 5, "none"))
    p.append(spark(110, 18, 7))
    return "".join(p)

def bookshelf():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(22, 12, 84, 102, 10, o))
    p.append(rect_fill(22, 98, 84, 16, 8, o_s))
    p.append(light_line(30, 20, 44, 20, o_l, sw=6))
    p.append(rect(22, 12, 84, 102, 10, "none"))
    # prateleiras
    p.append(line(22, 58, 106, 58, OUTLINE, sw=6))
    # livros fileira 1
    for x, w, col in [(30, 10, v), (42, 10, b), (54, 10, g), (66, 10, v), (78, 10, b)]:
        p.append(rect_fill(x, 30, w, 28, 3, col))
        p.append(rect(x, 30, w, 28, 3, "none", sw=4))
    # livros fileira 2 (um inclinado)
    for x, w, col in [(30, 10, g), (42, 10, v), (54, 10, b)]:
        p.append(rect_fill(x, 76, w, 22, 3, col))
        p.append(rect(x, 76, w, 22, 3, "none", sw=4))
    p.append(rect_fill(70, 76, 24, 22, 3, FAM["amarelo"][0]))
    p.append(rect(70, 76, 24, 22, 3, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)

# ================================================================ EDUCAÇÃO
def television_home():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(16, 30, 96, 62, 12, b))
    p.append(rect_fill(16, 76, 96, 16, 8, bs))
    p.append(light_line(24, 38, 40, 38, bl, sw=7))
    p.append(rect(16, 30, 96, 62, 12, "none"))
    p.append(rect_fill(26, 40, 56, 42, 8, cl))
    p.append(rect(26, 40, 56, 42, 8, "none", sw=4))
    p.append(circ_fill(94, 52, 5, WHITE))
    p.append(circ_fill(94, 70, 5, WHITE))
    p.append(line(48, 30, 36, 14, OUTLINE, sw=6))
    p.append(line(80, 30, 92, 14, OUTLINE, sw=6))
    p.append(rect_fill(48, 92, 32, 12, 6, NEUTRAL_DARK))
    p.append(rect(48, 92, 32, 12, 6, "none"))
    p.append(spark(112, 16, 6))
    return "".join(p)

def book():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(26, 18, 76, 92, 8, v))
    p.append(rect_fill(26, 94, 76, 16, 8, vs))
    p.append(light_line(34, 26, 48, 26, vl, sw=7))
    p.append(rect(26, 18, 76, 92, 8, "none"))
    p.append(rect_fill(40, 18, 48, 92, 6, WHITE))
    p.append(rect(40, 18, 48, 92, 6, "none", sw=4))
    p.append(line(48, 34, 80, 34, OUTLINE))
    p.append(line(48, 48, 80, 48, OUTLINE))
    p.append(line(48, 62, 80, 62, OUTLINE))
    p.append(rect_fill(70, 18, 10, 26, 4, a))
    p.append(spark(112, 16, 6))
    return "".join(p)

def pencil():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    # borracha
    p.append(rect_fill(48, 12, 32, 14, 6, r))
    p.append(rect(48, 12, 32, 14, 6, "none"))
    # corpo
    p.append(rect_fill(48, 26, 32, 62, 6, a))
    p.append(rect_fill(64, 26, 16, 62, 6, a_s))
    p.append(light_line(54, 34, 54, 56, a_l, sw=6))
    p.append(rect(48, 26, 32, 62, 6, "none"))
    # ponta
    p.append(polygon("48,88 80,88 64,114", NEUTRAL_LIGHT))
    p.append(polygon("60,102 68,102 64,114", OUTLINE, stroke=None))
    p.append(spark(110, 16, 7))
    return "".join(p)

def backpack():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(path_fill("M 64 22 A 34 34 0 0 1 98 56 V 92 A 14 14 0 0 1 84 106 H 44 A 14 14 0 0 1 30 92 V 56 A 34 34 0 0 1 64 22 Z", r))
    p.append(path_fill("M 30 82 A 14 14 0 0 0 44 106 H 84 A 14 14 0 0 0 98 82 A 14 14 0 0 1 84 106 H 44 A 14 14 0 0 1 30 82 Z", rs))
    p.append(light_line(38, 34, 52, 34, rl, sw=7))
    p.append(path("M 64 22 A 34 34 0 0 1 98 56 V 92 A 14 14 0 0 1 84 106 H 44 A 14 14 0 0 1 30 92 V 56 A 34 34 0 0 1 64 22 Z", "none"))
    # bolso frontal
    p.append(rect_fill(44, 66, 40, 30, 10, rs))
    p.append(rect(44, 66, 40, 30, 10, "none", sw=4))
    p.append(line(44, 76, 84, 76, OUTLINE))
    # alça
    p.append(path("M 52 24 A 12 12 0 0 1 76 24", "none", sw=6, stroke=OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

def graduation_cap():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # base (cabeça)
    p.append(path_fill("M 40 64 V 84 A 24 24 0 0 0 88 84 V 64 Z", bs))
    p.append(path("M 40 64 V 84 A 24 24 0 0 0 88 84 V 64 Z", "none"))
    # topo (losango)
    p.append(polygon("12,56 64,28 116,56 64,84", b))
    p.append(polygon("64,28 116,56 96,56 64,40", bl, stroke=None))
    # borla
    p.append(line(116, 56, 116, 90, a, sw=6))
    p.append(circ_fill(116, 96, 7, a))
    p.append(circ(116, 96, 7, "none", sw=4))
    p.append(spark(16, 18, 7))
    return "".join(p)

def globe_class():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 58, 44, c))
    p.append(shadow_cap_circle(64, 58, 44, 76, cs))
    p.append(light_line(38, 36, 50, 26, cl, sw=8))
    p.append(circ(64, 58, 44, "none"))
    # meridianos
    p.append(path("M 64 14 A 20 44 0 1 1 64 102", "none", sw=4, stroke=OUTLINE))
    p.append(line(20, 58, 108, 58, OUTLINE))
    # continentes
    p.append(circ_fill(48, 44, 9, g))
    p.append(circ_fill(80, 70, 10, g))
    p.append(circ_fill(78, 40, 6, gl))
    # suporte
    p.append(path("M 30 92 A 40 40 0 0 0 98 92", "none", sw=6, stroke=OUTLINE))
    p.append(rect_fill(44, 102, 40, 10, 5, NEUTRAL_DARK))
    p.append(spark(110, 16, 7))
    return "".join(p)

def calculator_class():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(34, 12, 60, 104, 12, b))
    p.append(rect_fill(34, 96, 60, 20, 10, bs))
    p.append(light_line(42, 20, 54, 20, bl, sw=6))
    p.append(rect(34, 12, 60, 104, 12, "none"))
    p.append(rect_fill(42, 22, 44, 18, 6, WHITE))
    p.append(rect(42, 22, 44, 18, 6, "none", sw=4))
    for i, y in enumerate((50, 68, 86)):
        for j, x in enumerate((42, 58, 74)):
            col = FAM["amarelo"][0] if (i == 0 and j == 0) else WHITE
            p.append(rect_fill(x, y, 12, 12, 3, col))
            p.append(rect(x, y, 12, 12, 3, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

def ruler():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(14, 46, 100, 26, 8, a))
    p.append(rect_fill(14, 62, 100, 10, 5, a_s))
    p.append(light_line(22, 52, 38, 52, a_l, sw=6))
    p.append(rect(14, 46, 100, 26, 8, "none"))
    for x, h in [(30, 10), (44, 14), (58, 10), (72, 14), (86, 10), (100, 14)]:
        p.append(line(x, 46, x, 46 + h, OUTLINE))
    p.append(circ_fill(22, 59, 4, WHITE))
    p.append(spark(110, 18, 7))
    return "".join(p)

def scissors():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # lâminas cruzadas
    p.append(polygon("60,62 108,16 112,24 70,68", bl))
    p.append(polygon("68,62 20,16 16,24 58,68", bl))
    p.append(polygon("60,62 108,16 112,24 70,68", "none"))
    p.append(polygon("68,62 20,16 16,24 58,68", "none"))
    # argolas
    p.append(circ_fill(44, 92, 16, c))
    p.append(circ(44, 92, 16, "none"))
    p.append(circ_fill(44, 92, 7, WHITE))
    p.append(circ(44, 92, 7, "none", sw=4))
    p.append(circ_fill(84, 92, 16, c))
    p.append(circ(84, 92, 16, "none"))
    p.append(circ_fill(84, 92, 7, WHITE))
    p.append(circ(84, 92, 7, "none", sw=4))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def paintbrush():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # cerdas
    p.append(path_fill("M 54 40 H 74 L 64 12 Z", b))
    p.append(path_fill("M 54 40 H 74 L 70 26 H 58 Z", bs))
    p.append(path("M 54 40 H 74 L 64 12 Z", "none"))
    # virola
    p.append(rect_fill(52, 40, 24, 16, 5, NEUTRAL_MID))
    p.append(rect(52, 40, 24, 16, 5, "none"))
    # cabo
    p.append(rect_fill(56, 56, 16, 52, 8, o))
    p.append(rect_fill(56, 92, 16, 16, 8, o_s))
    p.append(light_line(60, 64, 60, 80, o_l, sw=5))
    p.append(rect(56, 56, 16, 52, 8, "none"))
    p.append(spark(110, 18, 7))
    return "".join(p)

def palette():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 64, 50, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 64, 50, 84, NEUTRAL_MID))
    p.append(light_line(34, 42, 48, 30, WHITE, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # tintas
    p.append(circ_fill(44, 44, 9, v))
    p.append(circ(44, 44, 9, "none", sw=4))
    p.append(circ_fill(80, 38, 9, b))
    p.append(circ(80, 38, 9, "none", sw=4))
    p.append(circ_fill(88, 66, 9, g))
    p.append(circ(88, 66, 9, "none", sw=4))
    p.append(circ_fill(44, 74, 9, a))
    p.append(circ(44, 74, 9, "none", sw=4))
    # furo do polegar
    p.append(circ_fill(66, 88, 10, WHITE))
    p.append(circ(66, 88, 10, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ================================================================ NEGÓCIOS
def briefcase():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(18, 44, 92, 58, 12, o))
    p.append(rect_fill(18, 86, 92, 16, 8, o_s))
    p.append(light_line(26, 52, 42, 52, o_l, sw=7))
    p.append(rect(18, 44, 92, 58, 12, "none"))
    p.append(line(18, 68, 110, 68, OUTLINE, sw=6))
    # alça
    p.append(path("M 48 44 V 34 A 16 16 0 0 1 80 34 V 44", "none", sw=6, stroke=OUTLINE))
    # fecho
    p.append(rect_fill(56, 62, 16, 12, 4, a_l if (a_l := FAM["amarelo"][2]) else ""))
    p.append(rect(56, 62, 16, 12, 4, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

def money_bag():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # nó
    p.append(polygon("48,14 80,14 72,30 56,30", gs))
    p.append(polygon("48,14 80,14 72,30 56,30", "none", sw=4))
    # corpo
    d = "M 64 28 C 38 44 28 70 36 94 A 28 28 0 0 0 92 94 C 100 70 90 44 64 28 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 36 84 A 28 28 0 0 0 92 84 A 28 28 0 0 1 64 108 A 28 28 0 0 1 36 84 Z", gs))
    p.append(light_line(44, 44, 56, 44, gl, sw=7))
    p.append(path(d, "none"))
    # moeda
    p.append(circ_fill(64, 72, 14, a))
    p.append(circ(64, 72, 14, "none", sw=4))
    p.append(spark(64, 72, 6, fill=a_l, sw=0, stroke=None))
    p.append(spark(110, 18, 7))
    return "".join(p)

def coin():
    a, a_s, a_l = FAM["amarelo"]
    p = circle_icon(a, a_s, a_l)
    p.append(circ(64, 64, 36, "none", sw=4, stroke=a_s))
    p.append(spark(64, 64, 16, fill=a_s, sw=0, stroke=None))
    p.append(spark(110, 18, 7))
    return "".join(p)

def wallet():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(16, 40, 96, 52, 12, o))
    p.append(rect_fill(16, 78, 96, 14, 7, o_s))
    p.append(light_line(24, 48, 40, 48, o_l, sw=7))
    p.append(rect(16, 40, 96, 52, 12, "none"))
    # aba com cartão
    p.append(rect_fill(64, 56, 48, 26, 8, b))
    p.append(rect(64, 56, 48, 26, 8, "none", sw=4))
    p.append(circ_fill(100, 69, 5, WHITE))
    p.append(line(28, 62, 52, 62, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def bank():
    b, bs, bl = FAM["azul"]
    p = []
    # telhado
    p.append(polygon("12,46 64,14 116,46", b))
    p.append(polygon("64,14 116,46 92,46 64,28", bl, stroke=None))
    # colunas
    for x in (28, 56, 84):
        p.append(rect_fill(x, 54, 12, 38, 5, WHITE))
        p.append(rect(x, 54, 12, 38, 5, "none", sw=4))
    # base
    p.append(rect_fill(16, 92, 96, 14, 6, b))
    p.append(rect(16, 92, 96, 14, 6, "none"))
    p.append(rect_fill(56, 76, 16, 16, 4, b))
    p.append(spark(110, 16, 7))
    return "".join(p)

def chart_up():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # eixos
    p.append(line(20, 108, 20, 24, OUTLINE, sw=6))
    p.append(line(20, 108, 112, 108, OUTLINE, sw=6))
    # barras
    p.append(rect_fill(32, 76, 18, 32, 6, b))
    p.append(rect(32, 76, 18, 32, 6, "none", sw=4))
    p.append(rect_fill(56, 58, 18, 50, 6, g))
    p.append(rect(56, 58, 18, 50, 6, "none", sw=4))
    p.append(rect_fill(80, 38, 18, 70, 6, a))
    p.append(rect(80, 38, 18, 70, 6, "none", sw=4))
    # seta de tendência
    p.append(polyline("30,66 56,48 74,56 102,28", FAM["vermelho"][0], 7))
    p.append(polygon("102,18 112,30 96,34", FAM["vermelho"][0]))
    p.append(spark(110, 14, 6))
    return "".join(p)

def target():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(64, 64, 50, v))
    p.append(shadow_cap_circle(64, 64, 50, 84, vs))
    p.append(light_line(34, 42, 48, 30, vl, sw=8))
    p.append(circ(64, 64, 50, "none"))
    p.append(circ_fill(64, 64, 34, WHITE))
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(circ_fill(64, 64, 18, v))
    p.append(circ(64, 64, 18, "none", sw=4))
    p.append(circ_fill(64, 64, 7, b))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ================================================================ NEGÓCIOS / SAÚDE
def handshake():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    # manga esquerda (azul) + mão
    p.append(path_fill("M 12 66 L 52 48 L 62 66 L 26 88 Z", b))
    p.append(path("M 12 66 L 52 48 L 62 66 L 26 88 Z", "none"))
    # manga direita (verde) + mão
    p.append(path_fill("M 116 66 L 76 48 L 66 66 L 102 88 Z", g))
    p.append(path("M 116 66 L 76 48 L 66 66 L 102 88 Z", "none"))
    # aperto central (maior, com 3 dedos)
    p.append(rect_fill(44, 56, 40, 36, 12, FAM["laranja"][2]))
    p.append(rect_fill(44, 82, 40, 10, 5, FAM["laranja"][1]))
    p.append(rect(44, 56, 40, 36, 12, "none"))
    p.append(line(56, 60, 56, 88, OUTLINE))
    p.append(line(66, 60, 66, 88, OUTLINE))
    p.append(line(76, 60, 76, 88, OUTLINE))
    # polegares
    p.append(circ_fill(44, 58, 8, FAM["laranja"][2]))
    p.append(circ(44, 58, 8, "none", sw=4))
    p.append(circ_fill(84, 58, 8, FAM["laranja"][2]))
    p.append(circ(84, 58, 8, "none", sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

def lightbulb_idea():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 52, 36, a))
    p.append(shadow_cap_circle(64, 52, 36, 68, a_s))
    p.append(light_line(42, 34, 54, 24, a_l, sw=8))
    p.append(circ(64, 52, 36, "none"))
    # filamento
    p.append(line(56, 62, 56, 76, OUTLINE))
    p.append(line(72, 62, 72, 76, OUTLINE))
    p.append(line(56, 62, 72, 62, OUTLINE))
    # base
    p.append(rect_fill(52, 88, 24, 10, 5, NEUTRAL_DARK))
    p.append(rect(52, 88, 24, 10, 5, "none", sw=4))
    p.append(rect_fill(56, 98, 16, 8, 4, NEUTRAL_DARK))
    # raios
    p.append(line(64, 6, 64, 12, a, sw=6))
    p.append(line(22, 26, 28, 32, a, sw=6))
    p.append(line(106, 26, 100, 32, a, sw=6))
    p.append(spark(110, 16, 6))
    return "".join(p)

def heart():
    v, vs, vl = FAM["vermelho"]
    d = "M 64 106 C 32 80 16 54 28 36 C 38 20 58 24 64 38 C 70 24 90 20 100 36 C 112 54 96 80 64 106 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 28 72 C 40 88 52 98 64 106 C 76 98 88 88 100 72 L 88 84 C 78 94 70 100 64 102 C 58 100 50 94 40 84 Z", vs))
    p.append(light_line(36, 38, 48, 50, vl, sw=8))
    p.append(path(d, "none"))
    p.append(spark(110, 16, 7))
    return "".join(p)

def stethoscope():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # tubo em U
    p.append(double_path("M 34 26 V 62 A 30 30 0 0 0 94 62 V 40", b, w=12, ow=22))
    # olivas
    p.append(circ_fill(34, 22, 8, OUTLINE))
    p.append(circ_fill(94, 36, 8, OUTLINE))
    # diafragma
    p.append(circ_fill(94, 74, 18, c))
    p.append(circ(94, 74, 18, "none"))
    p.append(circ_fill(94, 74, 8, WHITE))
    p.append(circ(94, 74, 8, "none", sw=4))
    p.append(light_line(40, 26, 40, 40, bl, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

def pill():
    v, vs, vl = FAM["vermelho"]
    d = "M 40 88 L 88 40 A 13 13 0 0 1 106 58 L 58 106 A 13 13 0 0 1 40 88 Z"
    p = []
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 40 88 L 88 40 A 13 13 0 0 1 97 49 L 49 97 A 13 13 0 0 1 40 88 Z", v))
    p.append(light_line(52, 78, 64, 66, vl, sw=6))
    p.append(path(d, "none"))
    p.append(line(64, 64, 82, 82, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def hospital():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(30, 34, 68, 76, 8, WHITE))
    p.append(rect_fill(30, 94, 68, 16, 8, NEUTRAL_MID))
    p.append(light_line(38, 42, 50, 42, NEUTRAL_LIGHT, sw=6))
    p.append(rect(30, 34, 68, 76, 8, "none"))
    # cruz
    d = plus_path(64, 56, arm=15, half=5)
    p.append(path_fill(d, v))
    p.append(path(d, "none", sw=4))
    # janelas + porta
    p.append(rect_fill(40, 78, 12, 12, 3, b))
    p.append(rect_fill(76, 78, 12, 12, 3, b))
    p.append(rect_fill(56, 88, 16, 22, 4, b))
    p.append(rect(56, 88, 16, 22, 4, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

def ambulance_health():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # carroceria
    p.append(rect_fill(14, 46, 78, 46, 10, WHITE))
    p.append(rect_fill(14, 80, 78, 12, 6, NEUTRAL_MID))
    p.append(light_line(22, 54, 38, 54, NEUTRAL_LIGHT, sw=6))
    p.append(rect(14, 46, 78, 46, 10, "none"))
    # cabine
    p.append(path_fill("M 92 58 L 106 58 L 114 74 V 92 H 92 Z", v))
    p.append(path("M 92 58 L 106 58 L 114 74 V 92 H 92 Z", "none"))
    p.append(rect_fill(96, 62, 12, 10, 3, bl))
    # cruz lateral
    d = plus_path(52, 68, arm=12, half=4)
    p.append(path_fill(d, v))
    p.append(path(d, "none", sw=4))
    # giroflex + rodas
    p.append(rect_fill(40, 38, 24, 10, 5, a))
    p.append(rect(40, 38, 24, 10, 5, "none", sw=4))
    p.append(circ(38, 96, 10, b))
    p.append(circ(96, 96, 10, b))
    p.append(spark(112, 16, 6))
    return "".join(p)

def tooth():
    p = []
    d = ("M 40 22 C 32 42 36 68 44 92 C 48 104 58 102 60 88 C 62 78 66 78 68 88 "
         "C 70 102 80 104 84 92 C 92 68 96 42 88 22 C 80 10 68 14 64 26 C 60 14 48 10 40 22 Z")
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 44 78 C 48 92 52 100 56 100 C 60 100 60 92 60 88 L 44 78 Z", NEUTRAL_MID))
    p.append(light_line(44, 32, 52, 48, NEUTRAL_LIGHT, sw=7))
    p.append(path(d, "none"))
    p.append(line(64, 40, 64, 60, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def brain():
    r, rs, rl = FAM["rosa"]
    # silhueta única em forma de nuvem/cérebro, com sulcos internos
    d = ("M 64 18 C 42 12 22 28 24 52 C 20 68 30 84 46 92 C 56 100 72 100 82 92 "
         "C 98 84 108 68 104 52 C 106 28 86 12 64 18 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 30 74 C 38 88 50 96 64 98 C 78 96 90 88 98 74 L 86 88 C 78 94 70 97 64 97 C 58 97 50 94 42 88 Z", rs))
    p.append(light_line(36, 34, 50, 28, rl, sw=7))
    p.append(path(d, "none"))
    # sulcos
    p.append(path("M 44 40 Q 54 50 44 62", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 84 40 Q 74 50 84 62", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 28 Q 58 44 64 58 Q 70 72 64 84", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def dna():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["roxo"]
    p = []
    # hélices (duas curvas em S)
    p.append(double_path("M 44 12 C 84 32 84 56 44 76 C 84 96 84 104 64 116", c, w=10, ow=20))
    p.append(double_path("M 84 12 C 44 32 44 56 84 76 C 44 96 44 104 64 116", r, w=10, ow=20))
    # travessas
    p.append(line(52, 34, 76, 34, OUTLINE, sw=6))
    p.append(line(52, 76, 76, 76, OUTLINE, sw=6))
    p.append(line(58, 98, 70, 98, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

def bandage():
    o, o_s, o_l = FAM["laranja"]
    d = "M 24 84 L 84 24 A 10 10 0 0 1 98 26 L 102 30 A 10 10 0 0 1 104 44 L 44 104 A 10 10 0 0 1 30 102 L 26 98 A 10 10 0 0 1 24 84 Z"
    p = []
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 24 84 L 84 24 A 10 10 0 0 1 94 28 L 34 88 A 10 10 0 0 1 24 84 Z", o))
    p.append(path(d, "none"))
    # furinhos
    for cx, cy in [(52, 66), (64, 54), (76, 66), (64, 78)]:
        p.append(circ_fill(cx, cy, 4, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def syringe():
    c, cs, cl = FAM["ciano"]
    p = []
    # êmbolo
    p.append(line(64, 12, 64, 22, OUTLINE, sw=6))
    p.append(rect_fill(52, 22, 24, 8, 4, NEUTRAL_DARK))
    # corpo
    p.append(rect_fill(52, 30, 24, 48, 6, cl))
    p.append(rect_fill(52, 62, 24, 16, 6, cs))
    p.append(rect(52, 30, 24, 48, 6, "none"))
    p.append(line(58, 40, 70, 40, OUTLINE))
    p.append(line(58, 50, 70, 50, OUTLINE))
    # agulha
    p.append(line(64, 78, 64, 112, OUTLINE, sw=4))
    p.append(rect_fill(56, 78, 16, 8, 3, NEUTRAL_DARK))
    p.append(spark(110, 18, 7))
    return "".join(p)

def thermometer_health():
    v, vs, vl = FAM["vermelho"]
    p = []
    # haste
    p.append(rect_fill(56, 14, 16, 76, 8, WHITE))
    p.append(rect_fill(56, 74, 16, 16, 8, NEUTRAL_MID))
    p.append(rect(56, 14, 16, 76, 8, "none"))
    # bulbo
    p.append(circ_fill(64, 94, 20, v))
    p.append(circ(64, 94, 20, "none"))
    p.append(circ_fill(64, 94, 9, vl))
    # mercúrio
    p.append(line(64, 88, 64, 34, v, sw=8))
    # marcas
    p.append(line(72, 30, 66, 30, OUTLINE))
    p.append(line(72, 46, 66, 46, OUTLINE))
    p.append(line(72, 62, 66, 62, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def mask():
    c, cs, cl = FAM["ciano"]
    p = []
    # alças
    p.append(path("M 20 54 Q 8 64 20 74", "none", sw=6, stroke=OUTLINE))
    p.append(path("M 108 54 Q 120 64 108 74", "none", sw=6, stroke=OUTLINE))
    # corpo
    p.append(rect_fill(20, 42, 88, 44, 20, c))
    p.append(rect_fill(20, 72, 88, 14, 7, cs))
    p.append(light_line(28, 50, 44, 50, cl, sw=6))
    p.append(rect(20, 42, 88, 44, 20, "none"))
    p.append(line(30, 60, 98, 60, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

def dumbbell_health():
    b, bs, bl = FAM["azul"]
    p = []
    # barra
    p.append(double_line(24, 64, 104, 64, NEUTRAL_MID, w=10, ow=20))
    # pesos esquerdos
    p.append(rect_fill(14, 38, 14, 52, 7, b))
    p.append(rect(14, 38, 14, 52, 7, "none"))
    p.append(rect_fill(30, 48, 12, 32, 6, bs))
    p.append(rect(30, 48, 12, 32, 6, "none", sw=4))
    # pesos direitos
    p.append(rect_fill(100, 38, 14, 52, 7, b))
    p.append(rect(100, 38, 14, 52, 7, "none"))
    p.append(rect_fill(86, 48, 12, 32, 6, bs))
    p.append(rect(86, 48, 12, 32, 6, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

def apple_health():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    d = ("M 64 42 C 50 24 26 30 24 56 C 22 84 42 106 64 106 C 86 106 106 84 104 56 "
         "C 102 30 78 24 64 42 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 30 74 C 40 92 52 102 64 106 C 76 102 88 92 98 74 L 84 92 C 76 100 70 104 64 104 C 58 104 52 100 44 92 Z", vs))
    p.append(light_line(36, 44, 48, 58, vl, sw=8))
    p.append(path(d, "none"))
    # talo + folha
    p.append(line(64, 32, 64, 16, OUTLINE, sw=6))
    p.append(path_fill("M 64 28 Q 82 12 98 22 Q 84 36 64 28 Z", g))
    p.append(path("M 64 28 Q 82 12 98 22 Q 84 36 64 28 Z", "none", sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

def sleep_moon():
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 92 14 A 50 50 0 1 0 92 114 A 40 40 0 1 1 92 14 Z")
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 92 14 A 50 50 0 1 0 92 114 A 40 40 0 0 1 78 100 A 50 50 0 0 1 78 28 A 40 40 0 0 1 92 14 Z", a_s))
    p.append(path(d, "none"))
    p.append(light_line(40, 40, 52, 52, a_l, sw=7))
    p.append(spark(108, 24, 9))
    p.append(circ_fill(104, 52, 4, WHITE))
    p.append(circ_fill(112, 76, 3, WHITE))
    return "".join(p)

ICONS = [
    ("house", house), ("bed", bed), ("sofa", sofa), ("lamp", lamp),
    ("chair", chair), ("table", table), ("door", door), ("window", window),
    ("key-house", key_house), ("kitchen", kitchen), ("shower", shower),
    ("toilet", toilet), ("mirror", mirror), ("plant-pot", plant_pot),
    ("bookshelf", bookshelf), ("television-home", television_home),
    ("book", book), ("pencil", pencil), ("backpack", backpack),
    ("graduation-cap", graduation_cap), ("globe-class", globe_class),
    ("calculator-class", calculator_class), ("ruler", ruler),
    ("scissors", scissors), ("paintbrush", paintbrush), ("palette", palette),
    ("briefcase", briefcase), ("money-bag", money_bag), ("coin", coin),
    ("wallet", wallet), ("bank", bank), ("chart-up", chart_up),
    ("target", target), ("handshake", handshake),
    ("lightbulb-idea", lightbulb_idea), ("heart", heart),
    ("stethoscope", stethoscope), ("pill", pill), ("hospital", hospital),
    ("ambulance-health", ambulance_health), ("tooth", tooth),
    ("brain", brain), ("dna", dna), ("bandage", bandage),
    ("syringe", syringe), ("thermometer-health", thermometer_health),
    ("mask", mask), ("dumbbell-health", dumbbell_health),
    ("apple-health", apple_health), ("sleep-moon", sleep_moon),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
