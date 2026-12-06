#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de JARDIM E FAZENDA (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg
(sem sobrescrever arquivos existentes).
"""
import math
import os
import sys

sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)


def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("EXISTE, pulando:", name)
        return
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")


# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    """A faísca amarela (1 por ícone)."""
    return spark(cx, cy, s)


def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)


def eyes(y, dx, r=5):
    return eye(64 - dx, y, r) + eye(64 + dx, y, r)


def white_eyes(y, dx, r=5):
    """Olhos brancos com pupila (para rostos escuros)."""
    return (circ_fill(64 - dx, y, r, WHITE) + circ_fill(64 + dx, y, r, WHITE)
            + circ_fill(64 - dx, y, 2, OUTLINE) + circ_fill(64 + dx, y, 2, OUTLINE))


def head_circ(cx, cy, r, base, shadow, light):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]


def head_ell(cx, cy, rx, ry, base, shadow, light):
    d = (f"M {cx - rx} {cy} A {rx} {ry} 0 1 0 {cx + rx} {cy} "
         f"A {rx} {ry} 0 1 0 {cx - rx} {cy} Z")
    return [path_fill(d, base),
            path_fill(f"M {cx - rx * 0.72} {cy + ry * 0.45} "
                      f"A {rx * 0.72} {ry * 0.32} 0 0 0 {cx + rx * 0.72} "
                      f"{cy + ry * 0.45} Z", shadow),
            light_line(round(cx - rx * 0.55), round(cy - ry * 0.45),
                       round(cx - rx * 0.2), round(cy - ry * 0.7), light, sw=8),
            path(d, "none")]


def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def hex_pts(cx, cy, r):
    pts = []
    for i in range(6):
        a = math.radians(-90 + i * 60)
        pts.append(f"{round(cx + r * math.cos(a), 1)},"
                   f"{round(cy + r * math.sin(a), 1)}")
    return " ".join(pts)


# ------------------------------------------------------------- 1 watering-can
def watering_can():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    d = "M 30 54 H 86 V 96 Q 86 106 76 106 H 40 Q 30 106 30 96 Z"
    p = []
    p.append(path_fill(d, g))
    p.append(rect_fill(30, 88, 56, 18, 8, gs))
    p.append(light_line(40, 62, 54, 62, gl, sw=7))
    p.append(path(d, "none"))
    # bico + crivo
    p.append(double_path("M 32 66 L 16 40", c, w=10, ow=20))
    p.append(circ_fill(15, 34, 11, c))
    p.append(circ(15, 34, 11, "none"))
    p.append(circ_fill(11, 30, 2, OUTLINE))
    p.append(circ_fill(19, 30, 2, OUTLINE))
    p.append(circ_fill(15, 38, 2, OUTLINE))
    # alça
    p.append(double_path("M 86 62 Q 106 62 106 82 Q 106 100 88 100", g, w=10, ow=20))
    # gotas
    p.append(circ_fill(12, 54, 4, c))
    p.append(circ_fill(20, 62, 4, c))
    p.append(circ_fill(10, 68, 4, c))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 2 hose
def hose():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for r in (44, 30, 16):
        p.append(circ(58, 64, r, "none", sw=16, stroke=OUTLINE))
        p.append(circ(58, 64, r, "none", sw=10, stroke=c))
    p.append(path("M 34 40 A 34 34 0 0 1 58 30", "none", sw=4, stroke=cl))
    p.append(circ_fill(58, 64, 8, cs))
    p.append(circ(58, 64, 8, "none", sw=4))
    # bico
    p.append(rect(92, 22, 20, 16, 6, a))
    p.append(rect(110, 26, 10, 8, 3, a_s))
    p.append(sp(16, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 3 sprinkler
def sprinkler():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 30 112 L 38 88 H 90 L 98 112 Z"
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 34 100 H 94 L 98 112 H 30 Z", gs))
    p.append(light_line(44, 96, 56, 96, gl, sw=6))
    p.append(path(d, "none"))
    # tubo + bicos
    p.append(rect_fill(20, 64, 88, 14, 7, c))
    p.append(rect_fill(20, 72, 88, 6, 3, cs))
    p.append(light_line(28, 68, 44, 68, cl, sw=6))
    p.append(rect(20, 64, 88, 14, 7, "none"))
    for x in (34, 59, 84):
        p.append(rect(x, 54, 10, 12, 4, a, sw=4))
    # jatos de água
    p.append(double_path("M 39 54 Q 30 30 18 26", c, w=6, ow=12))
    p.append(double_path("M 64 54 Q 64 28 64 20", c, w=6, ow=12))
    p.append(double_path("M 89 54 Q 98 30 110 26", c, w=6, ow=12))
    p.append(circ_fill(18, 32, 4, c))
    p.append(circ_fill(64, 13, 4, c))
    p.append(circ_fill(110, 32, 4, c))
    p.append(sp(112, 106, 6))
    return "".join(p)


# ------------------------------------------------------------- 4 garden-fork
def garden_fork():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for x in (31, 49, 67, 85):
        p.append(rect_fill(x, 14, 12, 34, 5, NEUTRAL_MID))
    p.append(rect_fill(28, 46, 72, 12, 6, NEUTRAL_MID))
    p.append(rect_fill(58, 58, 12, 50, 6, o))
    p.append(rect_fill(58, 92, 12, 16, 6, o_s))
    p.append(light_line(62, 64, 62, 80, o_l, sw=5))
    for x in (31, 49, 67, 85):
        p.append(rect(x, 14, 12, 34, 5, "none"))
    p.append(rect(28, 46, 72, 12, 6, "none"))
    p.append(rect(58, 58, 12, 50, 6, "none"))
    p.append(rect(50, 100, 28, 10, 5, a_s))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 5 spade
def spade():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 64 116 L 40 90 Q 40 68 64 68 Q 88 68 88 90 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 48 100 Q 64 108 80 100 L 64 116 Z", NEUTRAL_DARK))
    p.append(light_line(50, 78, 58, 74, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    p.append(line(64, 72, 64, 108, OUTLINE, sw=4))
    # cabo + punho
    p.append(rect_fill(58, 14, 12, 56, 6, o))
    p.append(rect_fill(58, 56, 12, 14, 6, o_s))
    p.append(light_line(62, 20, 62, 36, o_l, sw=5))
    p.append(rect(58, 14, 12, 56, 6, "none"))
    p.append(rect(46, 10, 36, 14, 7, a))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 6 garden-cart
def garden_cart():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    r_, r_s, r_l = FAM["rosa"]
    d = "M 20 44 H 108 L 94 84 H 34 Z"
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 34 72 H 94 L 90 84 H 38 Z", o_s))
    p.append(light_line(30, 52, 48, 52, o_l, sw=6))
    p.append(path(d, "none"))
    # plantas na caçamba
    p.append(circ_fill(44, 38, 8, g))
    p.append(circ(44, 38, 8, "none", sw=4))
    p.append(circ_fill(84, 38, 8, g))
    p.append(circ(84, 38, 8, "none", sw=4))
    p.append(circ_fill(64, 28, 6, r_))
    p.append(circ(64, 28, 6, "none", sw=4))
    p.append(line(64, 34, 64, 44, g, sw=5))
    # alças, pernas e roda
    p.append(double_path("M 102 54 L 118 40", o, w=8, ow=16))
    p.append(line(60, 84, 56, 108, OUTLINE, sw=6))
    p.append(line(88, 84, 94, 108, OUTLINE, sw=6))
    p.append(circ_fill(36, 96, 13, NEUTRAL_DARK))
    p.append(circ(36, 96, 13, "none"))
    p.append(circ_fill(36, 96, 5, NEUTRAL_MID))
    p.append(sp(16, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 7 greenhouse
def greenhouse():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    d = "M 22 108 V 62 Q 22 20 64 20 Q 106 20 106 62 V 108 Z"
    p = []
    p.append(path_fill(d, cl))
    p.append(path_fill("M 22 88 H 106 V 108 H 22 Z", c))
    p.append(light_line(34, 40, 44, 30, WHITE, sw=7))
    p.append(path(d, "none"))
    # armação
    p.append(line(44, 34, 44, 108, OUTLINE, sw=4))
    p.append(line(64, 26, 64, 108, OUTLINE, sw=4))
    p.append(line(84, 34, 84, 108, OUTLINE, sw=4))
    p.append(line(22, 64, 106, 64, OUTLINE, sw=4))
    # porta + plantas
    p.append(rect(54, 82, 20, 26, 6, g))
    p.append(circ_fill(34, 100, 6, g))
    p.append(circ(34, 100, 6, "none", sw=4))
    p.append(circ_fill(94, 100, 6, g))
    p.append(circ(94, 100, 6, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 8 flower-bed
def flower_bed():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    r_, r_s, r_l = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    x_, x_s, x_l = FAM["roxo"]
    p = []
    p.append(rect_fill(22, 58, 84, 18, 6, NEUTRAL_DARK))
    p.append(rect(22, 58, 84, 18, 6, "none", sw=4))
    p.append(rect_fill(16, 74, 96, 32, 8, o))
    p.append(rect_fill(16, 92, 96, 14, 7, o_s))
    p.append(light_line(24, 80, 44, 80, o_l, sw=6))
    p.append(rect(16, 74, 96, 32, 8, "none"))
    # hastes, folhas e flores
    p.append(line(36, 58, 36, 40, g, sw=5))
    p.append(line(64, 58, 64, 34, g, sw=5))
    p.append(line(92, 58, 92, 40, g, sw=5))
    p.append(ell(30, 50, 7, 4, g, sw=4))
    p.append(ell(98, 50, 7, 4, g, sw=4))
    p.append(circ_fill(36, 32, 10, r_))
    p.append(circ(36, 32, 10, "none", sw=4))
    p.append(circ_fill(36, 32, 4, r_s))
    p.append(circ_fill(64, 26, 10, a))
    p.append(circ(64, 26, 10, "none", sw=4))
    p.append(circ_fill(64, 26, 4, a_s))
    p.append(circ_fill(92, 32, 10, x_))
    p.append(circ(92, 32, 10, "none", sw=4))
    p.append(circ_fill(92, 32, 4, x_s))
    p.append(sp(112, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 9 compost-bin
def compost_bin():
    g, gs, gl = FAM["verde"]
    d = "M 32 38 H 96 L 90 108 H 38 Z"
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 38 92 H 90 L 88 108 H 40 Z", gs))
    p.append(light_line(42, 48, 54, 48, gl, sw=6))
    p.append(path(d, "none"))
    # tampa + alça
    p.append(rect_fill(28, 24, 72, 14, 7, gs))
    p.append(rect(28, 24, 72, 14, 7, "none"))
    p.append(rect(56, 16, 16, 10, 5, gs, sw=4))
    # ripas e emblema de folha
    p.append(line(34, 56, 94, 56, gs, sw=4))
    p.append(line(36, 72, 92, 72, gs, sw=4))
    p.append(circ_fill(64, 84, 11, gl))
    p.append(circ(64, 84, 11, "none", sw=4))
    p.append(path_fill("M 64 90 Q 58 82 64 78 Q 70 82 64 90 Z", g))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 10 birdhouse
def birdhouse():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(60, 104, 8, 12, 4, o))
    p.append(rect(60, 104, 8, 12, 4, "none", sw=4))
    p.append(rect_fill(36, 52, 56, 56, 6, o))
    p.append(rect_fill(36, 92, 56, 16, 6, o_s))
    p.append(light_line(44, 60, 56, 60, o_l, sw=6))
    p.append(rect(36, 52, 56, 56, 6, "none"))
    # telhado
    p.append(polygon("28,56 64,22 100,56", v))
    p.append(path_fill("M 64 22 L 100 56 H 82 Z", vs))
    p.append(light_line(44, 42, 54, 32, vl, sw=6))
    p.append(polygon("28,56 64,22 100,56", "none"))
    # buraco + poleiro
    p.append(circ_fill(64, 76, 10, OUTLINE))
    p.append(circ(64, 76, 10, "none", sw=4))
    p.append(rect(56, 90, 16, 6, 3, a, sw=4))
    p.append(sp(16, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 11 birdbath
def birdbath():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(56, 58, 16, 46, 6, NEUTRAL_MID))
    p.append(rect(56, 58, 16, 46, 6, "none"))
    p.append(rect_fill(42, 100, 44, 10, 5, NEUTRAL_MID))
    p.append(rect(42, 100, 44, 10, 5, "none", sw=4))
    # tigela + água
    p.append(ell(64, 46, 44, 14, cl))
    p.append(ell(64, 46, 34, 9, c, sw=0, stroke=None))
    p.append(ell(64, 46, 44, 14, "none"))
    # passarinho na borda
    p.append(circ_fill(90, 32, 8, b))
    p.append(circ(90, 32, 8, "none", sw=4))
    p.append(polygon("98,30 106,33 98,36", o, sw=4))
    p.append(line(84, 36, 76, 42, b, sw=5))
    p.append(circ_fill(92, 30, 2, WHITE))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 12 scarecrow
def scarecrow():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # travessa dos braços
    p.append(double_path("M 20 66 H 108", o, w=10, ow=20))
    # corpo
    p.append(rect_fill(38, 52, 52, 42, 8, b))
    p.append(rect_fill(38, 80, 52, 14, 7, bs))
    p.append(light_line(46, 60, 58, 60, bl, sw=6))
    p.append(rect(38, 52, 52, 42, 8, "none"))
    # cabeça + chapéu de palha
    p.append(circ_fill(64, 34, 16, a))
    p.append(shadow_cap_circle(64, 34, 16, 42, a_s))
    p.append(light_line(54, 26, 60, 22, a_l, sw=6))
    p.append(circ(64, 34, 16, "none"))
    p.append(path_fill("M 48 20 Q 48 8 64 8 Q 80 8 80 20 Z", a_s))
    p.append(path("M 48 20 Q 48 8 64 8 Q 80 8 80 20 Z", "none", sw=4))
    p.append(rect(40, 20, 48, 7, 3, a_s, sw=4))
    # rosto, mãos de palha e pernas
    p.append(circ_fill(58, 32, 2, OUTLINE))
    p.append(circ_fill(70, 32, 2, OUTLINE))
    p.append(path("M 58 40 Q 64 44 70 40", "none", sw=4))
    p.append(circ_fill(20, 66, 6, a))
    p.append(circ(20, 66, 6, "none", sw=4))
    p.append(circ_fill(108, 66, 6, a))
    p.append(circ(108, 66, 6, "none", sw=4))
    p.append(rect(46, 94, 10, 16, 4, o, sw=4))
    p.append(rect(72, 94, 10, 16, 4, o, sw=4))
    p.append(sp(112, 110, 6))
    return "".join(p)


# ------------------------------------------------------------- 13 fence
def fence():
    o, o_s, o_l = FAM["laranja"]
    p = []
    for x in (16, 36, 56, 76, 96):
        d = f"M {x} 38 L {x + 6} 26 L {x + 12} 38 V 108 H {x} Z"
        p.append(path_fill(d, NEUTRAL_LIGHT))
    for x in (16, 36, 56, 76, 96):
        d = f"M {x} 38 L {x + 6} 26 L {x + 12} 38 V 108 H {x} Z"
        p.append(path(d, "none"))
    # travessas
    p.append(rect_fill(12, 54, 104, 10, 5, o))
    p.append(rect(12, 54, 104, 10, 5, "none"))
    p.append(rect_fill(12, 84, 104, 10, 5, o))
    p.append(rect(12, 84, 104, 10, 5, "none"))
    p.append(sp(64, 14, 5))
    return "".join(p)


# ------------------------------------------------------------- 14 gate
def gate():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(16, 28, 12, 84, 6, o))
    p.append(rect(16, 28, 12, 84, 6, "none"))
    p.append(rect_fill(100, 28, 12, 84, 6, o))
    p.append(rect(100, 28, 12, 84, 6, "none"))
    p.append(rect_fill(28, 42, 72, 58, 6, g))
    p.append(rect_fill(28, 86, 72, 14, 6, gs))
    p.append(light_line(36, 50, 52, 50, gl, sw=6))
    p.append(rect(28, 42, 72, 58, 6, "none"))
    # diagonal + ripas + maçaneta
    p.append(line(28, 100, 100, 42, a_s, sw=8))
    p.append(line(46, 42, 46, 100, OUTLINE, sw=4))
    p.append(line(64, 42, 64, 100, OUTLINE, sw=4))
    p.append(line(82, 42, 82, 100, OUTLINE, sw=4))
    p.append(circ_fill(90, 72, 5, a))
    p.append(circ(90, 72, 5, "none", sw=4))
    p.append(sp(64, 16, 6))
    return "".join(p)


# ------------------------------------------------------------- 15 barn
def barn():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(24, 54, 80, 56, 6, v))
    p.append(rect_fill(24, 94, 80, 16, 6, vs))
    p.append(light_line(32, 62, 48, 62, vl, sw=6))
    p.append(rect(24, 54, 80, 56, 6, "none"))
    # telhado
    p.append(polygon("14,58 64,18 114,58", vs))
    p.append(light_line(40, 38, 52, 28, vl, sw=6))
    p.append(polygon("14,58 64,18 114,58", "none"))
    # porta com X + janelinha do sótão
    p.append(rect_fill(52, 76, 24, 34, 6, WHITE))
    p.append(rect(52, 76, 24, 34, 6, "none", sw=4))
    p.append(line(52, 76, 76, 110, OUTLINE, sw=4))
    p.append(line(76, 76, 52, 110, OUTLINE, sw=4))
    p.append(rect(58, 62, 12, 10, 3, a, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 16 silo
def silo():
    a, a_s, a_l = FAM["amarelo"]
    d = "M 36 46 A 28 26 0 0 1 92 46 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(light_line(44, 32, 54, 26, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(36, 42, 56, 66, 8, NEUTRAL_MID))
    p.append(rect_fill(36, 92, 56, 16, 8, NEUTRAL_DARK))
    p.append(light_line(44, 52, 56, 52, NEUTRAL_LIGHT, sw=6))
    p.append(rect(36, 42, 56, 66, 8, "none"))
    # cintas
    p.append(line(36, 60, 92, 60, OUTLINE, sw=4))
    p.append(line(36, 78, 92, 78, OUTLINE, sw=4))
    p.append(line(36, 94, 92, 94, OUTLINE, sw=4))
    p.append(rect(58, 14, 12, 10, 4, a, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 17 windmill
def windmill():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 44 108 L 52 58 H 76 L 84 108 Z"
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 44 92 H 84 L 82 108 H 46 Z", o_s))
    p.append(light_line(56, 68, 62, 68, o_l, sw=6))
    p.append(path(d, "none"))
    # porta
    p.append(path_fill("M 58 108 V 94 A 6 6 0 0 1 70 94 V 108 Z", NEUTRAL_DARK))
    p.append(path("M 58 108 V 94 A 6 6 0 0 1 70 94 V 108 Z", "none", sw=4))
    # pás (4) + cubo — pá inferior curta p/ não fundir com a torre
    p.append(polygon("57,42 61,12 71,12 71,42", WHITE))
    p.append(polygon("66,37 97,41 97,51 66,51", WHITE))
    p.append(polygon("57,42 61,60 71,60 71,42", WHITE))
    p.append(polygon("62,37 31,41 31,51 62,51", WHITE))
    p.append(circ_fill(64, 44, 8, a))
    p.append(circ(64, 44, 8, "none", sw=4))
    p.append(sp(16, 110, 6))
    return "".join(p)


# ------------------------------------------------------------- 18 harvester
def harvester():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(28, 38, 64, 38, 8, a))
    p.append(rect_fill(28, 64, 64, 12, 6, a_s))
    p.append(light_line(36, 46, 52, 46, a_l, sw=6))
    p.append(rect(28, 38, 64, 38, 8, "none"))
    # janela, escapamento e tubo de descarga
    p.append(rect(36, 46, 20, 18, 4, cl, sw=4))
    p.append(rect(84, 20, 8, 20, 4, NEUTRAL_DARK, sw=4))
    p.append(double_path("M 90 44 L 112 28", a, w=8, ow=16))
    # plataforma de corte + dentes (fora da área das rodas)
    p.append(rect_fill(8, 82, 72, 12, 6, v))
    p.append(rect(8, 82, 72, 12, 6, "none"))
    for x in (14, 24, 34, 70):
        p.append(line(x, 94, x, 102, OUTLINE, sw=4))
    # rodas
    for cx in (54, 88):
        p.append(circ_fill(cx, 94, 13, NEUTRAL_DARK))
        p.append(circ(cx, 94, 13, "none"))
        p.append(circ_fill(cx, 94, 5, NEUTRAL_MID))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 19 plow
def plow():
    o, o_s, o_l = FAM["laranja"]
    d = "M 26 100 L 26 66 Q 26 52 42 52 L 90 52 L 90 68 L 48 68 Q 44 68 44 100 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 26 84 H 44 V 100 H 26 Z", NEUTRAL_DARK))
    p.append(light_line(34, 58, 48, 58, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # viga + cabo (ângulos diferentes)
    p.append(double_path("M 82 58 L 114 28", o, w=10, ow=20))
    p.append(double_path("M 48 56 L 66 22", o, w=8, ow=18))
    # tracinhos de movimento + sulcos
    p.append(line(12, 60, 24, 60, OUTLINE, sw=4))
    p.append(line(12, 74, 22, 74, OUTLINE, sw=4))
    p.append(line(12, 106, 30, 106, NEUTRAL_DARK, sw=4))
    p.append(line(18, 112, 36, 112, NEUTRAL_DARK, sw=4))
    p.append(sp(112, 14, 6))
    return "".join(p)


# ------------------------------------------------------------- 20 seeder
def seeder():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    d = "M 28 40 H 100 L 92 68 H 36 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 36 58 H 92 L 90 68 H 38 Z", a_s))
    p.append(light_line(38, 46, 54, 46, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(24, 28, 80, 12, 6, o))
    p.append(rect(24, 28, 80, 12, 6, "none"))
    # calhas + discos + rodas
    p.append(line(44, 68, 40, 94, g, sw=6))
    p.append(line(64, 68, 64, 94, g, sw=6))
    p.append(line(84, 68, 88, 94, g, sw=6))
    for cx in (40, 64, 88):
        p.append(circ_fill(cx, 100, 8, NEUTRAL_DARK))
        p.append(circ(cx, 100, 8, "none", sw=4))
    for cx in (22, 106):
        p.append(circ_fill(cx, 86, 10, NEUTRAL_MID))
        p.append(circ(cx, 86, 10, "none"))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 21 hay-bale
def hay_bale():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 46, a))
    p.append(shadow_cap_circle(64, 64, 46, 84, a_s))
    p.append(light_line(36, 40, 50, 28, a_l, sw=9))
    p.append(circ(64, 64, 46, "none"))
    # espirais de palha
    p.append(circ(64, 64, 30, "none", sw=4, stroke=a_s))
    p.append(circ(64, 64, 15, "none", sw=4, stroke=a_s))
    p.append(line(30, 40, 38, 46, a_s, sw=4))
    p.append(line(98, 40, 90, 46, a_s, sw=4))
    p.append(line(40, 96, 46, 90, a_s, sw=4))
    p.append(line(88, 96, 82, 90, a_s, sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 22 haystack
def haystack():
    a, a_s, a_l = FAM["amarelo"]
    d = "M 20 108 Q 18 46 64 18 Q 110 46 108 108 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 20 92 Q 64 82 108 92 L 108 108 H 20 Z", a_s))
    p.append(light_line(44, 40, 54, 30, a_l, sw=7))
    p.append(path(d, "none"))
    # linhas de palha
    p.append(path("M 30 84 Q 64 74 98 84", "none", sw=4, stroke=a_s))
    p.append(path("M 36 64 Q 64 56 92 64", "none", sw=4, stroke=a_s))
    p.append(path("M 48 44 Q 64 38 80 44", "none", sw=4, stroke=a_s))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 23 wheat
def wheat():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    # haste
    p.append(double_path("M 64 110 V 26", g, w=8, ow=18))
    # grãos (3 pares + topo)
    for d in ("M 62 44 Q 46 38 42 22 Q 58 26 62 44 Z",
              "M 62 64 Q 46 58 42 42 Q 58 46 62 64 Z",
              "M 62 84 Q 46 78 42 62 Q 58 66 62 84 Z",
              "M 66 44 Q 82 38 86 22 Q 70 26 66 44 Z",
              "M 66 64 Q 82 58 86 42 Q 70 46 66 64 Z",
              "M 66 84 Q 82 78 86 62 Q 70 66 66 84 Z",
              "M 64 26 Q 54 12 64 8 Q 74 12 64 26 Z"):
        p.append(path(d, a, sw=4))
    # folhas
    p.append(path("M 64 96 Q 44 92 36 76 Q 54 78 64 96 Z", g, sw=4))
    p.append(path("M 64 96 Q 84 92 92 76 Q 74 78 64 96 Z", g, sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 24 hen
def hen():
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # penas da cauda
    p.append(path("M 36 60 Q 22 52 18 38 Q 32 42 40 54 Z", NEUTRAL_DARK, sw=4))
    p.append(path("M 34 70 Q 20 68 14 58 Q 28 58 38 64 Z", NEUTRAL_DARK, sw=4))
    # corpo + cabeça
    p.extend(head_ell(64, 78, 34, 26, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT))
    p.extend(head_circ(64, 40, 18, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT))
    # crista, bico e barbela
    for cx, cy in ((56, 24), (64, 19), (72, 24)):
        p.append(circ_fill(cx, cy, 6, v))
        p.append(circ(cx, cy, 6, "none", sw=4))
    p.append(polygon("80,38 94,43 80,48", o, sw=4))
    p.append(circ_fill(82, 52, 5, v))
    p.append(circ(82, 52, 5, "none", sw=4))
    p.append(eye(70, 36, 5))
    # asa + pés
    p.append(ell(62, 80, 16, 10, NEUTRAL_LIGHT, sw=4))
    p.append(line(56, 102, 56, 112, o, sw=5))
    p.append(line(72, 102, 72, 112, o, sw=5))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 25 chick
def chick():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.extend(head_circ(64, 70, 34, a, a_s, a_l))
    # asa, bico, tufo e pés
    p.append(ell(48, 74, 10, 14, a_s, sw=4))
    p.append(polygon("92,66 106,71 92,76", o, sw=4))
    p.append(eye(76, 62, 5))
    p.append(line(58, 38, 54, 28, OUTLINE, sw=4))
    p.append(line(64, 36, 64, 26, OUTLINE, sw=4))
    p.append(line(70, 38, 74, 28, OUTLINE, sw=4))
    p.append(line(56, 102, 52, 112, o, sw=5))
    p.append(line(72, 102, 76, 112, o, sw=5))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 26 duckling
def duckling():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # rabinho
    p.append(path("M 28 70 Q 18 66 16 58 Q 26 60 30 66 Z", a_s, sw=4))
    p.extend(head_ell(58, 76, 32, 26, a, a_s, a_l))
    p.extend(head_circ(84, 48, 18, a, a_s, a_l))
    # bico chato, asa e pés
    p.append(rect(98, 44, 18, 11, 5, o, sw=4))
    p.append(eye(88, 44, 5))
    p.append(ell(52, 78, 14, 9, a_s, sw=4))
    p.append(line(48, 100, 44, 110, o, sw=5))
    p.append(line(66, 100, 70, 110, o, sw=5))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 27 lamb
def lamb():
    p = []
    # tufos de lã ao redor do corpo
    for cx, cy in ((40, 64), (52, 52), (64, 50), (76, 52), (88, 64)):
        p.append(circ_fill(cx, cy, 9, WHITE))
        p.append(circ(cx, cy, 9, "none", sw=4))
    p.extend(head_circ(64, 80, 30, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT))
    # orelhas + rosto escuro
    p.append(ell(44, 50, 9, 6, NEUTRAL_DARK, sw=4))
    p.append(ell(84, 50, 9, 6, NEUTRAL_DARK, sw=4))
    p.extend(head_ell(64, 52, 17, 19, OUTLINE, OUTLINE, NEUTRAL_DARK))
    p.append(circ_fill(58, 50, 3, WHITE))
    p.append(circ_fill(70, 50, 3, WHITE))
    p.append(path("M 60 64 Q 64 67 68 64", "none", sw=4, stroke=WHITE))
    # perninhas
    p.append(rect(50, 102, 9, 12, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(70, 102, 9, 12, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 28 calf
def calf():
    o, o_s, o_l = FAM["laranja"]
    r_, r_s, r_l = FAM["rosa"]
    p = []
    # orelhas
    p.append(ell(30, 54, 13, 8, o))
    p.append(ell(30, 54, 7, 4, o_s, sw=4, stroke=None))
    p.append(ell(98, 54, 13, 8, o))
    p.append(ell(98, 54, 7, 4, o_s, sw=4, stroke=None))
    p.extend(head_ell(64, 66, 36, 32, o, o_s, o_l))
    # topete
    p.append(path("M 44 40 Q 64 28 84 40 Q 76 48 64 46 Q 52 48 44 40 Z", o_l, sw=4))
    # focinho rosa
    p.append(ell(64, 88, 20, 12, r_l, sw=4))
    p.append(circ_fill(57, 88, 3, OUTLINE))
    p.append(circ_fill(71, 88, 3, OUTLINE))
    p.append(eyes(58, 16, 5))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 29 piglet
def piglet():
    r_, r_s, r_l = FAM["rosa"]
    p = []
    p.append(polygon("34,34 44,12 56,30", r_s))
    p.append(polygon("94,34 84,12 72,30", r_s))
    p.extend(head_circ(64, 64, 44, r_, r_s, r_l))
    # focinho + olhos + bochechas
    p.append(ell(64, 76, 16, 12, r_s, sw=4))
    p.append(circ_fill(58, 76, 3, OUTLINE))
    p.append(circ_fill(70, 76, 3, OUTLINE))
    p.append(eyes(54, 18, 5))
    p.append(circ_fill(34, 72, 7, r_l))
    p.append(circ_fill(94, 72, 7, r_l))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 30 foal
def foal():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(polygon("42,30 38,8 54,22", o))
    p.append(polygon("86,30 90,8 74,22", o))
    d = "M 40 32 Q 64 22 88 32 L 84 86 Q 64 98 44 86 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 44 78 Q 64 86 84 78 L 84 86 Q 64 98 44 86 Z", o_s))
    p.append(light_line(48, 36, 56, 32, o_l, sw=6))
    p.append(path(d, "none"))
    # crina escura na lateral direita
    p.append(path("M 82 28 Q 98 40 94 64 Q 90 84 80 90 L 82 30 Z",
                  NEUTRAL_DARK, sw=4))
    # listra branca, focinho e olhos
    p.append(path_fill("M 61 34 H 67 V 78 H 61 Z", WHITE))
    p.append(ell(64, 86, 16, 10, WHITE, sw=4))
    p.append(circ_fill(58, 86, 3, OUTLINE))
    p.append(circ_fill(70, 86, 3, OUTLINE))
    p.append(eyes(52, 16, 5))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 31 kid-goat
def kid_goat():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifrinhos
    p.append(double_path("M 50 36 Q 44 20 52 12", a_s, w=8, ow=18))
    p.append(double_path("M 78 36 Q 84 20 76 12", a_s, w=8, ow=18))
    # orelhas
    p.append(ell(32, 58, 12, 7, WHITE, sw=4))
    p.append(ell(96, 58, 12, 7, WHITE, sw=4))
    p.extend(head_ell(64, 66, 30, 28, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT))
    # barba + focinho
    p.append(polygon("58,92 70,92 64,104", WHITE, sw=4))
    p.append(ell(64, 84, 12, 8, NEUTRAL_LIGHT, sw=4))
    p.append(path_fill("M 58 80 Q 64 76 70 80 Q 64 84 58 80 Z", OUTLINE))
    p.append(eyes(58, 14, 5))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 32 ewe
def ewe():
    p = []
    # lã ao redor
    for cx, cy in ((26, 50), (34, 32), (52, 22), (76, 22), (94, 32), (102, 50)):
        p.append(circ_fill(cx, cy, 10, WHITE))
        p.append(circ(cx, cy, 10, "none", sw=4))
    p.extend(head_circ(64, 66, 46, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT))
    # orelhas + rosto escuro
    p.append(ell(40, 60, 10, 6, NEUTRAL_DARK, sw=4))
    p.append(ell(88, 60, 10, 6, NEUTRAL_DARK, sw=4))
    p.extend(head_ell(64, 66, 18, 22, OUTLINE, OUTLINE, NEUTRAL_DARK))
    p.append(circ_fill(58, 62, 3, WHITE))
    p.append(circ_fill(70, 62, 3, WHITE))
    p.append(circ_fill(64, 80, 3, WHITE))
    p.append(rect(48, 106, 10, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(70, 106, 10, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 33 ram
def ram():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifres enrolados (anéis com ponta no centro)
    for cx in (30, 98):
        p.append(circ(cx, 62, 12, "none", sw=16, stroke=OUTLINE))
        p.append(circ(cx, 62, 12, "none", sw=10, stroke=a_s))
        p.append(circ_fill(cx, 62, 4, a_s))
    # orelhas + rosto
    p.append(ell(38, 62, 8, 5, o, sw=4))
    p.append(ell(90, 62, 8, 5, o, sw=4))
    p.extend(head_ell(64, 68, 28, 26, o, o_s, o_l))
    # topete + focinho
    p.append(path("M 46 46 Q 64 36 82 46 Q 74 52 64 50 Q 54 52 46 46 Z", o_l, sw=4))
    p.append(ell(64, 86, 14, 9, WHITE, sw=4))
    p.append(circ_fill(59, 86, 3, OUTLINE))
    p.append(circ_fill(69, 86, 3, OUTLINE))
    p.append(eyes(60, 14, 5))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 34 bull
def bull():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifres para cima
    p.append(path("M 32 48 Q 16 34 22 16 Q 36 26 40 44 Z", WHITE))
    p.append(path("M 96 48 Q 112 34 106 16 Q 92 26 88 44 Z", WHITE))
    # orelhas + rosto escuro
    p.append(ell(32, 58, 10, 6, NEUTRAL_DARK, sw=4))
    p.append(ell(96, 58, 10, 6, NEUTRAL_DARK, sw=4))
    p.extend(head_ell(64, 68, 38, 30, NEUTRAL_DARK, NEUTRAL_DARK, "#8A97B1"))
    p.append(light_line(40, 50, 54, 42, "#8A97B1", sw=6))
    # topete, focinho e argola
    p.append(path("M 48 42 Q 64 32 80 42 Q 72 48 64 46 Q 56 48 48 42 Z",
                  NEUTRAL_DARK, sw=4))
    p.append(ell(64, 88, 20, 11, NEUTRAL_MID, sw=4))
    p.append(circ_fill(57, 88, 3, OUTLINE))
    p.append(circ_fill(71, 88, 3, OUTLINE))
    p.append(circ(64, 100, 6, "none", sw=4, stroke=a))
    p.append(white_eyes(58, 18, 5))
    p.append(sp(16, 110, 6))
    return "".join(p)


# ------------------------------------------------------------- 35 ox
def ox():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # canga pousada na cabeça
    p.append(rect_fill(20, 32, 88, 10, 5, o))
    p.append(rect(20, 32, 88, 10, 5, "none"))
    p.append(rect(36, 42, 8, 10, 3, o, sw=4))
    p.append(rect(84, 42, 8, 10, 3, o, sw=4))
    # chifres longos para os lados
    p.append(path("M 30 52 Q 12 56 12 72 Q 26 68 38 56 Z", WHITE))
    p.append(path("M 98 52 Q 116 56 116 72 Q 102 68 90 56 Z", WHITE))
    # orelhas + rosto claro
    p.append(ell(30, 62, 10, 6, NEUTRAL_MID, sw=4))
    p.append(ell(98, 62, 10, 6, NEUTRAL_MID, sw=4))
    p.extend(head_ell(64, 70, 36, 30, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT))
    # focinho + olhos
    p.append(ell(64, 90, 19, 11, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(57, 90, 3, OUTLINE))
    p.append(circ_fill(71, 90, 3, OUTLINE))
    p.append(eyes(60, 17, 5))
    p.append(sp(16, 110, 6))
    return "".join(p)


# ------------------------------------------------------------- 36 mule
def mule():
    p = []
    # orelhas bem compridas
    p.append(ell(44, 24, 9, 17, NEUTRAL_DARK))
    p.append(ell(44, 26, 4, 10, "#8A97B1", sw=0, stroke=None))
    p.append(ell(84, 24, 9, 17, NEUTRAL_DARK))
    p.append(ell(84, 26, 4, 10, "#8A97B1", sw=0, stroke=None))
    d = "M 42 34 Q 64 26 86 34 L 82 88 Q 64 98 46 88 Z"
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 46 80 Q 64 88 82 80 L 82 88 Q 64 98 46 88 Z", NEUTRAL_DARK))
    p.append(light_line(50, 40, 58, 36, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # focinho + olhos
    p.append(ell(64, 88, 15, 9, WHITE, sw=4))
    p.append(circ_fill(59, 88, 3, OUTLINE))
    p.append(circ_fill(69, 88, 3, OUTLINE))
    p.append(eyes(54, 15, 5))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 37 pony
def pony():
    o, o_s, o_l = FAM["laranja"]
    x_, x_s, x_l = FAM["roxo"]
    p = []
    # orelhas
    p.append(polygon("44,40 40,18 56,32", o))
    p.append(polygon("84,40 88,18 72,32", o))
    p.extend(head_ell(64, 66, 30, 30, o, o_s, o_l))
    # crina roxa (grande, cobre topo e lateral)
    p.append(path("M 34 48 Q 24 12 56 10 Q 88 12 92 40 Q 78 22 62 26 "
                  "Q 44 30 34 48 Z", x_s))
    # focinho, olhos e cílios
    p.append(ell(64, 86, 16, 10, WHITE, sw=4))
    p.append(circ_fill(58, 86, 3, OUTLINE))
    p.append(circ_fill(70, 86, 3, OUTLINE))
    p.append(eyes(60, 14, 5))
    p.append(line(48, 50, 44, 46, OUTLINE, sw=4))
    p.append(line(80, 50, 84, 46, OUTLINE, sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 38 stable
def stable():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(22, 46, 84, 62, 6, o))
    p.append(rect_fill(22, 92, 84, 16, 6, o_s))
    p.append(light_line(30, 54, 46, 54, o_l, sw=6))
    p.append(rect(22, 46, 84, 62, 6, "none"))
    # telhado
    p.append(polygon("14,50 64,16 114,50", v))
    p.append(light_line(40, 34, 52, 26, vl, sw=6))
    p.append(polygon("14,50 64,16 114,50", "none"))
    # porta em arco com cabeça de cavalo dentro
    d = "M 52 108 V 78 A 12 12 0 0 1 76 78 V 108 Z"
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path(d, "none", sw=4))
    p.append(polygon("58,86 56,78 62,84", NEUTRAL_MID, sw=4))
    p.append(polygon("70,86 72,78 66,84", NEUTRAL_MID, sw=4))
    p.append(circ_fill(64, 92, 8, NEUTRAL_MID))
    p.append(circ(64, 92, 8, "none", sw=4))
    # janelinhas
    p.append(rect(32, 60, 12, 10, 3, a, sw=4))
    p.append(rect(84, 60, 12, 10, 3, a, sw=4))
    p.append(sp(112, 112, 6))
    return "".join(p)


# ------------------------------------------------------------- 39 corral
def corral():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # cerca de trás
    p.append(rect_fill(28, 40, 72, 8, 4, NEUTRAL_DARK))
    p.append(rect(28, 40, 72, 8, 4, "none", sw=4))
    p.append(rect(30, 36, 8, 24, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(90, 36, 8, 24, 3, NEUTRAL_DARK, sw=4))
    # chão
    p.append(ell(64, 106, 46, 8, gl, sw=4))
    # postes e travessas da frente
    for x in (18, 59, 100):
        p.append(rect_fill(x, 50, 10, 58, 4, o))
        p.append(rect(x, 50, 10, 58, 4, "none"))
    p.append(rect_fill(14, 58, 100, 10, 5, o))
    p.append(rect(14, 58, 100, 10, 5, "none"))
    p.append(rect_fill(14, 82, 100, 10, 5, o))
    p.append(rect(14, 82, 100, 10, 5, "none"))
    # diagonal do portão
    p.append(line(22, 104, 104, 62, FAM["amarelo"][1], sw=6))
    p.append(sp(64, 16, 6))
    return "".join(p)


# ------------------------------------------------------------- 40 trough
def trough():
    c, cs, cl = FAM["ciano"]
    d = "M 20 56 H 108 L 100 98 H 28 Z"
    p = []
    p.append(rect_fill(14, 44, 100, 12, 6, NEUTRAL_DARK))
    p.append(rect(14, 44, 100, 12, 6, "none"))
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 28 82 H 100 L 98 98 H 30 Z", NEUTRAL_DARK))
    p.append(light_line(30, 62, 46, 62, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # água + pés
    p.append(rect_fill(26, 56, 76, 9, 4, c))
    p.append(rect(30, 98, 10, 12, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(88, 98, 10, 12, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 41 feed-bag
def feed_bag():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    d = "M 40 30 H 88 L 96 96 Q 96 108 84 108 H 44 Q 32 108 32 96 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 32 90 Q 64 98 96 90 L 96 96 Q 96 108 84 108 H 44 "
                       "Q 32 108 32 96 Z", a_s))
    p.append(light_line(42, 40, 54, 40, a_l, sw=6))
    p.append(path(d, "none"))
    # dobra do topo + amarra
    p.append(rect_fill(36, 20, 56, 14, 6, a_s))
    p.append(rect(36, 20, 56, 14, 6, "none"))
    p.append(line(38, 36, 90, 36, a_s, sw=5))
    # costuras + rótulo com espiga
    p.append(line(40, 48, 40, 100, a_s, sw=4, dash="6 5"))
    p.append(line(88, 48, 88, 100, a_s, sw=4, dash="6 5"))
    p.append(rect_fill(48, 56, 32, 26, 6, WHITE))
    p.append(rect(48, 56, 32, 26, 6, "none", sw=4))
    p.append(line(64, 62, 64, 76, g, sw=4))
    p.append(circ_fill(60, 64, 3, g))
    p.append(circ_fill(68, 64, 3, g))
    p.append(circ_fill(64, 70, 3, g))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 42 saddle
def saddle():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 22 52 Q 64 30 106 52 L 102 76 Q 64 60 26 76 Z"
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 26 68 Q 64 58 102 68 L 102 76 Q 64 60 26 76 Z", o_s))
    p.append(light_line(36, 46, 52, 42, o_l, sw=6))
    p.append(path(d, "none"))
    # pomo, aba, tira e estribo
    p.append(circ_fill(64, 34, 8, a))
    p.append(circ(64, 34, 8, "none", sw=4))
    p.append(rect_fill(30, 76, 68, 10, 5, o_s))
    p.append(rect(30, 76, 68, 10, 5, "none", sw=4))
    p.append(line(90, 76, 90, 100, OUTLINE, sw=5))
    p.append(rect_fill(82, 98, 16, 14, 4, NEUTRAL_MID))
    p.append(rect(82, 98, 16, 14, 4, "none", sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 43 bridle
def bridle():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # cabeçada em arco único (não duas tiras paralelas, que vira escada)
    p.append(double_path("M 38 96 V 44 Q 38 16 64 16 Q 90 16 90 44 V 96",
                         NEUTRAL_DARK, w=8, ow=18))
    # testeira + focinheira
    p.append(double_path("M 36 40 H 92", o, w=8, ow=18))
    p.append(rect_fill(32, 66, 64, 12, 6, o))
    p.append(rect(32, 66, 64, 12, 6, "none"))
    # rédea solta em laço abaixo do freio
    p.append(double_path("M 54 96 Q 64 114 74 96",
                         NEUTRAL_DARK, w=6, ow=14))
    # freio + argolas
    p.append(line(26, 96, 102, 96, OUTLINE, sw=6))
    p.append(circ(26, 96, 7, "none", sw=4, stroke=a))
    p.append(circ(102, 96, 7, "none", sw=4, stroke=a))
    p.append(sp(112, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 44 horseshoe
def horseshoe():
    d = ("M 38 18 V 62 A 26 26 0 0 0 90 62 V 18 H 74 V 58 "
         "A 10 10 0 0 0 54 58 V 18 Z")
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 41.5 75 A 26 26 0 0 0 86.5 75 L 81.3 72 "
                       "A 20 20 0 0 1 46.7 72 Z", NEUTRAL_DARK))
    p.append(light_line(44, 26, 44, 44, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # cravos
    for cx, cy in ((46, 34), (46, 56), (82, 34), (82, 56), (50, 80), (78, 80)):
        p.append(circ_fill(cx, cy, 3.5, OUTLINE))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 45 lasso
def lasso():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # laço
    p.append(circ(58, 56, 34, "none", sw=16, stroke=OUTLINE))
    p.append(circ(58, 56, 34, "none", sw=10, stroke=a))
    p.append(path("M 34 40 A 34 34 0 0 1 58 22", "none", sw=4, stroke=a_l))
    # nó + corda solta
    p.append(circ_fill(88, 28, 9, o))
    p.append(circ(88, 28, 9, "none", sw=4))
    p.append(double_path("M 88 34 Q 110 54 106 86 Q 104 104 90 108", a, w=8, ow=18))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 46 cowboy-hat
def cowboy_hat():
    o, o_s, o_l = FAM["laranja"]
    d = "M 42 74 V 56 Q 42 32 64 32 Q 86 32 86 56 V 74 Z"
    p = []
    p.append(ell(64, 76, 48, 13, o))
    p.append(path_fill("M 16 76 A 48 13 0 0 0 112 76 Z", o_s))
    p.append(ell(64, 76, 48, 13, "none"))
    # copa + faixa
    p.append(path_fill(d, o))
    p.append(path_fill("M 42 62 H 86 V 74 H 42 Z", o_s))
    p.append(light_line(50, 40, 58, 36, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(42, 58, 44, 10, 4, NEUTRAL_DARK))
    p.append(rect(42, 58, 44, 10, 4, "none", sw=4))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 47 overalls
def overalls():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 36 64 H 92 L 96 108 H 70 L 64 80 L 58 108 H 32 Z"
    p = []
    # alças + peito
    p.append(rect_fill(46, 12, 10, 20, 4, b))
    p.append(rect(46, 12, 10, 20, 4, "none", sw=4))
    p.append(rect_fill(72, 12, 10, 20, 4, b))
    p.append(rect(72, 12, 10, 20, 4, "none", sw=4))
    p.append(rect_fill(44, 28, 40, 36, 6, b))
    p.append(rect_fill(44, 54, 40, 10, 6, bs))
    p.append(light_line(50, 34, 60, 34, bl, sw=6))
    p.append(rect(44, 28, 40, 36, 6, "none"))
    # botões + bolso
    p.append(circ_fill(48, 34, 4, a))
    p.append(circ(48, 34, 4, "none", sw=4))
    p.append(circ_fill(80, 34, 4, a))
    p.append(circ(80, 34, 4, "none", sw=4))
    p.append(rect_fill(54, 42, 20, 14, 4, bs))
    p.append(rect(54, 42, 20, 14, 4, "none", sw=4))
    # calça
    p.append(path_fill(d, b))
    p.append(path_fill("M 34 94 H 58 L 58 108 H 34 Z M 70 94 H 94 L 94 108 "
                       "H 70 Z", bs))
    p.append(light_line(42, 70, 54, 70, bl, sw=6))
    p.append(path(d, "none"))
    p.append(line(40, 70, 40, 90, bl, sw=4, dash="5 5"))
    p.append(line(88, 70, 88, 90, bl, sw=4, dash="5 5"))
    p.append(sp(110, 18, 8))
    return "".join(p)


# ------------------------------------------------------------- 48 straw-hat
def straw_hat():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    d = "M 42 78 Q 40 42 64 42 Q 88 42 86 78 Z"
    p = []
    p.append(ell(64, 80, 50, 12, a))
    p.append(path_fill("M 14 80 A 50 12 0 0 0 114 80 Z", a_s))
    p.append(ell(64, 80, 50, 12, "none"))
    # copa + faixa
    p.append(path_fill(d, a))
    p.append(light_line(50, 52, 58, 48, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(42, 64, 44, 10, 4, g))
    p.append(rect(42, 64, 44, 10, 4, "none", sw=4))
    # tramas de palha
    p.append(path("M 50 56 Q 64 50 78 56", "none", sw=4, stroke=a_s))
    p.append(path("M 24 84 Q 64 90 104 84", "none", sw=4, stroke=a_s))
    p.append(path("M 30 88 Q 64 93 98 88", "none", sw=4, stroke=a_s))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 49 honeycomb
def honeycomb():
    a, a_s, a_l = FAM["amarelo"]
    centers = [(64, 56), (64, 27.5), (64, 84.5),
               (96.9, 41.75), (96.9, 70.25),
               (31.1, 41.75), (31.1, 70.25)]
    p = []
    for i, (cx, cy) in enumerate(centers):
        fill = a_s if i in (0, 3) else a  # 2 células com mel
        p.append(polygon(hex_pts(cx, cy, 19), fill))
    p.append(light_line(24, 36, 34, 28, a_l, sw=6))
    p.append(circ_fill(64, 110, 5, a_s))
    p.append(sp(16, 16, 7))
    return "".join(p)


# ------------------------------------------------------------- 50 hive
def hive():
    a, a_s, a_l = FAM["amarelo"]
    d = "M 28 108 Q 26 48 64 26 Q 102 48 100 108 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 28 92 Q 64 84 100 92 L 100 108 H 28 Z", a_s))
    p.append(light_line(42, 44, 52, 34, a_l, sw=7))
    p.append(path(d, "none"))
    # faixas + entrada
    p.append(path("M 32 66 Q 64 58 96 66", "none", sw=4, stroke=a_s))
    p.append(path("M 30 86 Q 64 78 98 86", "none", sw=4, stroke=a_s))
    d2 = "M 56 108 V 98 A 8 8 0 0 1 72 98 V 108 Z"
    p.append(path_fill(d2, NEUTRAL_DARK))
    p.append(path(d2, "none", sw=4))
    # abelhinhas
    p.append(circ_fill(96, 36, 4, OUTLINE))
    p.append(circ_fill(100, 32, 3, WHITE))
    p.append(circ_fill(30, 52, 4, OUTLINE))
    p.append(circ_fill(26, 48, 3, WHITE))
    p.append(sp(16, 16, 7))
    return "".join(p)


ICONS = [
    ("watering-can", watering_can), ("hose", hose),
    ("sprinkler", sprinkler), ("garden-fork", garden_fork),
    ("spade", spade), ("garden-cart", garden_cart),
    ("greenhouse", greenhouse), ("flower-bed", flower_bed),
    ("compost-bin", compost_bin), ("birdhouse", birdhouse),
    ("birdbath", birdbath), ("scarecrow", scarecrow),
    ("fence", fence), ("gate", gate), ("barn", barn),
    ("silo", silo), ("windmill", windmill), ("harvester", harvester),
    ("plow", plow), ("seeder", seeder), ("hay-bale", hay_bale),
    ("haystack", haystack), ("wheat", wheat), ("hen", hen),
    ("chick", chick), ("duckling", duckling), ("lamb", lamb),
    ("calf", calf), ("piglet", piglet), ("foal", foal),
    ("kid-goat", kid_goat), ("ewe", ewe), ("ram", ram),
    ("bull", bull), ("ox", ox), ("mule", mule), ("pony", pony),
    ("stable", stable), ("corral", corral), ("trough", trough),
    ("feed-bag", feed_bag), ("saddle", saddle), ("bridle", bridle),
    ("horseshoe", horseshoe), ("lasso", lasso),
    ("cowboy-hat", cowboy_hat), ("overalls", overalls),
    ("straw-hat", straw_hat), ("honeycomb", honeycomb), ("hive", hive),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
