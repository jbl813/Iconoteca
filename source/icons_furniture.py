#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de MÓVEIS E DECORAÇÃO (source).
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
        print(f"AVISO {name}: já existe em {p} — NÃO sobrescrito")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'


def legs(x1, x2, y_top, y_bot, sw=SW_MAIN):
    return line(x1, y_top, x1, y_bot, OUTLINE, sw=sw) + \
        line(x2, y_top, x2, y_bot, OUTLINE, sw=sw)


# ---------------------------------------------------------------- 1 armchair
def armchair():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(32, 12, 64, 46, 14, r))
    p.append(rect_fill(32, 44, 64, 14, 7, rs))
    p.append(light_line(40, 22, 54, 22, rl, sw=7))
    p.append(rect(32, 12, 64, 46, 14, "none"))
    p.append(rect_fill(14, 54, 16, 36, 8, r))
    p.append(rect(14, 54, 16, 36, 8, "none"))
    p.append(rect_fill(98, 54, 16, 36, 8, r))
    p.append(rect(98, 54, 16, 36, 8, "none"))
    p.append(rect_fill(14, 58, 100, 28, 10, r))
    p.append(rect_fill(14, 78, 100, 8, 4, rs))
    p.append(rect(14, 58, 100, 28, 10, "none"))
    p.append(line(52, 64, 52, 80, OUTLINE))
    p.append(line(76, 64, 76, 80, OUTLINE))
    p.append(legs(24, 104, 86, 110))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 2 recliner
def recliner():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(30, 14, 60, 44, 12, g))
    p.append(rect_fill(36, 14, 48, 12, 6, gl))
    p.append(rect_fill(30, 44, 60, 14, 6, gs))
    p.append(light_line(38, 32, 52, 32, gl, sw=7))
    p.append(rect(30, 14, 60, 44, 12, "none"))
    p.append(rect_fill(20, 54, 14, 28, 7, g))
    p.append(rect(20, 54, 14, 28, 7, "none"))
    p.append(rect_fill(82, 54, 14, 28, 7, g))
    p.append(rect(82, 54, 14, 28, 7, "none"))
    p.append(rect_fill(20, 58, 80, 24, 10, g))
    p.append(rect_fill(20, 74, 80, 8, 4, gs))
    p.append(rect(20, 58, 80, 24, 10, "none"))
    # apoio de pés estendido para a frente
    p.append(rect_fill(92, 78, 24, 14, 6, g))
    p.append(rect(92, 78, 24, 14, 6, "none", sw=4))
    p.append(line(100, 66, 110, 58, OUTLINE))
    p.append(circ_fill(110, 58, 5, OUTLINE))
    p.append(legs(28, 84, 82, 110))
    p.append(spark(16, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 3 loveseat
def loveseat():
    q, qs, ql = FAM["rosa"]
    p = []
    p.append(rect_fill(22, 26, 84, 40, 12, q))
    p.append(rect_fill(22, 56, 84, 10, 5, qs))
    p.append(light_line(30, 34, 46, 34, ql, sw=7))
    p.append(rect(22, 26, 84, 40, 12, "none"))
    p.append(rect_fill(14, 60, 16, 30, 8, q))
    p.append(rect(14, 60, 16, 30, 8, "none"))
    p.append(rect_fill(98, 60, 16, 30, 8, q))
    p.append(rect(98, 60, 16, 30, 8, "none"))
    p.append(rect_fill(14, 64, 100, 26, 10, q))
    p.append(rect_fill(14, 82, 100, 8, 4, qs))
    p.append(rect(14, 64, 100, 26, 10, "none"))
    p.append(line(64, 70, 64, 84, OUTLINE))
    p.append(legs(24, 104, 90, 110))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 4 ottoman
def ottoman():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(28, 48, 72, 14, 7, c))
    p.append(rect(28, 48, 72, 14, 7, "none", sw=4))
    p.append(rect_fill(22, 56, 84, 36, 16, c))
    p.append(rect_fill(22, 80, 84, 12, 6, cs))
    p.append(light_line(30, 64, 48, 64, cl, sw=7))
    p.append(rect(22, 56, 84, 36, 16, "none"))
    p.append(circ_fill(48, 66, 4, OUTLINE))
    p.append(circ_fill(80, 66, 4, OUTLINE))
    p.append(legs(30, 98, 92, 104))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 side-table
def side_table():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(ell_fill(64, 32, 40, 12, o))
    p.append(ell_fill(64, 38, 40, 6, o_s))
    p.append(light_line(36, 28, 52, 26, o_l, sw=6))
    p.append(ell(64, 32, 40, 12, "none"))
    p.append(rect_fill(60, 44, 8, 52, 4, NEUTRAL_DARK))
    p.append(rect(60, 44, 8, 52, 4, "none", sw=4))
    p.append(ell_fill(64, 102, 30, 8, NEUTRAL_MID))
    p.append(ell(64, 102, 30, 8, "none", sw=4))
    p.append(spark(110, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 6 coffee-table
def coffee_table():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(12, 50, 104, 14, 7, g))
    p.append(rect_fill(12, 58, 104, 6, 3, gs))
    p.append(light_line(20, 55, 38, 55, gl, sw=6))
    p.append(rect(12, 50, 104, 14, 7, "none"))
    p.append(rect_fill(20, 64, 10, 36, 4, g))
    p.append(rect(20, 64, 10, 36, 4, "none", sw=4))
    p.append(rect_fill(98, 64, 10, 36, 4, g))
    p.append(rect(98, 64, 10, 36, 4, "none", sw=4))
    p.append(rect_fill(22, 84, 84, 10, 5, g))
    p.append(rect(22, 84, 84, 10, 5, "none", sw=4))
    p.append(spark(112, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 7 dining-table
def dining_table():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(10, 42, 108, 14, 7, g))
    p.append(rect_fill(10, 50, 108, 6, 3, gs))
    p.append(light_line(18, 47, 36, 47, gl, sw=6))
    p.append(rect(10, 42, 108, 14, 7, "none"))
    p.append(rect_fill(18, 56, 10, 54, 5, g))
    p.append(rect(18, 56, 10, 54, 5, "none", sw=4))
    p.append(rect_fill(100, 56, 10, 54, 5, g))
    p.append(rect(100, 56, 10, 54, 5, "none", sw=4))
    # vela de centro de mesa
    p.append(rect_fill(60, 28, 8, 14, 3, WHITE))
    p.append(rect(60, 28, 8, 14, 3, "none", sw=4))
    p.append(circ_fill(64, 22, 4, FAM["amarelo"][0]))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 8 nightstand
def nightstand():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(34, 32, 60, 66, 8, b))
    p.append(rect_fill(34, 84, 60, 14, 6, bs))
    p.append(light_line(42, 40, 56, 40, bl, sw=6))
    p.append(rect(34, 32, 60, 66, 8, "none"))
    p.append(line(34, 64, 94, 64, OUTLINE))
    p.append(circ_fill(64, 48, 5, OUTLINE))
    p.append(circ_fill(64, 80, 5, OUTLINE))
    p.append(legs(42, 86, 98, 112))
    p.append(spark(112, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 9 dresser
def dresser():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 28, 96, 74, 10, r))
    p.append(rect_fill(16, 88, 96, 14, 7, rs))
    p.append(light_line(24, 36, 40, 36, rl, sw=6))
    p.append(rect(16, 28, 96, 74, 10, "none"))
    p.append(line(16, 52, 112, 52, OUTLINE))
    p.append(line(16, 76, 112, 76, OUTLINE))
    p.append(circ_fill(64, 40, 5, OUTLINE))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(circ_fill(64, 88, 5, OUTLINE))
    p.append(legs(26, 102, 102, 112))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 10 wardrobe
def wardrobe():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(24, 10, 80, 10, 5, o))
    p.append(rect(24, 10, 80, 10, 5, "none", sw=4))
    p.append(rect_fill(28, 20, 72, 90, 8, o))
    p.append(rect_fill(28, 96, 72, 14, 6, o_s))
    p.append(light_line(36, 28, 50, 28, o_l, sw=6))
    p.append(rect(28, 20, 72, 90, 8, "none"))
    p.append(line(64, 20, 64, 110, OUTLINE))
    p.append(circ_fill(58, 66, 5, OUTLINE))
    p.append(circ_fill(70, 66, 5, OUTLINE))
    p.append(legs(36, 92, 110, 118))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 11 closet
def closet():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(22, 12, 84, 100, 8, c))
    p.append(rect_fill(30, 20, 68, 92, 6, WHITE))
    p.append(rect(30, 20, 68, 92, 6, "none", sw=4))
    p.append(rect(22, 12, 84, 100, 8, "none"))
    p.append(line(34, 34, 94, 34, OUTLINE))
    for x, col in [(36, v), (56, g), (76, a)]:
        p.append(line(x + 7, 34, x + 7, 38, OUTLINE))
        p.append(rect_fill(x, 38, 14, 20, 4, col))
        p.append(rect(x, 38, 14, 20, 4, "none", sw=4))
    p.append(line(30, 72, 98, 72, OUTLINE))
    p.append(rect_fill(36, 60, 18, 12, 4, FAM["roxo"][0]))
    p.append(rect(36, 60, 18, 12, 4, "none", sw=4))
    p.append(rect_fill(62, 60, 18, 12, 4, FAM["rosa"][0]))
    p.append(rect(62, 60, 18, 12, 4, "none", sw=4))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 12 chest
