#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de ROUPAS E ACESSÓRIOS (source).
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
        print(f"AVISO {name}: já existe, NÃO sobrescrito")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def band(x, y, w, h, r, color):
    """Faixa de sombra na metade inferior (cantos arredondados)."""
    return rect_fill(x, y, w, h, r, color)


# ---------------------------------------------------------------- 1 t-shirt
def t_shirt():
    b, bs, bl = FAM["azul"]
    d = ("M 44 18 H 84 L 114 32 L 100 60 L 84 52 V 106 Q 84 112 78 112 "
         "H 50 Q 44 112 44 106 V 52 L 28 60 L 14 32 Z")
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 44 92 H 84 V 106 Q 84 112 78 112 H 50 "
                       "Q 44 112 44 106 Z", bs))
    p.append(light_line(52, 28, 62, 38, bl, sw=7))
    p.append(path(d, "none"))
    p.append(path("M 52 18 Q 64 30 76 18", "none", sw=4))
    p.append(line(44, 100, 84, 100, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 shirt
def shirt():
    b, bs, bl = FAM["azul"]
    d = ("M 40 20 H 88 L 112 34 L 116 76 L 100 80 L 92 60 V 108 H 36 "
         "V 60 L 28 80 L 12 76 L 16 34 Z")
    p = []
    p.append(path_fill(d, WHITE))
    p.append(rect_fill(36, 96, 56, 12, 6, NEUTRAL_MID))
    p.append(light_line(44, 28, 54, 28, bl, sw=6))
    p.append(path(d, "none"))
    # gola
    p.append(polygon("52,20 64,34 76,20", NEUTRAL_LIGHT, sw=4))
    p.append(line(64, 34, 64, 108, OUTLINE))
    for y in (50, 68, 86):
        p.append(circ(64, y, 5, b, sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 3 pants
def pants():
    b, bs, bl = FAM["azul"]
    d = "M 26 12 H 102 L 106 114 H 74 L 64 56 L 54 114 H 22 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(rect_fill(22, 100, 32, 14, 6, bs))
    p.append(rect_fill(74, 100, 32, 14, 6, bs))
    p.append(light_line(32, 32, 44, 32, bl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(26, 12, 76, 14, 6, bs))
    p.append(line(64, 26, 64, 56, OUTLINE))
    p.append(path("M 34 30 Q 44 36 46 46", "none", sw=4))
    p.append(path("M 94 30 Q 84 36 82 46", "none", sw=4))
    p.append(spark(110, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 4 jeans
def jeans():
    b, bs, bl = FAM["azul"]
    yel = FAM["amarelo"][0]
    d = "M 28 12 H 100 L 104 114 H 76 L 64 58 L 52 114 H 24 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(rect_fill(24, 100, 28, 14, 6, bs))
    p.append(rect_fill(76, 100, 28, 14, 6, bs))
    p.append(light_line(34, 32, 44, 32, bl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(28, 12, 72, 12, 6, bs))
    p.append(line(64, 24, 64, 58, OUTLINE))
    # costuras amarelas
    p.append(line(38, 30, 38, 108, yel))
    p.append(line(90, 30, 90, 108, yel))
    p.append(path("M 36 28 Q 46 34 48 44", "none", sw=4, stroke=yel))
    p.append(path("M 92 28 Q 82 34 80 44", "none", sw=4, stroke=yel))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 dress
def dress():
    r, rs, rl = FAM["rosa"]
    d = ("M 48 14 H 80 L 78 44 L 108 102 Q 112 112 102 112 H 26 "
         "Q 16 112 20 102 L 50 44 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 26 96 L 102 96 L 108 102 Q 112 112 102 112 "
                       "H 26 Q 16 112 20 102 Z", rs))
    p.append(light_line(52, 22, 60, 30, rl, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 52 14 Q 64 26 76 14", "none", sw=4))
    p.append(line(50, 44, 78, 44, OUTLINE))
    p.append(line(56, 58, 50, 104, OUTLINE))
    p.append(line(72, 58, 78, 104, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 6 skirt
def skirt():
    v, vs, vl = FAM["roxo"]
    d = ("M 36 14 H 92 L 110 104 Q 114 114 104 114 H 24 "
         "Q 14 114 18 104 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 22 98 L 106 98 L 110 104 Q 114 114 104 114 "
                       "H 24 Q 14 114 18 104 Z", vs))
    p.append(light_line(42, 34, 52, 44, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(36, 14, 56, 14, 6, vs))
    p.append(line(52, 28, 44, 110, OUTLINE))
    p.append(line(64, 28, 64, 112, OUTLINE))
    p.append(line(76, 28, 84, 110, OUTLINE))
    p.append(spark(114, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 7 jacket
def jacket():
    o, os_, ol = FAM["laranja"]
    d = ("M 38 14 H 90 L 112 30 L 108 88 L 90 84 V 112 H 38 V 84 "
         "L 20 88 L 16 30 Z")
    p = []
    p.append(path_fill(d, o))
    p.append(rect_fill(38, 98, 52, 14, 6, os_))
    p.append(light_line(44, 24, 54, 34, ol, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("50,14 64,30 78,14", ol, sw=4))
    p.append(line(64, 30, 64, 112, OUTLINE))
    p.append(rect(44, 72, 14, 12, 4, os_, sw=4))
    p.append(rect(70, 72, 14, 12, 4, os_, sw=4))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 8 coat
def coat():
    v, vs, vl = FAM["vermelho"]
    d = ("M 42 12 H 86 L 110 28 L 104 74 L 94 70 L 102 116 H 26 "
         "L 34 70 L 24 74 L 18 28 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 30 100 L 98 100 L 102 116 H 26 Z", vs))
    p.append(light_line(46, 20, 56, 30, vl, sw=6))
    p.append(path(d, "none"))
    p.append(line(52, 14, 64, 40, OUTLINE))
    p.append(line(76, 14, 64, 40, OUTLINE))
    p.append(rect(34, 70, 60, 12, 6, vs))
    p.append(rect(58, 70, 12, 12, 3, FAM["amarelo"][0], sw=4))
    p.append(circ_fill(64, 52, 4, OUTLINE))
    p.append(spark(114, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 9 hoodie
def hoodie():
    g, gs, gl = FAM["verde"]
    hood = ("M 40 46 Q 40 12 64 12 Q 88 12 88 46 L 78 46 Q 78 24 64 24 "
            "Q 50 24 50 46 Z")
    d = ("M 38 44 H 90 L 108 58 L 100 82 L 90 76 V 106 Q 90 112 84 112 "
         "H 44 Q 38 112 38 106 V 76 L 28 82 L 20 58 Z")
    p = []
    p.append(path_fill(hood, g))
    p.append('<ellipse cx="64" cy="36" rx="12" ry="10" fill="' + gs + '"/>')
    p.append(path_fill(d, g))
    p.append(rect_fill(38, 98, 52, 14, 6, gs))
    p.append(light_line(46, 20, 56, 28, gl, sw=6))
    p.append(path(hood, "none"))
    p.append(path(d, "none"))
    p.append(rect(48, 84, 32, 20, 6, gs, sw=4))
    p.append(line(58, 50, 56, 64, OUTLINE))
    p.append(line(70, 50, 72, 64, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 sweater
def sweater():
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 40 14 H 88 L 112 32 L 104 84 L 88 78 V 112 H 40 V 78 "
         "L 24 84 L 16 32 Z")
    p = []
    p.append(path_fill(d, a))
    p.append(rect_fill(40, 96, 48, 16, 6, a_s))
    p.append(rect_fill(24, 74, 16, 10, 4, a_s))
    p.append(rect_fill(88, 74, 16, 10, 4, a_s))
    p.append(light_line(46, 26, 56, 36, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 50 14 Q 64 30 78 14", "none", sw=4))
    p.append(line(40, 52, 88, 52, OUTLINE))
    p.append(line(40, 64, 88, 64, OUTLINE))
    p.append(line(48, 96, 48, 112, OUTLINE))
    p.append(line(64, 96, 64, 112, OUTLINE))
    p.append(line(80, 96, 80, 112, OUTLINE))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 11 vest
def vest():
    c, cs, cl = FAM["ciano"]
    d = ("M 36 12 H 92 L 102 26 L 92 54 L 90 50 V 114 H 38 V 50 "
         "L 36 54 L 26 26 Z")
    p = []
    p.append(path_fill(d, c))
    p.append(rect_fill(38, 100, 52, 14, 6, cs))
    p.append(light_line(42, 22, 50, 32, cl, sw=6))
    p.append(path(d, "none"))
    p.append(line(52, 12, 64, 40, OUTLINE))
    p.append(line(76, 12, 64, 40, OUTLINE))
    for y in (56, 72, 88):
        p.append(circ_fill(64, y, 4, OUTLINE))
    p.append(rect(44, 62, 12, 10, 4, cs, sw=4))
    p.append(rect(72, 62, 12, 10, 4, cs, sw=4))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 12 suit
def suit():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    d = ("M 38 16 H 90 L 112 30 L 106 88 L 90 84 V 110 H 38 V 84 "
         "L 22 88 L 16 30 Z")
    p = []
    p.append(path_fill(d, b))
    p.append(rect_fill(38, 96, 52, 14, 6, bs))
    p.append(light_line(44, 24, 54, 34, bl, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("52,16 64,44 76,16", WHITE, sw=4))
    p.append(polygon("59,38 69,38 67,46 61,46", v, sw=4))
    p.append(polygon("60,46 68,46 70,58 64,72 58,58", v, sw=4))
    p.append(line(52, 16, 64, 44, OUTLINE))
    p.append(line(76, 16, 64, 44, OUTLINE))
    p.append(rect(74, 66, 12, 8, 3, WHITE, sw=4))
    p.append(circ_fill(64, 88, 4, OUTLINE))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 13 tie
def tie():
    v, vs, vl = FAM["vermelho"]
    d = "M 56 28 H 72 L 78 88 L 64 112 L 50 88 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 56 92 L 72 92 L 78 88 L 64 112 L 50 88 Z", vs))
    p.append(light_line(58, 32, 62, 44, vl, sw=5))
    p.append(path(d, "none"))
    p.append(polygon("52,12 76,12 72,28 56,28", v))
    p.append(line(52, 48, 76, 56, WHITE))
    p.append(line(52, 66, 76, 74, WHITE))
    p.append(line(54, 84, 74, 92, WHITE))
    p.append(spark(102, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 bow-tie
def bow_tie():
    v, vs, vl = FAM["roxo"]
    p = []
    p.append(polygon("14,28 54,50 54,78 14,100", v))
    p.append(polygon("114,28 74,50 74,78 114,100", v))
    p.append(polygon("14,78 54,78 54,64 14,100", vs))
    p.append(polygon("114,78 74,78 74,64 114,100", vs))
    p.append(light_line(24, 36, 38, 44, vl, sw=6))
    p.append(polygon("14,28 54,50 54,78 14,100", "none"))
    p.append(polygon("114,28 74,50 74,78 114,100", "none"))
    p.append(line(30, 44, 50, 56, OUTLINE))
    p.append(line(30, 84, 50, 72, OUTLINE))
    p.append(line(98, 44, 78, 56, OUTLINE))
    p.append(line(98, 84, 78, 72, OUTLINE))
    p.append(rect(54, 50, 20, 28, 6, vs))
    p.append(spark(14, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 15 belt
def belt():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(10, 52, 108, 20, 10, o))
    p.append(rect_fill(10, 66, 108, 6, 3, os_))
    p.append(light_line(20, 56, 44, 56, ol, sw=5))
    p.append(rect(10, 52, 108, 20, 10, "none"))
    for x in (26, 36, 88, 98):
        p.append(circ_fill(x, 62, 4, OUTLINE))
    p.append(rect(52, 48, 24, 28, 6, FAM["amarelo"][0]))
    p.append(rect(58, 54, 12, 16, 3, o, sw=4))
    p.append(spark(112, 28, 7))
    return "".join(p)


# ---------------------------------------------------------------- 16 socks
def _sock(x0, y0, fam):
    """Meia: cano + pé para a direita, origem no canto sup. esquerdo."""
    b, bs, bl = FAM[fam]
    d = (f"M {x0} {y0+16} H {x0+26} V {y0+46} Q {x0+26} {y0+52} "
         f"{x0+32} {y0+56} L {x0+46} {y0+66} Q {x0+54} {y0+74} "
         f"{x0+46} {y0+78} L {x0+32} {y0+80} Q {x0+24} {y0+80} "
         f"{x0+20} {y0+74} L {x0+10} {y0+60} H {x0} Z")
    return d, b, bs, bl


def socks():
    d1, b1, bs1, bl1 = _sock(16, 12, "azul")
    d2, b2, bs2, bl2 = _sock(62, 20, "vermelho")
    p = []
    p.append(path_fill(d1, b1))
    p.append(path_fill(d2, b2))
    # biqueira e calcanhar escuros
    p.append(path_fill("M 52 74 L 62 78 Q 70 82 62 86 L 48 88 Q 40 88 "
                       "36 82 L 42 74 Z", bs1))
    p.append(path_fill("M 98 82 L 108 86 Q 116 90 108 94 L 94 96 "
                       "Q 86 96 82 90 L 88 82 Z", bs2))
    p.append(light_line(22, 20, 32, 20, bl1, sw=5))
    p.append(path(d1, "none"))
    p.append(path(d2, "none"))
    p.append(rect(16, 12, 26, 16, 6, bs1))
    p.append(rect(62, 20, 26, 16, 6, bs2))
    p.append(line(16, 20, 42, 20, WHITE))
    p.append(line(62, 28, 88, 28, WHITE))
    p.append(spark(62, 112, 5))
    return "".join(p)


# ---------------------------------------------------------------- 17 underwear
def underwear():
    b, bs, bl = FAM["azul"]
    d = ("M 28 20 H 100 L 106 56 Q 106 80 88 88 L 70 94 Q 64 96 60 86 "
         "L 56 66 Q 54 60 52 66 L 48 86 Q 44 96 38 94 L 20 88 "
         "Q 10 80 10 56 Z")
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 12 66 Q 30 82 52 84 Q 74 82 96 66 L 100 76 "
                       "Q 96 88 84 90 L 70 94 Q 64 96 60 86 L 56 66 "
                       "Q 54 60 52 66 L 48 86 Q 44 96 38 94 L 24 90 "
                       "Q 8 88 8 76 Z", bs))
    p.append(light_line(36, 26, 48, 26, bl, sw=5))
    p.append(path(d, "none"))
    p.append(rect(28, 20, 72, 14, 7, bs))
    p.append(line(64, 34, 64, 62, OUTLINE))
    p.append(path("M 34 40 Q 44 46 46 56", "none", sw=4))
    p.append(path("M 94 40 Q 84 46 82 56", "none", sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 18 pajamas
def pajamas():
    c, cs, cl = FAM["ciano"]
    top = ("M 38 16 H 90 L 112 30 L 100 50 L 88 44 V 64 H 40 V 44 "
           "L 28 50 L 16 30 Z")
    pants_d = "M 42 66 H 86 V 112 H 70 L 64 82 L 58 112 H 42 Z"
    p = []
    p.append(path_fill(top, c))
    p.append(path_fill("M 40 54 H 88 V 64 H 40 Z", cs))
    p.append(path_fill(pants_d, c))
    p.append(rect_fill(42, 100, 16, 12, 5, cs))
    p.append(rect_fill(70, 100, 16, 12, 5, cs))
    p.append(light_line(44, 22, 54, 30, cl, sw=6))
    p.append(path(top, "none"))
    p.append(path(pants_d, "none"))
    p.append(path("M 52 16 Q 64 28 76 16", "none", sw=4))
    p.append(circ_fill(64, 36, 4, OUTLINE))
    p.append(circ_fill(64, 48, 4, OUTLINE))
    p.append(rect(42, 66, 44, 10, 5, cs))
    p.append(line(64, 76, 64, 82, OUTLINE))
    p.append(spark(114, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 19 swimsuit
def swimsuit():
    r, rs, rl = FAM["rosa"]
    d = ("M 44 30 Q 44 22 54 22 H 74 Q 84 22 84 30 L 88 52 Q 94 80 88 98 "
         "L 76 106 Q 68 110 64 100 L 60 88 Q 58 82 56 88 L 52 100 "
         "Q 48 110 40 106 L 28 98 Q 22 80 28 52 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 28 96 L 40 106 Q 48 110 52 100 L 48 92 "
                       "Q 38 100 28 96 Z", rs))
    p.append(path_fill("M 88 96 L 76 106 Q 68 110 64 100 L 68 92 "
                       "Q 78 100 88 96 Z", rs))
    p.append(light_line(48, 30, 56, 38, rl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(46, 12, 8, 18, 4, r))
    p.append(rect(74, 12, 8, 18, 4, r))
    p.append(path("M 50 22 Q 64 34 78 22", "none", sw=4))
    p.append(line(31, 56, 85, 56, OUTLINE))
    p.append(spark(108, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 20 bikini
def bikini():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(polygon("24,28 52,28 38,54", v))
    p.append(polygon("76,28 104,28 90,54", v))
    p.append(polygon("28,44 38,54 48,44", vs))
    p.append(polygon("80,44 90,54 100,44", vs))
    p.append(path_fill("M 30 74 H 98 L 104 92 Q 104 102 94 104 L 70 108 "
                       "Q 64 110 58 108 L 34 104 Q 24 102 24 92 Z", v))
    p.append(path_fill("M 28 96 L 100 96 L 104 92 Q 104 102 94 104 "
                       "L 70 108 Q 64 110 58 108 L 34 104 Q 24 102 24 92 Z",
                       vs))
    p.append(light_line(28, 34, 36, 42, vl, sw=5))
    p.append(polygon("24,28 52,28 38,54", "none", sw=4))
    p.append(polygon("76,28 104,28 90,54", "none", sw=4))
    p.append(path("M 30 74 H 98 L 104 92 Q 104 102 94 104 L 70 108 "
                "Q 64 110 58 108 L 34 104 Q 24 102 24 92 Z", "none"))
    p.append(line(38, 28, 38, 12, OUTLINE))
    p.append(line(90, 28, 90, 12, OUTLINE))
    p.append(rect(24, 52, 80, 10, 5, vs))
    p.append(circ(64, 57, 5, FAM["amarelo"][0], sw=4))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 21 shorts
def shorts():
    g, gs, gl = FAM["verde"]
    d = ("M 16 14 H 112 L 114 90 Q 114 98 106 98 H 76 L 64 70 "
         "L 52 98 H 22 Q 14 98 14 90 Z")
    p = []
    p.append(path_fill(d, g))
    p.append(rect_fill(22, 84, 30, 14, 6, gs))
    p.append(rect_fill(76, 84, 30, 14, 6, gs))
    p.append(light_line(24, 32, 36, 32, gl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(16, 14, 96, 14, 7, gs))
    p.append(line(64, 28, 64, 70, OUTLINE))
    p.append(path("M 28 32 Q 38 38 40 48", "none", sw=4))
    p.append(path("M 100 32 Q 90 38 88 48", "none", sw=4))
    p.append(spark(64, 114, 5))
    return "".join(p)


# ---------------------------------------------------------------- 22 cap
def cap():
    v, vs, vl = FAM["vermelho"]
    dome = "M 26 64 A 38 38 0 0 1 102 64 Z"
    p = []
    p.append(path_fill(dome, v))
    p.append(rect_fill(26, 56, 76, 8, 4, vs))
    p.append(path_fill("M 12 64 H 116 V 70 Q 116 78 108 78 H 20 "
                       "Q 12 78 12 70 Z", vs))
    p.append(light_line(36, 40, 48, 32, vl, sw=6))
    p.append(path(dome, "none"))
    p.append(path("M 12 64 H 116 V 70 Q 116 78 108 78 H 20 Q 12 78 12 70 Z",
                  "none"))
    p.append(circ(64, 26, 5, FAM["amarelo"][0], sw=4))
    p.append(path("M 64 30 Q 40 36 30 64", "none", sw=4))
    p.append(path("M 64 30 Q 88 36 98 64", "none", sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 hat
def hat():
    a, a_s, a_l = FAM["amarelo"]
    crown = "M 40 84 V 48 Q 40 30 64 30 Q 88 30 88 48 V 84 Z"
    p = []
    p.append('<ellipse cx="64" cy="84" rx="52" ry="12" fill="' + a + '"/>')
    p.append(path_fill("M 12 84 A 52 12 0 0 0 116 84 Z", a_s))
    p.append(path_fill(crown, a))
    p.append(rect_fill(40, 66, 48, 12, 6, a_s))
    p.append(light_line(46, 40, 56, 48, a_l, sw=6))
    p.append('<ellipse cx="64" cy="84" rx="52" ry="12" fill="none" '
             'stroke="' + OUTLINE + '" stroke-width="6" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(path(crown, "none"))
    p.append(line(40, 66, 88, 66, OUTLINE))
    p.append(line(40, 78, 88, 78, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 beanie
def beanie():
    v, vs, vl = FAM["roxo"]
    dome = "M 20 78 A 44 44 0 0 1 108 78 Z"
    p = []
    p.append(path_fill(dome, v))
    p.append(rect_fill(20, 66, 88, 12, 6, vs))
    p.append(light_line(32, 52, 44, 42, vl, sw=6))
    p.append(path(dome, "none"))
    p.append(circ(64, 26, 10, WHITE))
    p.append(rect(16, 78, 96, 26, 10, vs))
    p.append(line(36, 78, 36, 104, OUTLINE))
    p.append(line(52, 78, 52, 104, OUTLINE))
    p.append(line(68, 78, 68, 104, OUTLINE))
    p.append(line(84, 78, 84, 104, OUTLINE))
    p.append(path("M 64 30 Q 44 38 34 66", "none", sw=4))
    p.append(path("M 64 30 Q 84 38 94 66", "none", sw=4))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 25 helmet
def helmet():
    dome = "M 14 74 A 50 50 0 0 1 114 74 Z"
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill(dome, NEUTRAL_LIGHT))
    p.append(rect_fill(20, 62, 88, 12, 4, NEUTRAL_MID))
    p.append(path_fill("M 58 26 Q 64 20 70 26 V 74 H 58 Z", b))
    p.append(light_line(30, 44, 42, 34, bl, sw=6))
    p.append(path(dome, "none"))
    p.append(rect(14, 74, 100, 14, 7, c))
    p.append(rect(30, 88, 10, 20, 5, NEUTRAL_DARK))
    p.append(rect(88, 88, 10, 20, 5, NEUTRAL_DARK))
    p.append(line(40, 88, 40, 108, OUTLINE))
    p.append(line(88, 88, 88, 108, OUTLINE))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 26 mittens
def _mitten(x0, y0, fam):
    """Mitten: corpo arredondado + polegar interno, origem sup. esq."""
    b, bs, bl = FAM[fam]
    d = (f"M {x0} {y0+58} V {y0+18} Q {x0} {y0} {x0+18} {y0} "
         f"Q {x0+36} {y0} {x0+36} {y0+18} V {y0+58} "
         f"Q {x0+36} {y0+70} {x0+18} {y0+70} "
         f"Q {x0} {y0+70} {x0} {y0+58} Z")
    return d, b, bs, bl


def mittens():
    d1, b1, bs1, bl1 = _mitten(10, 12, "laranja")
    d2, b2, bs2, bl2 = _mitten(74, 20, "verde")
    p = []
    p.append(path_fill(d1, b1))
    p.append(path_fill(d2, b2))
    # polegares (lado interno)
    p.append('<ellipse cx="48" cy="48" rx="9" ry="13" fill="' + b1 + '"/>')
    p.append('<ellipse cx="76" cy="56" rx="9" ry="13" fill="' + b2 + '"/>')
    p.append(rect_fill(10, 70, 36, 12, 6, bs1))
    p.append(rect_fill(74, 78, 36, 12, 6, bs2))
    p.append(light_line(16, 20, 24, 28, bl1, sw=5))
    p.append(path(d1, "none"))
    p.append(path(d2, "none"))
    p.append('<ellipse cx="48" cy="48" rx="9" ry="13" fill="none" '
             'stroke="' + OUTLINE + '" stroke-width="4" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append('<ellipse cx="76" cy="56" rx="9" ry="13" fill="none" '
             'stroke="' + OUTLINE + '" stroke-width="4" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(rect(10, 70, 36, 12, 6, bs1, sw=4))
    p.append(rect(74, 78, 36, 12, 6, bs2, sw=4))
    p.append(spark(60, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 27 scarf
def scarf():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 36 34 H 58 V 98 L 47 108 L 36 98 Z", v))
    p.append(path_fill("M 70 34 H 92 V 88 L 81 98 L 70 88 Z", v))
    p.append(path_fill("M 36 94 H 58 V 98 L 47 108 L 36 98 Z", vs))
    p.append(path_fill("M 70 84 H 92 V 88 L 81 98 L 70 88 Z", vs))
    p.append(rect_fill(14, 14, 100, 20, 10, v))
    p.append(rect_fill(14, 28, 100, 6, 3, vs))
    p.append(light_line(22, 18, 36, 18, vl, sw=5))
    p.append(path("M 36 34 H 58 V 98 L 47 108 L 36 98 Z", "none"))
    p.append(path("M 70 34 H 92 V 88 L 81 98 L 70 88 Z", "none"))
    p.append(rect(14, 14, 100, 20, 10, "none"))
    p.append(line(36, 52, 58, 52, FAM["amarelo"][0]))
    p.append(line(36, 70, 58, 70, FAM["amarelo"][0]))
    p.append(line(70, 50, 92, 50, FAM["amarelo"][0]))
    p.append(line(70, 66, 92, 66, FAM["amarelo"][0]))
    p.append(spark(112, 44, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 earmuffs
def earmuffs():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(double_path("M 24 72 A 40 40 0 0 1 104 72", r, w=10, ow=20))
    p.append(rect_fill(14, 66, 24, 34, 12, r))
    p.append(rect_fill(90, 66, 24, 34, 12, r))
    p.append(rect_fill(14, 84, 24, 16, 10, rs))
    p.append(rect_fill(90, 84, 24, 16, 10, rs))
    p.append(light_line(34, 44, 44, 36, rl, sw=6))
    p.append(rect(14, 66, 24, 34, 12, "none"))
    p.append(rect(90, 66, 24, 34, 12, "none"))
    p.append('<ellipse cx="26" cy="80" rx="6" ry="9" fill="' + rs + '"/>')
    p.append('<ellipse cx="102" cy="80" rx="6" ry="9" fill="' + rs + '"/>')
    p.append(spark(64, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 29 sunglasses
def sunglasses():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(16, 44, 40, 32, 12, b))
    p.append(rect_fill(72, 44, 40, 32, 12, b))
    p.append(rect_fill(16, 64, 40, 12, 6, bs))
    p.append(rect_fill(72, 64, 40, 12, 6, bs))
    p.append(line(26, 68, 40, 50, WHITE))
    p.append(line(82, 68, 96, 50, WHITE))
    p.append(rect(16, 44, 40, 32, 12, "none"))
    p.append(rect(72, 44, 40, 32, 12, "none"))
    p.append(line(56, 56, 72, 56, OUTLINE, sw=6))
    p.append(line(16, 56, 12, 50, OUTLINE, sw=6))
    p.append(line(112, 56, 116, 50, OUTLINE, sw=6))
    p.append(spark(64, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 glasses
def glasses():
    p = []
    p.append(circ_fill(40, 62, 20, WHITE))
    p.append(circ_fill(88, 62, 20, WHITE))
    p.append(shadow_cap_circle(40, 62, 20, 72, NEUTRAL_MID))
    p.append(shadow_cap_circle(88, 62, 20, 72, NEUTRAL_MID))
    p.append(line(30, 52, 38, 46, FAM["azul"][2]))
    p.append(line(78, 52, 86, 46, FAM["azul"][2]))
    p.append(circ(40, 62, 20, "none"))
    p.append(circ(88, 62, 20, "none"))
    p.append(line(60, 62, 68, 62, OUTLINE, sw=6))
    p.append(line(20, 62, 10, 54, OUTLINE, sw=6))
    p.append(line(108, 62, 118, 54, OUTLINE, sw=6))
    p.append(spark(64, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 contact-lens
def contact_lens():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append('<ellipse cx="38" cy="64" rx="26" ry="18" fill="' + c + '"/>')
    p.append('<ellipse cx="90" cy="64" rx="26" ry="18" fill="' + c + '"/>')
    p.append(path_fill("M 12 64 A 26 18 0 0 0 64 64 Z", cs))
    p.append(path_fill("M 64 64 A 26 18 0 0 0 116 64 Z", cs))
    p.append(light_line(20, 54, 30, 48, cl, sw=5))
    p.append(light_line(72, 54, 82, 48, cl, sw=5))
    p.append('<ellipse cx="38" cy="64" rx="26" ry="18" fill="none" '
             'stroke="' + OUTLINE + '" stroke-width="6" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append('<ellipse cx="90" cy="64" rx="26" ry="18" fill="none" '
             'stroke="' + OUTLINE + '" stroke-width="6" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append('<ellipse cx="38" cy="64" rx="13" ry="8" fill="' + cl + '"/>')
    p.append('<ellipse cx="90" cy="64" rx="13" ry="8" fill="' + cl + '"/>')
    p.append(spark(64, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 watch
def watch():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(52, 12, 24, 28, 8, b))
    p.append(rect_fill(52, 88, 24, 28, 8, b))
    p.append(rect_fill(52, 104, 24, 12, 6, bs))
    p.append(circ_fill(64, 64, 28, WHITE))
    p.append(shadow_cap_circle(64, 64, 28, 80, NEUTRAL_MID))
    p.append(light_line(44, 44, 52, 36, bl, sw=6))
    p.append(rect(52, 12, 24, 28, 8, "none"))
    p.append(rect(52, 88, 24, 28, 8, "none"))
    p.append(circ(64, 64, 28, "none"))
    p.append(circ(64, 64, 20, NEUTRAL_LIGHT, sw=4))
    p.append(line(64, 64, 64, 48, OUTLINE))
    p.append(line(64, 64, 76, 64, OUTLINE))
    p.append(circ_fill(64, 64, 4, OUTLINE))
    p.append(spark(104, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 bracelet
def bracelet():
    a, a_s, a_l = FAM["amarelo"]
    ring_d = ("M 24 64 A 40 40 0 1 0 104 64 A 40 40 0 1 0 24 64 Z "
              "M 38 64 A 26 26 0 1 1 90 64 A 26 26 0 1 1 38 64 Z")
    p = []
    p.append(path(ring_d, a, fill_rule="evenodd"))
    p.append(path_fill("M 24 64 A 40 40 0 0 0 104 64 L 90 64 "
                       "A 26 26 0 0 1 38 64 Z", a_s))
    p.append(light_line(30, 40, 40, 30, a_l, sw=6))
    p.append(path(ring_d, "none", fill_rule="evenodd"))
    for (x, y, f) in ((64, 24, FAM["rosa"][0]), (104, 64, FAM["verde"][0]),
                      (64, 104, FAM["azul"][0]), (24, 64, FAM["roxo"][0])):
        p.append(circ(x, y, 8, f, sw=4))
    p.append(spark(108, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 34 necklace
def necklace():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(double_path("M 18 18 Q 64 104 110 18", a, w=8, ow=18))
    p.append(polygon("64,62 78,78 64,96 50,78", r))
    p.append(polygon("64,78 78,78 64,96 50,78", rs))
    p.append(light_line(56, 68, 62, 74, rl, sw=5))
    p.append(polygon("64,62 78,78 64,96 50,78", "none"))
    p.append(circ(64, 58, 5, a, sw=4))
    p.append(spark(112, 40, 6))
    return "".join(p)


# ---------------------------------------------------------------- 35 earrings
def _earring(cx, fam):
    b, bs, bl = FAM[fam]
    d = (f"M {cx} 38 Q {cx-16} 52 {cx-16} 64 Q {cx-16} 92 {cx} 92 "
         f"Q {cx+16} 92 {cx+16} 64 Q {cx+16} 52 {cx} 38 Z")
    parts = [path_fill(d, b),
             path_fill(f"M {cx-14} 74 Q {cx-14} 90 {cx} 90 "
                       f"Q {cx+14} 90 {cx+14} 74 Q {cx} 80 {cx-14} 74 Z", bs),
             light_line(cx - 12, 50, cx - 6, 58, bl, sw=5),
             path(d, "none"),
             path(f"M {cx} 12 Q {cx} 28 {cx+6} 30", "none", sw=4),
             line(cx + 6, 30, cx, 38, OUTLINE),
             circ(cx, 62, 7, FAM["rosa"][0], sw=4)]
    return "".join(parts)


def earrings():
    p = [_earring(34, "amarelo"), _earring(94, "amarelo")]
    p.append(spark(64, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 36 ring
def ring():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    band_d = ("M 30 80 A 34 34 0 1 0 98 80 A 34 34 0 1 0 30 80 Z "
              "M 46 80 A 18 18 0 1 1 82 80 A 18 18 0 1 1 46 80 Z")
    p = []
    p.append(path(band_d, a, fill_rule="evenodd"))
    p.append(path_fill("M 30 80 A 34 34 0 0 0 98 80 L 82 80 "
                       "A 18 18 0 0 1 46 80 Z", a_s))
    p.append(light_line(36, 56, 46, 48, a_l, sw=6))
    p.append(path(band_d, "none", fill_rule="evenodd"))
    p.append(polygon("64,12 84,30 64,48 44,30", c))
    p.append(line(44, 30, 84, 30, OUTLINE))
    p.append(line(64, 12, 64, 48, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 37 brooch
def brooch():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    petals = [(64, 34), (90, 49), (90, 79), (64, 94), (38, 79), (38, 49)]
    p = []
    for (x, y) in petals:
        f = a_s if y > 64 else a
        p.append(circ(x, y, 18, f, sw=4))
    p.append(light_line(56, 26, 64, 20, a_l, sw=5))
    p.append(circ(64, 64, 18, r))
    p.append(circ_fill(64, 64, 7, OUTLINE))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 38 handbag
def handbag():
    r, rs, rl = FAM["rosa"]
    d = "M 28 44 H 100 L 108 104 Q 108 112 100 112 H 28 Q 20 112 20 104 Z"
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 28 44 H 100 L 96 68 H 32 Z", rs))
    p.append(path_fill("M 22 96 L 106 96 L 108 104 Q 108 112 100 112 "
                       "H 28 Q 20 112 20 104 Z", rs))
    p.append(light_line(30, 50, 42, 50, rl, sw=5))
    p.append(path(d, "none"))
    p.append(path("M 44 44 Q 44 14 64 14 Q 84 14 84 44", "none", sw=8))
    p.append(rect(56, 44, 16, 12, 4, FAM["amarelo"][0], sw=4))
    p.append(circ_fill(64, 62, 4, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 purse
def purse():
    v, vs, vl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 56, 96, 44, 14, v))
    p.append(rect_fill(16, 86, 96, 14, 10, vs))
    p.append(light_line(24, 62, 40, 62, vl, sw=5))
    p.append(rect(16, 56, 96, 44, 14, "none"))
    p.append(path("M 16 56 Q 64 12 112 56", "none", sw=6))
    p.append(circ(64, 64, 8, FAM["amarelo"][0], sw=4))
    p.append(line(24, 78, 104, 78, OUTLINE))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 40 tote-bag
def tote_bag():
    g, gs, gl = FAM["verde"]
    d = ("M 30 40 H 98 L 104 108 Q 104 114 98 114 H 30 "
         "Q 24 114 24 108 Z")
    p = []
    p.append(path_fill(d, g))
    p.append(rect_fill(24, 98, 80, 16, 8, gs))
    p.append(light_line(32, 48, 44, 48, gl, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 46 40 Q 46 14 64 14 Q 82 14 82 40", "none", sw=8))
    p.append(rect(48, 72, 32, 24, 6, gs, sw=4))
    p.append(line(48, 80, 80, 80, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 41 suitcase
def suitcase():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(16, 28, 96, 72, 10, b))
    p.append(rect_fill(16, 86, 96, 14, 8, bs))
    p.append(light_line(24, 36, 40, 36, bl, sw=6))
    p.append(rect(16, 28, 96, 72, 10, "none"))
    p.append(path("M 52 28 V 24 Q 52 18 58 18 H 70 Q 76 18 76 24 V 28",
                  "none", sw=6))
    p.append(line(16, 56, 112, 56, OUTLINE))
    p.append(line(16, 72, 112, 72, OUTLINE))
    p.append(rect(58, 28, 12, 72, 4, bs, sw=4))
    p.append(circ(30, 106, 7, NEUTRAL_DARK))
    p.append(circ(98, 106, 7, NEUTRAL_DARK))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 42 duffel-bag
def duffel_bag():
    o, os_, ol = FAM["laranja"]
    d = ("M 24 48 Q 24 40 32 40 H 96 Q 104 40 104 48 V 84 "
         "Q 104 92 96 92 H 32 Q 24 92 24 84 Z")
    p = []
    p.append(path_fill(d, o))
    p.append(rect_fill(24, 80, 80, 12, 6, os_))
    p.append(light_line(32, 46, 46, 46, ol, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 48 40 Q 48 22 64 22 Q 80 22 80 40", "none", sw=6))
    p.append(rect(52, 58, 24, 20, 6, os_, sw=4))
    p.append(line(104, 56, 116, 66, OUTLINE, sw=6))
    p.append(line(24, 56, 12, 66, OUTLINE, sw=6))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 43 raincoat
def raincoat():
    a, a_s, a_l = FAM["amarelo"]
    hood = ("M 44 34 Q 44 12 64 12 Q 84 12 84 34 L 76 34 Q 76 22 64 22 "
            "Q 52 22 52 34 Z")
    d = ("M 38 34 H 90 L 108 46 L 98 64 L 90 60 V 110 Q 90 116 84 116 "
         "H 44 Q 38 116 38 110 V 60 L 30 64 L 20 46 Z")
    p = []
    p.append(path_fill(hood, a))
    p.append(path_fill(d, a))
    p.append(path_fill("M 38 100 H 90 V 110 Q 90 116 84 116 H 44 "
                       "Q 38 116 38 110 Z", a_s))
    p.append(light_line(44, 42, 54, 50, a_l, sw=6))
    p.append(path(hood, "none"))
    p.append(path(d, "none"))
    p.append(line(38, 84, 90, 84, OUTLINE))
    for y in (48, 62, 76):
        p.append(circ_fill(64, y, 4, OUTLINE))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 44 boots
def boots():
    v, vs, vl = FAM["vermelho"]
    back = ("M 22 12 H 54 V 58 L 84 74 Q 92 80 88 88 Q 84 94 76 94 H 22 Z")
    front = ("M 34 12 H 68 V 66 L 102 84 Q 110 90 106 98 "
             "Q 102 104 94 104 H 34 Z")
    p = []
    p.append(path_fill(back, vs))
    p.append(path_fill(front, v))
    p.append(rect_fill(34, 94, 74, 10, 5, vs))
    p.append(light_line(42, 22, 42, 44, vl, sw=6))
    p.append(path(back, "none"))
    p.append(path(front, "none"))
    p.append(rect(34, 12, 34, 12, 6, vs))
    p.append(rect(22, 12, 32, 12, 6, vs))
    p.append(line(68, 66, 68, 94, OUTLINE))
    p.append(spark(110, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 45 sneakers
def sneakers():
    g, gs, gl = FAM["verde"]
    d = ("M 12 62 Q 12 52 22 50 L 42 43 Q 52 40 60 45 L 68 52 L 100 58 "
         "Q 116 60 116 72 L 116 80 Q 116 88 108 88 H 20 Q 12 88 12 80 Z")
    p = []
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 12 78 H 116 V 80 Q 116 88 108 88 H 20 "
                       "Q 12 88 12 80 Z", g))
    p.append(light_line(22, 56, 36, 50, FAM["azul"][2], sw=5))
    p.append(path(d, "none"))
    p.append(path("M 96 58 Q 116 60 116 72 L 116 80 Q 116 88 108 88 "
                  "H 100 Q 104 72 96 58 Z", NEUTRAL_MID, sw=4))
    p.append(line(46, 48, 56, 54, OUTLINE))
    p.append(line(50, 44, 60, 50, OUTLINE))
    p.append(line(42, 52, 52, 58, OUTLINE))
    p.append(line(24, 68, 60, 68, g))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 high-heels
def high_heels():
    r, rs, rl = FAM["rosa"]
    d = ("M 18 62 Q 18 54 28 52 L 58 46 Q 70 44 76 52 L 84 62 L 108 66 "
         "Q 114 68 112 74 Q 110 78 104 78 H 30 Q 18 78 18 70 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(path_fill("M 18 70 Q 18 78 30 78 H 104 Q 110 78 112 74 "
                       "L 110 72 L 30 72 Q 22 72 20 70 Z", rs))
    p.append(light_line(26, 58, 38, 54, rl, sw=5))
    p.append(path(d, "none"))
    p.append(polygon("24,76 32,76 30,104 22,104", rs))
    p.append(path("M 56 48 Q 64 38 74 44", "none", sw=4))
    p.append(circ_fill(64, 40, 3, OUTLINE))
    p.append(line(30, 62, 60, 58, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 sandals
def sandals():
    o, os_, ol = FAM["laranja"]
    d = ("M 14 72 Q 14 64 24 62 L 100 54 Q 116 54 116 64 Q 116 74 106 78 "
         "L 28 88 Q 14 88 14 80 Z")
    p = []
    p.append(path_fill(d, o))
    p.append(line(20, 82, 106, 74, os_, sw=8))
    p.append(light_line(24, 68, 36, 66, ol, sw=5))
    p.append(path(d, "none"))
    p.append(double_path("M 34 70 Q 44 48 60 50", WHITE, w=8, ow=18))
    p.append(double_path("M 68 64 Q 80 46 94 60", WHITE, w=8, ow=18))
    p.append(line(60, 50, 60, 64, OUTLINE))
    p.append(line(94, 60, 94, 70, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 slippers
def slippers():
    c, cs, cl = FAM["ciano"]
    d = ("M 20 66 Q 20 56 32 54 L 66 48 Q 80 46 92 52 L 108 60 "
         "Q 116 64 114 72 Q 112 80 104 80 L 100 84 Q 98 90 90 90 "
         "H 28 Q 20 90 20 82 Z")
    p = []
    p.append(path_fill(d, c))
    p.append(rect_fill(20, 80, 92, 10, 5, cs))
    p.append(light_line(28, 60, 40, 56, cl, sw=5))
    p.append(path(d, "none"))
    p.append(path("M 32 58 Q 52 44 72 58 Q 64 70 52 70 Q 40 70 32 58 Z",
                  cs, sw=4))
    p.append(polygon("78,52 92,46 92,58", FAM["rosa"][0], sw=4))
    p.append(polygon("106,52 92,46 92,58", FAM["rosa"][0], sw=4))
    p.append(circ(92, 52, 4, FAM["rosa"][0], sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 49 flip-flops
def _flipflop(x0, y0):
    g, gs, gl = FAM["verde"]
    d = (f"M {x0+8} {y0+10} Q {x0+24} {y0} {x0+36} {y0+10} "
         f"L {x0+40} {y0+76} Q {x0+40} {y0+92} {x0+26} {y0+96} "
         f"Q {x0+12} {y0+98} {x0+6} {y0+84} L {x0} {y0+28} "
         f"Q {x0} {y0+16} {x0+8} {y0+10} Z")
    cx = x0 + 22
    parts = [path_fill(d, g),
             path_fill(f"M {x0+6} {y0+84} Q {x0+12} {y0+98} {x0+26} {y0+96} "
                       f"L {x0+28} {y0+88} Q {x0+14} {y0+90} {x0+8} {y0+80} Z",
                       gs),
             light_line(x0 + 8, y0 + 22, x0 + 16, y0 + 16, gl, sw=5),
             path(d, "none"),
             line(cx, y0 + 54, cx - 14, y0 + 32, OUTLINE),
             line(cx, y0 + 54, cx + 14, y0 + 32, OUTLINE),
             line(cx, y0 + 54, cx, y0 + 38, OUTLINE)]
    return "".join(parts)


def flip_flops():
    p = [_flipflop(22, 12), _flipflop(70, 16)]
    p.append(spark(64, 14, 5))
    return "".join(p)


# ---------------------------------------------------------------- 50 crown
def crown():
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 18 96 L 14 36 L 42 58 L 64 20 L 86 58 L 114 36 L 110 96 Z")
    p = []
    p.append(path_fill(d, a))
    p.append(rect_fill(18, 92, 92, 16, 6, a_s))
    p.append(light_line(30, 52, 40, 62, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect(18, 92, 92, 16, 6, "none"))
    p.append(circ(64, 72, 7, FAM["vermelho"][0], sw=4))
    p.append(circ(40, 80, 6, FAM["azul"][0], sw=4))
    p.append(circ(88, 80, 6, FAM["verde"][0], sw=4))
    p.append(circ_fill(14, 34, 5, FAM["rosa"][0]))
    p.append(circ_fill(64, 18, 5, FAM["rosa"][0]))
    p.append(circ_fill(114, 34, 5, FAM["rosa"][0]))
    p.append(spark(114, 14, 5))
    return "".join(p)


ICONS = [
    ("t-shirt", t_shirt), ("shirt", shirt), ("pants", pants),
    ("jeans", jeans), ("dress", dress), ("skirt", skirt),
    ("jacket", jacket), ("coat", coat), ("hoodie", hoodie),
    ("sweater", sweater), ("vest", vest), ("suit", suit),
    ("tie", tie), ("bow-tie", bow_tie), ("belt", belt),
    ("socks", socks), ("underwear", underwear), ("pajamas", pajamas),
    ("swimsuit", swimsuit), ("bikini", bikini), ("shorts", shorts),
    ("cap", cap), ("hat", hat), ("beanie", beanie),
    ("helmet", helmet), ("mittens", mittens), ("scarf", scarf),
    ("earmuffs", earmuffs), ("sunglasses", sunglasses),
    ("glasses", glasses), ("contact-lens", contact_lens),
    ("watch", watch), ("bracelet", bracelet), ("necklace", necklace),
    ("earrings", earrings), ("ring", ring), ("brooch", brooch),
    ("handbag", handbag), ("purse", purse), ("tote-bag", tote_bag),
    ("suitcase", suitcase), ("duffel-bag", duffel_bag),
    ("raincoat", raincoat), ("boots", boots), ("sneakers", sneakers),
    ("high-heels", high_heels), ("sandals", sandals),
    ("slippers", slippers), ("flip-flops", flip_flops),
    ("crown", crown),
]

if __name__ == "__main__":
    n = 0
    for name, fn in ICONS:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(ICONS)} SVGs novos gravados")