def chest():
    v, vs, vl = FAM["vermelho"]
    p = []
    d_lid = "M 24 62 A 40 26 0 0 1 104 62 Z"
    p.append(path_fill(d_lid, v))
    p.append(light_line(36, 44, 50, 38, vl, sw=6))
    p.append(path(d_lid, "none"))
    p.append(rect_fill(24, 62, 80, 46, 8, v))
    p.append(rect_fill(24, 94, 80, 14, 6, vs))
    p.append(rect(24, 62, 80, 46, 8, "none"))
    p.append(line(44, 40, 44, 108, OUTLINE))
    p.append(line(84, 40, 84, 108, OUTLINE))
    p.append(rect_fill(58, 58, 12, 14, 3, FAM["amarelo"][0]))
    p.append(rect(58, 58, 12, 14, 3, "none", sw=4))
    p.append(circ_fill(64, 65, 3, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 13 trunk
def trunk():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(20, 44, 88, 58, 10, g))
    p.append(rect_fill(20, 88, 88, 14, 7, gs))
    p.append(light_line(28, 52, 44, 52, gl, sw=6))
    p.append(rect(20, 44, 88, 58, 10, "none"))
    p.append(line(20, 66, 108, 66, OUTLINE))
    p.append(rect_fill(36, 44, 10, 58, 4, NEUTRAL_DARK))
    p.append(rect(36, 44, 10, 58, 4, "none", sw=4))
    p.append(rect_fill(82, 44, 10, 58, 4, NEUTRAL_DARK))
    p.append(rect(82, 44, 10, 58, 4, "none", sw=4))
    p.append(path("M 54 44 Q 64 34 74 44", "none", sw=4))
    for cx, cy in [(28, 52), (100, 52), (28, 94), (100, 94)]:
        p.append(circ_fill(cx, cy, 3, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 14 cabinet
def cabinet():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(28, 10, 72, 10, 5, b))
    p.append(rect(28, 10, 72, 10, 5, "none", sw=4))
    p.append(rect_fill(32, 20, 64, 86, 8, b))
    p.append(rect_fill(32, 92, 64, 14, 6, bs))
    p.append(light_line(40, 28, 54, 28, bl, sw=6))
    p.append(rect(32, 20, 64, 86, 8, "none"))
    # portas de vidro
    p.append(rect_fill(38, 28, 22, 52, 4, bl))
    p.append(rect(38, 28, 22, 52, 4, "none", sw=4))
    p.append(rect_fill(68, 28, 22, 52, 4, bl))
    p.append(rect(68, 28, 22, 52, 4, "none", sw=4))
    p.append(circ_fill(58, 58, 4, OUTLINE))
    p.append(circ_fill(70, 58, 4, OUTLINE))
    p.append(legs(40, 88, 106, 116))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 15 hutch
def hutch():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(30, 10, 68, 46, 8, a))
    p.append(rect_fill(38, 18, 24, 30, 4, WHITE))
    p.append(rect(38, 18, 24, 30, 4, "none", sw=4))
    p.append(rect_fill(66, 18, 24, 30, 4, WHITE))
    p.append(rect(66, 18, 24, 30, 4, "none", sw=4))
    p.append(light_line(36, 14, 48, 14, a_l, sw=5))
    p.append(rect(30, 10, 68, 46, 8, "none"))
    p.append(rect_fill(24, 56, 80, 10, 5, a))
    p.append(rect(24, 56, 80, 10, 5, "none", sw=4))
    p.append(rect_fill(24, 66, 80, 44, 8, a))
    p.append(rect_fill(24, 96, 80, 14, 6, a_s))
    p.append(rect(24, 66, 80, 44, 8, "none"))
    p.append(line(64, 66, 64, 110, OUTLINE))
    p.append(circ_fill(58, 88, 5, OUTLINE))
    p.append(circ_fill(70, 88, 5, OUTLINE))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 16 sideboard
def sideboard():
    q, qs, ql = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # vasinho sobre o móvel
    p.append(path_fill("M 30 34 Q 26 44 30 50 L 40 50 Q 44 44 40 34 Z", c))
    p.append(path("M 30 34 Q 26 44 30 50 L 40 50 Q 44 44 40 34 Z", "none", sw=4))
    p.append(line(35, 32, 35, 36, OUTLINE))
    p.append(circ_fill(35, 28, 4, a))
    # pilha de livros
    p.append(rect_fill(84, 38, 22, 12, 3, g))
    p.append(rect(84, 38, 22, 12, 3, "none", sw=4))
    p.append(rect_fill(86, 28, 18, 10, 3, b))
    p.append(rect(86, 28, 18, 10, 3, "none", sw=4))
    p.append(rect_fill(14, 50, 100, 42, 8, q))
    p.append(rect_fill(14, 80, 100, 12, 6, qs))
    p.append(light_line(22, 58, 38, 58, ql, sw=6))
    p.append(rect(14, 50, 100, 42, 8, "none"))
    p.append(line(47, 50, 47, 92, OUTLINE))
    p.append(line(81, 50, 81, 92, OUTLINE))
    p.append(circ_fill(41, 71, 4, OUTLINE))
    p.append(circ_fill(75, 71, 4, OUTLINE))
    p.append(circ_fill(107, 71, 4, OUTLINE))
    p.append(legs(24, 104, 92, 110))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 17 credenza
def credenza():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(14, 48, 100, 44, 8, c))
    p.append(rect_fill(14, 78, 100, 14, 6, cs))
    p.append(light_line(22, 56, 38, 56, cl, sw=6))
    p.append(rect(14, 48, 100, 44, 8, "none"))
    p.append(line(47, 48, 47, 92, OUTLINE))
    p.append(line(81, 48, 81, 92, OUTLINE))
    # puxador comprido central (porta de correr)
    p.append(rect_fill(52, 66, 24, 6, 3, WHITE))
    p.append(rect(52, 66, 24, 6, 3, "none", sw=4))
    p.append(line(24, 92, 24, 112, OUTLINE))
    p.append(line(52, 92, 52, 112, OUTLINE, sw=4))
    p.append(line(76, 92, 76, 112, OUTLINE, sw=4))
    p.append(line(104, 92, 104, 112, OUTLINE))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 18 bookcase
def bookcase():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(26, 16, 76, 98, 8, o))
    p.append(rect_fill(26, 100, 76, 14, 6, o_s))
    p.append(light_line(34, 24, 48, 24, o_l, sw=6))
    p.append(rect(26, 16, 76, 98, 8, "none"))
    p.append(line(26, 48, 102, 48, OUTLINE))
    p.append(line(26, 76, 102, 76, OUTLINE))
    for x, w, col in [(32, 10, v), (44, 8, b), (54, 10, g)]:
        p.append(rect_fill(x, 28, w, 20, 3, col))
        p.append(rect(x, 28, w, 20, 3, "none", sw=4))
    for x, w, col in [(32, 10, g), (44, 8, v), (54, 10, b)]:
        p.append(rect_fill(x, 56, w, 20, 3, col))
        p.append(rect(x, 56, w, 20, 3, "none", sw=4))
    p.append(rect_fill(68, 66, 28, 10, 3, a))
    p.append(rect(68, 66, 28, 10, 3, "none", sw=4))
    for x, w, col in [(32, 10, b), (44, 10, a), (56, 8, v)]:
        p.append(rect_fill(x, 86, w, 14, 3, col))
        p.append(rect(x, 86, w, 14, 3, "none", sw=4))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 19 shelf
def shelf():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(28, 36, 10, 20, 3, v))
    p.append(rect(28, 36, 10, 20, 3, "none", sw=4))
    p.append(rect_fill(40, 40, 10, 16, 3, b))
    p.append(rect(40, 40, 10, 16, 3, "none", sw=4))
    p.append(rect_fill(82, 44, 16, 12, 3, g))
    p.append(rect(82, 44, 16, 12, 3, "none", sw=4))
    p.append(circ_fill(86, 38, 5, g))
    p.append(circ_fill(94, 38, 5, g))
    p.append(circ_fill(90, 34, 5, g))
    p.append(rect_fill(16, 56, 96, 12, 6, o))
    p.append(rect_fill(16, 62, 96, 6, 3, o_s))
    p.append(rect(16, 56, 96, 12, 6, "none"))
    p.append(polygon("30,68 46,68 30,86", NEUTRAL_DARK, sw=4))
    p.append(polygon("98,68 82,68 98,86", NEUTRAL_DARK, sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 20 wall-shelf
def wall_shelf():
    g, gs, gl = FAM["verde"]
    q, qs, ql = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(path_fill("M 34 26 Q 30 34 34 40 L 42 40 Q 46 34 42 26 Z", q))
    p.append(path("M 34 26 Q 30 34 34 40 L 42 40 Q 46 34 42 26 Z", "none", sw=4))
    p.append(rect_fill(64, 24, 10, 16, 3, a))
    p.append(rect(64, 24, 10, 16, 3, "none", sw=4))
    p.append(rect_fill(76, 28, 10, 12, 3, v))
    p.append(rect(76, 28, 10, 12, 3, "none", sw=4))
    p.append(rect_fill(20, 40, 88, 10, 5, g))
    p.append(rect(20, 40, 88, 10, 5, "none", sw=4))
    p.append(line(30, 50, 30, 60, OUTLINE))
    p.append(line(98, 50, 98, 60, OUTLINE))
    p.append(rect_fill(56, 72, 16, 12, 3, o))
    p.append(rect(56, 72, 16, 12, 3, "none", sw=4))
    p.append(circ_fill(60, 68, 5, g))
    p.append(circ_fill(68, 68, 5, g))
    p.append(circ_fill(64, 64, 5, g))
    p.append(rect_fill(28, 84, 72, 10, 5, g))
    p.append(rect(28, 84, 72, 10, 5, "none", sw=4))
    p.append(line(38, 94, 38, 104, OUTLINE))
    p.append(line(90, 94, 90, 104, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 21 floor-lamp
def floor_lamp():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 40 12 H 88 L 98 48 H 30 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 30 38 H 98 L 94 48 H 34 Z", a_s))
    p.append(light_line(46, 20, 60, 20, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(60, 48, 8, 52, 4, NEUTRAL_DARK))
    p.append(rect(60, 48, 8, 52, 4, "none", sw=4))
    p.append(ell_fill(64, 106, 26, 7, NEUTRAL_MID))
    p.append(ell(64, 106, 26, 7, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 22 table-lamp
def table_lamp():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 38 18 H 90 L 98 50 H 30 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 30 40 H 98 L 94 50 H 34 Z", cs))
    p.append(light_line(44, 26, 58, 26, cl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(60, 50, 8, 40, 4, NEUTRAL_DARK))
    p.append(rect(60, 50, 8, 40, 4, "none", sw=4))
    p.append(rect_fill(40, 90, 48, 14, 7, a))
    p.append(rect(40, 90, 48, 14, 7, "none"))
    p.append(spark(112, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 23 chandelier
def chandelier():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 8, 64, 26, OUTLINE))
    p.append(rect_fill(59, 26, 10, 14, 3, WHITE))
    p.append(rect(59, 26, 10, 14, 3, "none", sw=4))
    p.append(circ_fill(64, 20, 4, a))
    p.append(rect_fill(60, 40, 8, 34, 4, NEUTRAL_DARK))
    p.append(rect(60, 40, 8, 34, 4, "none", sw=4))
    p.append(double_path("M 64 44 Q 40 48 30 62", a, w=8, ow=18))
    p.append(double_path("M 64 44 Q 88 48 98 62", a, w=8, ow=18))
    p.append(rect_fill(24, 46, 10, 16, 3, WHITE))
    p.append(rect(24, 46, 10, 16, 3, "none", sw=4))
    p.append(circ_fill(29, 40, 5, a))
    p.append(circ(29, 40, 5, a, sw=4))
    p.append(rect_fill(94, 46, 10, 16, 3, WHITE))
    p.append(rect(94, 46, 10, 16, 3, "none", sw=4))
    p.append(circ_fill(99, 40, 5, a))
    p.append(circ(99, 40, 5, a, sw=4))
    p.append(rect_fill(59, 74, 10, 16, 3, WHITE))
    p.append(rect(59, 74, 10, 16, 3, "none", sw=4))
    p.append(circ_fill(64, 68, 4, a))
    p.append(line(64, 90, 64, 98, OUTLINE))
    p.append(circ_fill(64, 104, 6, a))
    p.append(circ(64, 104, 6, a, sw=4))
    p.append(spark_no_stroke(44, 76, 5))
    p.append(spark_no_stroke(84, 76, 5))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 24 sconce
def sconce():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(28, 30, 14, 64, 6, NEUTRAL_DARK))
    p.append(rect(28, 30, 14, 64, 6, "none", sw=4))
    p.append(double_path("M 42 62 Q 64 62 70 48", o, w=6, ow=16))
    d = "M 56 18 H 84 L 90 44 H 50 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 50 36 H 90 L 87 44 H 53 Z", a_s))
    p.append(light_line(62, 24, 72, 24, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(line(70, 44, 70, 48, OUTLINE))
    p.append(circ_fill(70, 54, 6, a))
    p.append(circ(70, 54, 6, a, sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 25 candle-holder
def candle_holder():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 64 4 Q 70 12 64 16 Q 58 12 64 4 Z", a))
    p.append(path("M 64 4 Q 70 12 64 16 Q 58 12 64 4 Z", a, sw=4))
    p.append(line(64, 16, 64, 20, OUTLINE))
    p.append(rect_fill(58, 20, 12, 36, 4, WHITE))
    p.append(rect(58, 20, 12, 36, 4, "none", sw=4))
    p.append(ell_fill(64, 60, 22, 6, v))
    p.append(ell(64, 60, 22, 6, "none", sw=4))
    p.append(rect_fill(60, 66, 8, 28, 4, NEUTRAL_DARK))
    p.append(rect(60, 66, 8, 28, 4, "none", sw=4))
    p.append(ell_fill(64, 100, 28, 7, v))
    p.append(ell(64, 100, 28, 7, "none", sw=4))
    p.append(spark(110, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 26 vase
def vase():
    q, qs, ql = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(58, 28, 50, 14, OUTLINE))
    p.append(line(64, 28, 64, 12, OUTLINE))
    p.append(line(70, 28, 78, 14, OUTLINE))
    p.append(circ_fill(50, 12, 6, a))
    p.append(circ(50, 12, 6, a, sw=4))
    p.append(circ_fill(64, 10, 6, v))
    p.append(circ(64, 10, 6, v, sw=4))
    p.append(circ_fill(78, 12, 6, c))
    p.append(circ(78, 12, 6, c, sw=4))
    d = "M 54 26 H 74 Q 74 40 82 52 Q 90 66 84 82 Q 78 100 70 104 H 58 Q 50 100 44 82 Q 38 66 46 52 Q 54 40 54 26 Z"
    p.append(path_fill(d, q))
    p.append(path_fill("M 70 104 H 58 Q 50 100 44 82 Q 38 66 46 52 L 56 52 Q 50 66 54 82 Q 58 96 62 104 Z", qs))
    p.append(light_line(56, 36, 62, 48, ql, sw=6))
    p.append(path(d, "none"))
    p.append(spark(16, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 27 planter
def planter():
    g, gs, gl = FAM["verde"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(path_fill("M 64 52 Q 50 30 40 26 Q 48 48 64 52 Z", g))
    p.append(path("M 64 52 Q 50 30 40 26 Q 48 48 64 52 Z", g, sw=4))
    p.append(path_fill("M 64 52 Q 78 30 88 26 Q 80 48 64 52 Z", g))
    p.append(path("M 64 52 Q 78 30 88 26 Q 80 48 64 52 Z", g, sw=4))
    p.append(path_fill("M 64 52 Q 56 26 64 12 Q 72 26 64 52 Z", gl))
    p.append(path("M 64 52 Q 56 26 64 12 Q 72 26 64 52 Z", gl, sw=4))
    d = "M 38 52 H 90 L 84 100 H 44 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 44 84 H 84 L 82 100 H 46 Z", o_s))
    p.append(light_line(46, 60, 58, 60, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(34, 48, 60, 12, 6, o))
    p.append(rect(34, 48, 60, 12, 6, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 28 picture-frame
def picture_frame():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(24, 14, 80, 100, 8, b))
    p.append(rect_fill(24, 100, 80, 14, 6, bs))
    p.append(rect(24, 14, 80, 100, 8, "none"))
    p.append(rect_fill(34, 24, 60, 80, 4, WHITE))
    p.append(rect(34, 24, 60, 80, 4, "none", sw=4))
    p.append(circ_fill(78, 40, 8, a))
    p.append(circ(78, 40, 8, a, sw=4))
    p.append(polygon("34,104 54,70 70,104", g, sw=4))
    p.append(polygon("58,104 78,66 94,104", c, sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 29 poster
def poster():
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(30, 12, 68, 104, 6, r))
    p.append(rect_fill(30, 100, 68, 16, 4, rs))
    p.append(light_line(38, 20, 52, 20, rl, sw=6))
    p.append(rect(30, 12, 68, 104, 6, "none"))
    p.append(rect_fill(38, 22, 52, 14, 4, WHITE))
    p.append(rect(38, 22, 52, 14, 4, "none", sw=4))
    d, _pts = star5_path(64, 62, 18, 8)
    p.append(path(d, a, sw=4))
    p.append(rect_fill(42, 86, 44, 6, 3, WHITE))
    p.append(rect_fill(48, 98, 32, 6, 3, WHITE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 30 wall-clock
def wall_clock():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 50, a))
    p.append(shadow_cap_circle(64, 64, 50, 84, a_s))
    p.append(light_line(34, 42, 50, 28, a_l, sw=10))
    p.append(circ(64, 64, 50, "none"))
    p.append(circ_fill(64, 64, 40, WHITE))
    p.append(circ(64, 64, 40, "none", sw=4))
    p.append(line(64, 28, 64, 34, OUTLINE))
    p.append(line(64, 94, 64, 100, OUTLINE))
    p.append(line(28, 64, 34, 64, OUTLINE))
    p.append(line(94, 64, 100, 64, OUTLINE))
    p.append(line(64, 64, 64, 40, OUTLINE, sw=5))
    p.append(line(64, 64, 82, 70, OUTLINE, sw=5))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 31 grandfather-clock
def grandfather_clock():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(38, 10, 52, 104, 8, o))
    p.append(rect_fill(38, 96, 52, 18, 6, o_s))
    p.append(light_line(46, 18, 58, 18, o_l, sw=6))
    p.append(rect(38, 10, 52, 104, 8, "none"))
    p.append(circ_fill(64, 36, 16, WHITE))
    p.append(circ(64, 36, 16, "none", sw=4))
    p.append(line(64, 36, 64, 26, OUTLINE))
    p.append(line(64, 36, 72, 40, OUTLINE))
    p.append(rect_fill(48, 58, 32, 44, 4, WHITE))
    p.append(rect(48, 58, 32, 44, 4, "none", sw=4))
    p.append(line(64, 58, 64, 88, OUTLINE))
    p.append(circ_fill(64, 92, 8, a))
    p.append(circ(64, 92, 8, a, sw=4))
    p.append(rect_fill(34, 108, 60, 8, 4, o))
    p.append(rect(34, 108, 60, 8, 4, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 32 cuckoo-clock
def cuckoo_clock():
    g, gs, gl = FAM["verde"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    d = "M 30 52 L 64 20 L 98 52 V 100 H 30 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 30 84 H 98 V 100 H 30 Z", gs))
    p.append(light_line(40, 40, 52, 30, gl, sw=6))
    p.append(path(d, "none"))
    d_roof = "M 26 56 L 64 18 L 102 56 L 96 62 L 64 28 L 32 62 Z"
    p.append(path_fill(d_roof, o))
    p.append(path(d_roof, "none", sw=4))
    p.append(circ_fill(64, 58, 16, WHITE))
    p.append(circ(64, 58, 16, "none", sw=4))
    p.append(line(64, 58, 64, 48, OUTLINE))
    p.append(line(64, 58, 72, 62, OUTLINE))
    p.append(rect_fill(56, 80, 16, 20, 4, NEUTRAL_DARK))
    p.append(rect(56, 80, 16, 20, 4, "none", sw=4))
    p.append(circ_fill(64, 90, 3, FAM["amarelo"][0]))
    p.append(line(44, 100, 44, 112, OUTLINE))
    p.append(circ_fill(44, 116, 4, OUTLINE))
    p.append(line(84, 100, 84, 112, OUTLINE))
    p.append(circ_fill(84, 116, 4, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 33 rug
def rug():
    q, qs, ql = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # franja nas duas pontas
    for y in (58, 67, 76):
        p.append(line(8, y, 12, y, OUTLINE))
        p.append(line(116, y, 120, y, OUTLINE))
    p.append(rect_fill(12, 52, 104, 30, 10, q))
    p.append(rect_fill(12, 74, 104, 8, 4, qs))
    p.append(light_line(20, 58, 40, 58, ql, sw=6))
    p.append(rect(12, 52, 104, 30, 10, "none"))
    p.append(rect(22, 58, 84, 18, 6, "none", sw=4))
    p.append(circ_fill(64, 67, 7, WHITE))
    p.append(circ(64, 67, 7, "none", sw=4))
    p.append(polygon("64,58 72,67 64,76 56,67", a, sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 34 carpet
def carpet():
    v, vs, vl = FAM["vermelho"]
    p = []
    # parte desenrolada, saindo da base do rolo
    p.append(rect_fill(36, 80, 80, 16, 4, v))
    p.append(rect_fill(36, 90, 80, 6, 3, vs))
    p.append(light_line(52, 84, 68, 84, vl, sw=5))
    p.append(rect(36, 80, 80, 16, 4, "none", sw=4))
    p.append(line(58, 80, 58, 96, OUTLINE))
    p.append(line(80, 80, 80, 96, OUTLINE))
    p.append(line(102, 80, 102, 96, OUTLINE))
    # rolo grande à esquerda, com espiral
    p.append(ell_fill(36, 70, 22, 20, v))
    p.append(ell(36, 70, 22, 20, "none"))
    p.append(ell_fill(36, 70, 11, 10, WHITE))
    p.append(ell(36, 70, 11, 10, "none", sw=4))
    p.append(circ_fill(36, 70, 4, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 35 curtain
def curtain():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(50, 26, 28, 70, 4, NEUTRAL_LIGHT))
    p.append(rect(50, 26, 28, 70, 4, "none", sw=4))
    p.append(line(14, 22, 114, 22, OUTLINE))
    p.append(circ_fill(14, 22, 5, OUTLINE))
    p.append(circ_fill(114, 22, 5, OUTLINE))
    d_l = "M 20 26 H 52 V 100 Q 46 106 40 100 Q 34 106 28 100 Q 22 106 20 100 Z"
    p.append(path_fill(d_l, c))
    p.append(path_fill("M 20 84 H 52 V 100 Q 46 106 40 100 Q 34 106 28 100 Q 22 106 20 100 Z", cs))
    p.append(light_line(28, 34, 28, 60, cl, sw=6))
    p.append(path(d_l, "none"))
    d_r = "M 76 26 H 108 V 100 Q 106 106 100 100 Q 94 106 88 100 Q 82 106 76 100 Z"
    p.append(path_fill(d_r, c))
    p.append(path_fill("M 76 84 H 108 V 100 Q 106 106 100 100 Q 94 106 88 100 Q 82 106 76 100 Z", cs))
    p.append(light_line(100, 34, 100, 60, cl, sw=6))
    p.append(path(d_r, "none"))
    p.append(rect_fill(24, 62, 24, 8, 4, a))
    p.append(rect(24, 62, 24, 8, 4, "none", sw=4))
    p.append(rect_fill(80, 62, 24, 8, 4, a))
    p.append(rect(80, 62, 24, 8, 4, "none", sw=4))
    p.append(spark(114, 112, 5))
    return "".join(p)


# ---------------------------------------------------------------- 36 blinds
def blinds():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(26, 14, 76, 96, 8, b))
    p.append(rect_fill(26, 96, 76, 14, 6, bs))
    p.append(rect(26, 14, 76, 96, 8, "none"))
    for y in (28, 40, 52, 64, 76, 88):
        p.append(rect_fill(32, y - 4, 64, 8, 4, WHITE))
        p.append(rect(32, y - 4, 64, 8, 4, "none", sw=4))
    p.append(line(88, 14, 88, 110, OUTLINE))
    p.append(circ_fill(88, 114, 4, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 37 pillow
def pillow():
    q, qs, ql = FAM["rosa"]
    p = []
    d = "M 24 34 Q 64 22 104 34 Q 116 64 104 94 Q 64 106 24 94 Q 12 64 24 34 Z"
    p.append(path_fill(d, q))
    p.append(path_fill("M 24 94 Q 64 106 104 94 L 104 84 Q 64 96 24 84 Z", qs))
    p.append(light_line(36, 40, 52, 34, ql, sw=6))
    p.append(path(d, "none"))
    d_seam = "M 30 42 Q 64 32 98 42 Q 106 64 98 86 Q 64 96 30 86 Q 22 64 30 42 Z"
    p.append(path(d_seam, "none", sw=4))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 38 cushion
def cushion():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(20, 28, 88, 72, 14, r))
    p.append(rect_fill(20, 86, 88, 14, 7, rs))
    p.append(light_line(28, 36, 44, 36, rl, sw=6))
    p.append(rect(20, 28, 88, 72, 14, "none"))
    p.append(rect(28, 36, 72, 56, 10, "none", sw=4))
    for cx, cy in [(42, 52), (86, 52), (42, 76), (86, 76)]:
        p.append(circ_fill(cx, cy, 4, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 39 blanket
def blanket():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for y, fam in [(30, (b, bs)), (54, (g, gs)), (78, (a, a_s))]:
        col, sh = fam
        p.append(rect_fill(20, y, 88, 22, 8, col))
        p.append(rect_fill(20, y + 14, 88, 8, 4, sh))
        p.append(rect(20, y, 88, 22, 8, "none"))
        p.append(line(20, y + 7, 108, y + 7, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 40 throw
def throw():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(30, 20, 68, 80, 10, g))
    p.append(rect_fill(30, 84, 68, 16, 8, gs))
    p.append(light_line(38, 28, 52, 28, gl, sw=6))
    p.append(rect(30, 20, 68, 80, 10, "none"))
    p.append(line(30, 44, 98, 44, OUTLINE))
    p.append(line(30, 58, 98, 58, OUTLINE))
    p.append(path("M 30 100 Q 38 108 46 100 Q 54 108 62 100 Q 70 108 78 100 Q 86 108 94 100",
                  "none", sw=4))
    for x in (34, 46, 58, 70, 82, 94):
        p.append(line(x, 100, x, 108, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 41 mattress
def mattress():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(12, 52, 104, 34, 12, c))
    p.append(rect_fill(12, 76, 104, 10, 5, cs))
    p.append(light_line(20, 58, 38, 58, cl, sw=6))
    p.append(rect(12, 52, 104, 34, 12, "none"))
    p.append(rect(20, 58, 88, 22, 8, "none", sw=4))
    for cx in (36, 64, 92):
        p.append(circ_fill(cx, 69, 4, OUTLINE))
    p.append(rect_fill(12, 64, 6, 10, 3, NEUTRAL_DARK))
    p.append(rect(12, 64, 6, 10, 3, "none", sw=4))
    p.append(rect_fill(110, 64, 6, 10, 3, NEUTRAL_DARK))
    p.append(rect(110, 64, 6, 10, 3, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 42 headboard
def headboard():
    o, o_s, o_l = FAM["laranja"]
    p = []
    d = "M 30 96 V 34 Q 30 14 50 14 H 78 Q 98 14 98 34 V 96 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 30 80 H 98 V 96 H 30 Z", o_s))
    p.append(light_line(38, 24, 52, 24, o_l, sw=6))
    p.append(path(d, "none"))
    for x in (48, 64, 80):
        p.append(line(x, 20, x, 96, OUTLINE))
    for cx, cy in [(56, 44), (72, 44), (56, 66), (72, 66)]:
        p.append(circ_fill(cx, cy, 4, OUTLINE))
    p.append(rect_fill(24, 96, 80, 12, 6, o))
    p.append(rect(24, 96, 80, 12, 6, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 43 bed-frame
def bed_frame():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(22, 16, 7, v))
    p.append(circ(22, 16, 7, v, sw=4))
    p.append(circ_fill(106, 16, 7, v))
    p.append(circ(106, 16, 7, v, sw=4))
    p.append(rect_fill(16, 20, 12, 88, 6, v))
    p.append(rect(16, 20, 12, 88, 6, "none"))
    p.append(rect_fill(100, 20, 12, 88, 6, v))
    p.append(rect(100, 20, 12, 88, 6, "none"))
    p.append(rect_fill(28, 34, 72, 14, 6, v))
    p.append(rect(28, 34, 72, 14, 6, "none", sw=4))
    p.append(rect_fill(28, 44, 72, 12, 6, WHITE))
    p.append(rect(28, 44, 72, 12, 6, "none", sw=4))
    p.append(rect_fill(28, 56, 72, 10, 5, v))
    p.append(rect(28, 56, 72, 10, 5, "none", sw=4))
    p.append(rect_fill(28, 74, 72, 14, 6, v))
    p.append(rect(28, 74, 72, 14, 6, "none", sw=4))
    for x in (40, 56, 72, 88):
        p.append(line(x, 66, x, 92, OUTLINE))
    p.append(legs(22, 106, 108, 116))
    p.append(spark(14, 112, 5))
    return "".join(p)


# ---------------------------------------------------------------- 44 bunk-bed
def bunk_bed():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    q, qs, ql = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(16, 14, 10, 100, 5, b))
    p.append(rect(16, 14, 10, 100, 5, "none"))
    p.append(rect_fill(102, 14, 10, 100, 5, b))
    p.append(rect(102, 14, 10, 100, 5, "none"))
    p.append(rect_fill(26, 24, 76, 14, 6, WHITE))
    p.append(rect(26, 24, 76, 14, 6, "none", sw=4))
    p.append(rect_fill(60, 24, 42, 14, 6, g))
    p.append(rect(60, 24, 42, 14, 6, "none", sw=4))
    p.append(rect_fill(30, 26, 16, 10, 4, a))
    p.append(rect(30, 26, 16, 10, 4, "none", sw=4))
    p.append(rect_fill(26, 42, 76, 8, 4, b))
    p.append(rect(26, 42, 76, 8, 4, "none", sw=4))
    p.append(rect_fill(26, 62, 76, 8, 4, b))
    p.append(rect(26, 62, 76, 8, 4, "none", sw=4))
    p.append(rect_fill(26, 74, 76, 14, 6, WHITE))
    p.append(rect(26, 74, 76, 14, 6, "none", sw=4))
    p.append(rect_fill(26, 74, 42, 14, 6, q))
    p.append(rect(26, 74, 42, 14, 6, "none", sw=4))
    p.append(rect_fill(30, 76, 16, 10, 4, a))
    p.append(rect(30, 76, 16, 10, 4, "none", sw=4))
    p.append(rect_fill(26, 92, 76, 8, 4, b))
    p.append(rect(26, 92, 76, 8, 4, "none", sw=4))
    # escada à direita (sem faísca: canto superior direito ocupado)
    p.append(line(106, 14, 106, 114, OUTLINE))
    p.append(line(118, 14, 118, 114, OUTLINE))
    for y in (30, 50, 70, 90):
        p.append(line(106, y, 118, y, OUTLINE))
    return "".join(p)


# ---------------------------------------------------------------- 45 crib
def crib():
    q, qs, ql = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 13, 5, a))
    p.append(circ(64, 13, 5, a, sw=4))
    p.append(line(64, 18, 64, 22, OUTLINE))
    p.append(rect_fill(20, 22, 88, 10, 5, q))
    p.append(rect(20, 22, 88, 10, 5, "none", sw=4))
    for x in (26, 38, 50, 62, 74, 86, 98):
        p.append(line(x, 32, x, 92, OUTLINE))
    p.append(rect_fill(28, 78, 72, 14, 6, WHITE))
    p.append(rect(28, 78, 72, 14, 6, "none", sw=4))
    p.append(rect_fill(20, 92, 88, 10, 5, q))
    p.append(rect(20, 92, 88, 10, 5, "none", sw=4))
    p.append(legs(28, 100, 102, 114))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 46 rocking-chair
def rocking_chair():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(34, 12, 44, 46, 10, g))
    p.append(rect_fill(34, 44, 44, 14, 6, gs))
    p.append(light_line(42, 20, 54, 20, gl, sw=6))
    p.append(rect(34, 12, 44, 46, 10, "none"))
    p.append(rect_fill(28, 58, 62, 16, 8, g))
    p.append(rect(28, 58, 62, 16, 8, "none"))
    p.append(rect_fill(72, 46, 32, 10, 5, g))
    p.append(rect(72, 46, 32, 10, 5, "none", sw=4))
    p.append(line(98, 56, 98, 78, OUTLINE))
    p.append(line(36, 74, 30, 96, OUTLINE))
    p.append(line(84, 74, 90, 96, OUTLINE))
    p.append(double_path("M 16 104 Q 64 118 112 104", g, w=8, ow=18))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 47 hammock
def hammock():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(line(20, 20, 20, 104, OUTLINE))
    p.append(line(108, 20, 108, 104, OUTLINE))
    p.append(circ_fill(20, 16, 6, g))
    p.append(circ(20, 16, 6, g, sw=4))
    p.append(circ_fill(108, 16, 6, g))
    p.append(circ(108, 16, 6, g, sw=4))
    p.append(line(20, 24, 44, 58, OUTLINE))
    p.append(line(108, 24, 84, 58, OUTLINE))
    d = "M 42 56 Q 64 100 86 56 Q 64 68 42 56 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 48 70 Q 64 94 80 70 Q 64 78 48 70 Z", a_s))
    p.append(light_line(48, 60, 56, 68, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(48, 58, 18, 10, 5, WHITE))
    p.append(rect(48, 58, 18, 10, 5, "none", sw=4))
    p.append(spark(64, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 48 swing
def swing():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(16, 14, 112, 14, OUTLINE))
    p.append(line(34, 14, 34, 92, OUTLINE))
    p.append(line(94, 14, 94, 92, OUTLINE))
    p.append(rect_fill(28, 52, 72, 26, 8, c))
    p.append(rect_fill(28, 70, 72, 8, 4, cs))
    p.append(light_line(36, 60, 50, 60, cl, sw=6))
    p.append(rect(28, 52, 72, 26, 8, "none"))
    p.append(rect_fill(22, 78, 84, 14, 7, c))
    p.append(rect_fill(22, 86, 84, 6, 3, cs))
    p.append(rect(22, 78, 84, 14, 7, "none"))
    p.append(spark(64, 110, 6))
    return "".join(p)


# ---------------------------------------------------------------- 49 bench
def bench():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(14, 56, 100, 14, 7, o))
    p.append(rect_fill(14, 64, 100, 6, 3, o_s))
    p.append(light_line(22, 61, 40, 61, o_l, sw=6))
    p.append(rect(14, 56, 100, 14, 7, "none"))
    p.append(rect_fill(22, 70, 10, 34, 4, o))
    p.append(rect(22, 70, 10, 34, 4, "none", sw=4))
    p.append(rect_fill(96, 70, 10, 34, 4, o))
    p.append(rect(96, 70, 10, 34, 4, "none", sw=4))
    p.append(line(32, 88, 96, 88, OUTLINE))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 50 stool
def stool():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(ell_fill(64, 36, 38, 12, v))
    p.append(ell_fill(64, 34, 28, 7, vl))
    p.append(ell(64, 36, 38, 12, "none"))
    p.append(line(44, 44, 34, 106, OUTLINE))
    p.append(line(84, 44, 94, 106, OUTLINE))
    p.append(line(52, 46, 48, 106, OUTLINE, sw=4))
    p.append(line(76, 46, 80, 106, OUTLINE, sw=4))
    p.append(ell(64, 88, 26, 7, "none", sw=4))
    p.append(spark(112, 16, 6))
    return "".join(p)


ICONS = [
    ("armchair", armchair), ("recliner", recliner), ("loveseat", loveseat),
    ("ottoman", ottoman), ("side-table", side_table),
    ("coffee-table", coffee_table), ("dining-table", dining_table),
    ("nightstand", nightstand), ("dresser", dresser), ("wardrobe", wardrobe),
    ("closet", closet), ("chest", chest), ("trunk", trunk),
    ("cabinet", cabinet), ("hutch", hutch), ("sideboard", sideboard),
    ("credenza", credenza), ("bookcase", bookcase), ("shelf", shelf),
    ("wall-shelf", wall_shelf), ("floor-lamp", floor_lamp),
    ("table-lamp", table_lamp), ("chandelier", chandelier),
    ("sconce", sconce), ("candle-holder", candle_holder), ("vase", vase),
    ("planter", planter), ("picture-frame", picture_frame),
    ("poster", poster), ("wall-clock", wall_clock),
    ("grandfather-clock", grandfather_clock),
    ("cuckoo-clock", cuckoo_clock), ("rug", rug), ("carpet", carpet),
    ("curtain", curtain), ("blinds", blinds), ("pillow", pillow),
    ("cushion", cushion), ("blanket", blanket), ("throw", throw),
    ("mattress", mattress), ("headboard", headboard),
    ("bed-frame", bed_frame), ("bunk-bed", bunk_bed), ("crib", crib),
    ("rocking-chair", rocking_chair), ("hammock", hammock),
    ("swing", swing), ("bench", bench), ("stool", stool),
]

if __name__ == "__main__":
    n = 0
    for name, fn in ICONS:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(ICONS)} gravados")
