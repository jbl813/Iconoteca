#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de COZINHA E UTENSÍLIOS (source).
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
        raise FileExistsError(f"já existe, não sobrescrevo: {p}")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")


def steam(x):
    """Duas curvas de vapor acima de (x, 34)."""
    return [path(f"M {x} 40 Q {x - 4} 32 {x} 24", "none", sw=4, stroke=OUTLINE),
            path(f"M {x + 16} 40 Q {x + 20} 32 {x + 16} 24", "none", sw=4, stroke=OUTLINE)]


# ---------------------------------------------------------------- 1 frying-pan
def frying_pan():
    o, o_s, o_l = FAM["laranja"]
    d = "M 14 52 H 82 L 76 88 H 20 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path_fill("M 22 74 L 74 74 L 72 88 H 24 Z", OUTLINE))
    p.append(f'<ellipse cx="48" cy="58" rx="26" ry="6" fill="{NEUTRAL_MID}"/>')
    p.append(light_line(22, 62, 34, 62, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    p.append(rect(80, 60, 38, 12, 6, o))
    p.append(circ_fill(110, 66, 3, OUTLINE))
    p.append(spark(110, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 2 saucepan
def saucepan():
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    p = steam(46)
    p.append(rect(18, 40, 68, 10, 5, NEUTRAL_MID))
    p.append(circ_fill(52, 34, 5, OUTLINE))
    p.append(rect_fill(20, 50, 64, 54, 10, b))
    p.append(rect_fill(20, 90, 64, 14, 7, bs))
    p.append(light_line(28, 58, 42, 58, bl, sw=6))
    p.append(rect(20, 50, 64, 54, 10, "none"))
    p.append(rect(84, 68, 32, 12, 6, o))
    p.append(circ_fill(108, 74, 3, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 3 pot
def pot():
    v, vs, vl = FAM["vermelho"]
    d = "M 18 54 Q 64 26 110 54 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(circ_fill(64, 30, 6, OUTLINE))
    p.append(path(d, "none"))
    p.append(rect_fill(20, 54, 88, 52, 10, v))
    p.append(rect_fill(20, 92, 88, 14, 7, vs))
    p.append(light_line(28, 62, 42, 62, vl, sw=6))
    p.append(rect(20, 54, 88, 52, 10, "none"))
    p.append(rect(10, 64, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(106, 64, 12, 10, 5, NEUTRAL_DARK))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 wok
def wok():
    o, o_s, o_l = FAM["laranja"]
    d = "M 16 48 Q 64 112 112 48 Z"
    p = steam(48)
    p.append(rect(10, 46, 14, 10, 5, NEUTRAL_DARK))
    p.append(rect(104, 46, 14, 10, 5, NEUTRAL_DARK))
    p.append(path_fill(d, o))
    p.append(path_fill("M 30 80 Q 64 108 98 80 Q 64 92 30 80 Z", o_s))
    p.append(light_line(28, 58, 40, 70, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(line(14, 48, 114, 48, OUTLINE, sw=6))
    p.append(spark(110, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 kettle
def kettle():
    c, cs, cl = FAM["ciano"]
    d = "M 40 44 H 88 L 98 104 H 30 Z"
    p = []
    p.append(path_fill("M 16 82 L 40 56 V 84 Z", c))
    p.append(path("M 16 82 L 40 56 V 84 Z", "none"))
    p.append(path_fill(d, c))
    p.append(rect_fill(30, 90, 68, 14, 7, cs))
    p.append(light_line(48, 52, 48, 68, cl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(48, 34, 32, 10, 5, NEUTRAL_MID))
    p.append(circ_fill(64, 30, 5, OUTLINE))
    p.append(double_path("M 88 54 Q 110 62 106 90", NEUTRAL_DARK, w=10, ow=20))
    p.append(spark(20, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 6 teapot
def teapot():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(path_fill("M 26 64 L 44 56 L 46 82 L 30 86 Z", r))
    p.append(path("M 26 64 L 44 56 L 46 82 L 30 86 Z", "none"))
    p.append(f'<ellipse cx="62" cy="76" rx="38" ry="30" fill="{r}"/>')
    p.append(f'<ellipse cx="72" cy="90" rx="24" ry="10" fill="{rs}"/>')
    p.append(light_line(36, 62, 48, 54, rl, sw=7))
    p.append(f'<ellipse cx="62" cy="76" rx="38" ry="30" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(path_fill("M 44 52 Q 62 38 80 52 Z", NEUTRAL_MID))
    p.append(path("M 44 52 Q 62 38 80 52 Z", "none"))
    p.append(circ_fill(62, 40, 5, OUTLINE))
    p.append(double_path("M 98 60 Q 114 76 96 92", NEUTRAL_DARK, w=9, ow=19))
    p.append(spark(110, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 7 coffee-maker
def coffee_maker():
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(28, 16, 72, 92, 10, b))
    p.append(rect_fill(28, 92, 72, 16, 8, bs))
    p.append(light_line(36, 24, 52, 24, bl, sw=6))
    p.append(rect(28, 16, 72, 92, 10, "none"))
    p.append(circ_fill(38, 30, 4, FAM["verde"][0]))
    p.append(circ_fill(52, 30, 4, FAM["amarelo"][0]))
    p.append(path_fill("M 44 56 H 84 L 80 96 H 48 Z", WHITE))
    p.append(path_fill("M 48 72 H 80 L 78 96 H 50 Z", o))
    p.append(path("M 44 56 H 84 L 80 96 H 48 Z", "none"))
    p.append(path("M 84 62 Q 96 74 84 88", "none", sw=5, stroke=OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 8 blender
def blender():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    d = "M 44 14 H 84 L 78 68 H 50 Z"
    p = []
    p.append(path_fill(d, cl))
    p.append(path_fill("M 50 44 H 78 L 76 68 H 52 Z", g))
    p.append(light_line(52, 22, 52, 34, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(rect(42, 10, 44, 10, 5, NEUTRAL_DARK))
    p.append(rect_fill(40, 68, 48, 40, 10, NEUTRAL_DARK))
    p.append(rect_fill(40, 94, 48, 14, 7, OUTLINE))
    p.append(rect(40, 68, 48, 40, 10, "none"))
    p.append(circ_fill(64, 84, 6, FAM["vermelho"][0]))
    p.append(spark(110, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 9 mixer
def mixer():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect(22, 98, 84, 12, 6, NEUTRAL_MID))
    p.append(rect_fill(78, 44, 16, 54, 6, v))
    p.append(rect(78, 44, 16, 54, 6, "none"))
    p.append(rect_fill(24, 24, 76, 26, 13, v))
    p.append(rect_fill(24, 38, 76, 12, 6, vs))
    p.append(light_line(32, 32, 48, 32, vl, sw=6))
    p.append(rect(24, 24, 76, 26, 13, "none"))
    p.append(path_fill("M 36 58 H 76 L 72 92 H 40 Z", WHITE))
    p.append(path("M 36 58 H 76 L 72 92 H 40 Z", "none"))
    p.append(line(56, 58, 56, 88, OUTLINE, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 toaster
def toaster():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect(36, 14, 20, 22, 6, o_l, sw=4))
    p.append(rect(66, 14, 20, 22, 6, o_l, sw=4))
    p.append(rect_fill(20, 36, 88, 72, 14, NEUTRAL_MID))
    p.append(rect_fill(20, 92, 88, 16, 8, NEUTRAL_DARK))
    p.append(light_line(28, 44, 44, 44, WHITE, sw=6))
    p.append(rect(20, 36, 88, 72, 14, "none"))
    p.append(rect(102, 62, 10, 16, 5, OUTLINE))
    p.append(spark(16, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 11 oven
def oven():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(20, 18, 88, 92, 10, NEUTRAL_MID))
    p.append(rect_fill(20, 96, 88, 14, 7, NEUTRAL_DARK))
    p.append(rect_fill(20, 18, 88, 20, 9, NEUTRAL_DARK))
    p.append(rect(20, 18, 88, 92, 10, "none"))
    for kx in (36, 56, 76):
        p.append(circ(kx, 28, 5, WHITE, sw=4))
    p.append(line(28, 42, 100, 42, OUTLINE, sw=6))
    p.append(rect_fill(32, 48, 64, 44, 8, b))
    p.append(rect_fill(40, 56, 48, 28, 6, bs))
    p.append(light_line(40, 54, 52, 54, bl, sw=6))
    p.append(rect(32, 48, 64, 44, 8, "none"))
    p.append(spark(112, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 12 microwave
def microwave():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(16, 30, 96, 66, 10, WHITE))
    p.append(rect_fill(16, 82, 96, 14, 7, NEUTRAL_LIGHT))
    p.append(rect(16, 30, 96, 66, 10, "none"))
    p.append(rect_fill(26, 40, 52, 46, 6, b))
    p.append(rect_fill(34, 48, 36, 30, 4, bs))
    p.append(light_line(32, 46, 44, 46, bl, sw=6))
    p.append(rect(26, 40, 52, 46, 6, "none"))
    p.append(rect(84, 42, 18, 10, 3, FAM["verde"][0], sw=4))
    p.append(rect(84, 58, 18, 10, 3, FAM["amarelo"][0], sw=4))
    p.append(rect(84, 74, 18, 10, 3, FAM["vermelho"][0], sw=4))
    p.append(rect_fill(24, 96, 10, 8, 3, OUTLINE))
    p.append(rect_fill(94, 96, 10, 8, 3, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 13 refrigerator
def refrigerator():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(36, 12, 56, 104, 10, c))
    p.append(rect_fill(36, 100, 56, 16, 8, cs))
    p.append(light_line(44, 20, 44, 40, cl, sw=6))
    p.append(rect(36, 12, 56, 104, 10, "none"))
    p.append(line(36, 58, 92, 58, OUTLINE, sw=5))
    p.append(rect(80, 24, 8, 24, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(80, 66, 8, 24, 4, NEUTRAL_DARK, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 freezer
def freezer():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect(14, 38, 100, 18, 9, NEUTRAL_LIGHT))
    p.append(rect(54, 46, 20, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(18, 56, 92, 54, 10, b))
    p.append(rect_fill(18, 96, 92, 14, 7, bs))
    p.append(light_line(26, 64, 42, 64, bl, sw=6))
    p.append(rect(18, 56, 92, 54, 10, "none"))
    p.append(line(64, 70, 64, 92, WHITE, sw=5))
    p.append(line(53, 76, 75, 86, WHITE, sw=5))
    p.append(line(75, 76, 53, 86, WHITE, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 15 dishwasher
def dishwasher():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(22, 14, 84, 96, 10, WHITE))
    p.append(rect_fill(22, 96, 84, 14, 7, NEUTRAL_LIGHT))
    p.append(rect_fill(22, 14, 84, 20, 9, NEUTRAL_MID))
    p.append(rect(22, 14, 84, 96, 10, "none"))
    p.append(circ_fill(34, 24, 4, FAM["verde"][0]))
    p.append(circ_fill(48, 24, 4, FAM["amarelo"][0]))
    p.append(rect(88, 20, 12, 8, 3, OUTLINE, sw=4))
    p.append(line(30, 40, 98, 40, OUTLINE, sw=6))
    p.append(rect_fill(34, 46, 60, 44, 8, cl))
    p.append(rect(34, 46, 60, 44, 8, "none"))
    p.append(line(40, 62, 88, 62, OUTLINE))
    p.append(line(40, 74, 88, 74, OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 16 stove
def stove():
    p = []
    p.append(rect_fill(16, 26, 96, 76, 10, NEUTRAL_DARK))
    p.append(rect_fill(16, 88, 96, 14, 7, OUTLINE))
    p.append(light_line(24, 34, 40, 34, NEUTRAL_LIGHT, sw=6))
    p.append(rect(16, 26, 96, 76, 10, "none"))
    for bx, by in [(40, 48), (88, 48), (40, 80), (88, 80)]:
        p.append(circ(bx, by, 14, NEUTRAL_MID, sw=5))
        p.append(circ_fill(bx, by, 5, OUTLINE))
    p.append(spark(112, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 17 cutting-board
def cutting_board():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(22, 30, 84, 72, 12, o_l))
    p.append(rect_fill(22, 88, 84, 14, 7, o))
    p.append(light_line(30, 38, 46, 38, WHITE, sw=6))
    p.append(rect(22, 30, 84, 72, 12, "none"))
    p.append(circ(92, 42, 6, WHITE, sw=4))
    p.append(line(34, 56, 70, 56, OUTLINE))
    p.append(line(34, 68, 60, 68, OUTLINE))
    p.append(spark(16, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 knife
def knife():
    p = []
    p.append(polygon("14,48 78,48 98,64 78,80 14,80", NEUTRAL_MID))
    p.append(line(20, 56, 78, 56, WHITE, sw=5))
    p.append(line(18, 74, 80, 74, OUTLINE))
    p.append(rect(94, 52, 22, 24, 8, NEUTRAL_DARK))
    p.append(circ_fill(102, 64, 3, WHITE))
    p.append(circ_fill(110, 64, 3, WHITE))
    p.append(spark(24, 26, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 fork
def fork():
    p = []
    for tx in (44, 54, 64, 74):
        p.append(rect(tx, 14, 6, 30, 3, NEUTRAL_MID, sw=4))
    p.append(rect(44, 44, 36, 14, 6, NEUTRAL_MID))
    p.append(rect(56, 58, 12, 54, 6, NEUTRAL_MID))
    p.append(line(60, 66, 60, 100, WHITE, sw=5))
    p.append(spark(110, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 20 spoon
def spoon():
    p = []
    p.append(f'<ellipse cx="64" cy="36" rx="18" ry="22" fill="{NEUTRAL_MID}"/>')
    p.append(f'<ellipse cx="64" cy="36" rx="10" ry="14" fill="{NEUTRAL_LIGHT}"/>')
    p.append(f'<ellipse cx="64" cy="36" rx="18" ry="22" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="64" cy="36" rx="10" ry="14" fill="none" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(light_line(54, 24, 60, 18, WHITE, sw=5))
    p.append(rect(58, 54, 12, 58, 6, NEUTRAL_MID))
    p.append(spark(110, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 21 chopsticks
def chopsticks():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(28, 18, 76, 110, o, w=10, ow=20))
    p.append(double_line(52, 14, 100, 104, o, w=10, ow=20))
    p.append(line(38, 36, 46, 30, OUTLINE))
    p.append(line(62, 32, 70, 26, OUTLINE))
    p.append(spark(112, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 22 spatula
def spatula():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(42, 14, 44, 38, 10, b))
    p.append(rect_fill(42, 40, 44, 12, 6, bs))
    p.append(light_line(48, 20, 58, 20, bl, sw=6))
    p.append(rect(42, 14, 44, 38, 10, "none"))
    for sx in (54, 64, 74):
        p.append(line(sx, 22, sx, 44, OUTLINE))
    p.append(rect(58, 52, 12, 10, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(56, 62, 16, 50, 8, NEUTRAL_DARK))
    p.append(circ_fill(64, 102, 4, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 ladle
def ladle():
    c, cs, cl = FAM["ciano"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(92, 16, 54, 70, o, w=10, ow=20))
    p.append(circ_fill(40, 88, 22, c))
    p.append(shadow_cap_circle(40, 88, 22, 96, cs))
    p.append(light_line(28, 76, 34, 70, cl, sw=6))
    p.append(circ(40, 88, 22, "none"))
    p.append(circ(40, 88, 13, cl, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 whisk
def whisk():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect(54, 14, 20, 34, 8, v))
    p.append(circ_fill(64, 22, 3, WHITE))
    p.append(path("M 64 48 Q 28 72 64 108", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 64 48 Q 100 72 64 108", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 64 48 Q 46 76 64 108", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 64 48 Q 82 76 64 108", "none", sw=5, stroke=OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 25 peeler
def peeler():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect(40, 16, 48, 18, 8, NEUTRAL_MID))
    p.append(line(48, 25, 80, 25, OUTLINE))
    p.append(line(48, 34, 58, 56, OUTLINE, sw=6))
    p.append(line(80, 34, 70, 56, OUTLINE, sw=6))
    p.append(rect_fill(54, 56, 20, 56, 10, o))
    p.append(rect_fill(54, 98, 20, 14, 7, o_s))
    p.append(light_line(60, 64, 60, 80, o_l, sw=6))
    p.append(rect(54, 56, 20, 56, 10, "none"))
    p.append(circ_fill(64, 102, 4, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 26 grater
def grater():
    p = []
    p.append(rect(54, 12, 20, 12, 6, NEUTRAL_DARK, sw=4))
    d = "M 38 24 H 90 L 96 108 H 32 Z"
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 32 92 H 96 L 94 108 H 34 Z", NEUTRAL_DARK))
    p.append(light_line(46, 32, 46, 48, WHITE, sw=6))
    p.append(path(d, "none"))
    for hx, hy in [(52, 44), (66, 44), (80, 44), (48, 60), (62, 60),
                   (76, 60), (52, 76), (66, 76), (80, 76)]:
        p.append(circ_fill(hx, hy, 3, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 27 colander
def colander():
    g, gs, gl = FAM["verde"]
    d = "M 26 52 H 102 L 94 100 H 34 Z"
    p = []
    p.append(rect(12, 52, 14, 10, 5, NEUTRAL_DARK))
    p.append(rect(102, 52, 14, 10, 5, NEUTRAL_DARK))
    p.append(path_fill(d, g))
    p.append(rect_fill(34, 86, 60, 14, 7, gs))
    p.append(light_line(34, 60, 44, 60, gl, sw=6))
    p.append(path(d, "none"))
    for hx, hy in [(48, 66), (64, 66), (80, 66), (44, 80), (60, 80), (76, 80)]:
        p.append(circ_fill(hx, hy, 3, OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 strainer
def strainer():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(72, 52, 114, 14, o, w=10, ow=20))
    p.append(circ_fill(46, 74, 24, NEUTRAL_LIGHT))
    p.append(circ(46, 74, 30, NEUTRAL_MID))
    p.append(line(26, 74, 66, 74, OUTLINE))
    p.append(line(46, 54, 46, 94, OUTLINE))
    p.append(line(32, 60, 60, 88, OUTLINE))
    p.append(line(60, 60, 32, 88, OUTLINE))
    p.append(spark(108, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 29 measuring-cup
def measuring_cup():
    c, cs, cl = FAM["ciano"]
    d = "M 30 40 H 84 L 90 48 V 96 Q 90 108 78 108 H 42 Q 30 108 30 96 V 48 Z"
    p = []
    p.append(polygon("30,40 16,48 30,56", cl, sw=4))
    p.append(path_fill(d, cl))
    p.append(path_fill("M 34 66 H 86 V 96 Q 86 104 78 104 H 46 Q 38 104 38 96 Z", c))
    p.append(light_line(38, 48, 38, 58, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 90 56 Q 108 64 104 92", "none", sw=5, stroke=OUTLINE))
    for my in (72, 84, 96):
        p.append(line(44, my, 54, my, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 rolling-pin
def rolling_pin():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect(10, 58, 12, 12, 6, NEUTRAL_DARK, sw=4))
    p.append(rect(96, 58, 12, 12, 6, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(22, 52, 74, 24, 12, o_l))
    p.append(rect_fill(22, 64, 74, 12, 6, o))
    p.append(light_line(30, 58, 46, 58, WHITE, sw=6))
    p.append(rect(22, 52, 74, 24, 12, "none"))
    p.append(spark(64, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 apron
def apron():
    b, bs, bl = FAM["azul"]
    d = "M 44 14 H 84 V 34 L 102 110 H 26 L 44 34 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 26 96 H 102 L 100 110 H 28 Z", bs))
    p.append(light_line(52, 22, 52, 30, bl, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 44 14 Q 64 34 84 14", "none", sw=5, stroke=OUTLINE))
    p.append(rect(48, 72, 32, 24, 6, WHITE, sw=4))
    p.append(line(26, 60, 14, 66, OUTLINE, sw=5))
    p.append(line(102, 60, 114, 66, OUTLINE, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 oven-mitt
def oven_mitt():
    v, vs, vl = FAM["vermelho"]
    d = "M 42 44 Q 42 16 64 16 Q 86 16 86 44 V 96 Q 86 112 64 112 Q 42 112 42 96 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(rect_fill(42, 96, 44, 16, 8, vs))
    p.append(light_line(50, 26, 50, 40, vl, sw=6))
    p.append(path(d, "none"))
    p.append(path_fill("M 42 58 Q 28 66 42 80 Q 50 72 50 66 Q 50 60 42 58 Z", v))
    p.append(path("M 42 58 Q 28 66 42 80 Q 50 72 50 66 Q 50 60 42 58 Z", "none", sw=4))
    p.append(rect(42, 88, 44, 24, 8, NEUTRAL_MID, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 pot-holder
def pot_holder():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ(64, 16, 8, "none", sw=5))
    p.append(rect_fill(24, 24, 80, 80, 12, g))
    p.append(rect_fill(24, 90, 80, 14, 7, gs))
    p.append(light_line(32, 32, 48, 32, gl, sw=6))
    p.append(rect(24, 24, 80, 80, 12, "none"))
    p.append(rect(36, 36, 56, 56, 8, "none", sw=4))
    p.append(line(36, 24, 104, 92, OUTLINE))
    p.append(line(24, 92, 92, 24, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 34 dish-towel
def dish_towel():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ(64, 16, 7, "none", sw=5))
    p.append(rect_fill(34, 22, 60, 90, 8, WHITE))
    p.append(rect_fill(34, 98, 60, 14, 7, NEUTRAL_LIGHT))
    p.append(rect_fill(34, 80, 60, 8, 0, g))
    p.append(rect_fill(34, 92, 60, 8, 0, v))
    p.append(light_line(42, 30, 54, 30, NEUTRAL_LIGHT, sw=6))
    p.append(rect(34, 22, 60, 90, 8, "none"))
    p.append(line(34, 40, 94, 40, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 35 dish-soap
def dish_soap():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect(58, 22, 12, 14, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(70, 26, 22, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(line(64, 36, 64, 46, OUTLINE, sw=5))
    p.append(rect(54, 46, 20, 10, 4, g, sw=4))
    p.append(rect_fill(42, 56, 44, 54, 12, g))
    p.append(rect_fill(42, 96, 44, 14, 7, gs))
    p.append(light_line(48, 64, 48, 80, gl, sw=6))
    p.append(rect(42, 56, 44, 54, 12, "none"))
    p.append(rect(48, 72, 32, 20, 6, WHITE, sw=4))
    p.append(path_fill("M 64 76 Q 70 84 64 88 Q 58 84 64 76 Z", c))
    p.append(circ(100, 28, 5, cl, sw=4))
    p.append(circ(108, 42, 4, cl, sw=4))
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 36 scrub-brush
def scrub_brush():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect(14, 54, 58, 14, 7, o))
    p.append(circ_fill(22, 61, 3, OUTLINE))
    p.append(light_line(20, 58, 34, 58, o_l, sw=6))
    p.append(rect(72, 42, 38, 38, 8, NEUTRAL_DARK))
    for bx in (76, 86, 96, 106):
        p.append(line(bx, 80, bx, 96, OUTLINE, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 37 plate
def plate():
    p = []
    p.append(f'<ellipse cx="64" cy="64" rx="52" ry="36" fill="{WHITE}"/>')
    p.append(f'<ellipse cx="74" cy="78" rx="30" ry="10" fill="{NEUTRAL_LIGHT}"/>')
    p.append(light_line(30, 50, 44, 42, NEUTRAL_LIGHT, sw=7))
    p.append(f'<ellipse cx="64" cy="64" rx="52" ry="36" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="64" cy="64" rx="36" ry="22" fill="none" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 38 bowl
def bowl():
    b, bs, bl = FAM["azul"]
    d = "M 20 46 H 108 L 100 96 Q 98 108 64 108 Q 30 108 28 96 Z"
    p = steam(46)
    p.append(path_fill(d, b))
    p.append(path_fill("M 36 88 H 92 L 90 96 Q 88 104 64 104 Q 40 104 38 96 Z", bs))
    p.append(f'<ellipse cx="64" cy="46" rx="44" ry="8" fill="{bl}"/>')
    p.append(f'<ellipse cx="64" cy="46" rx="44" ry="8" fill="none" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(light_line(28, 56, 38, 56, bl, sw=6))
    p.append(path(d, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 cup
def cup():
    o, o_s, o_l = FAM["laranja"]
    d = "M 32 46 H 88 V 84 Q 88 100 64 100 Q 40 100 40 84 Z"
    p = steam(46)
    p.append(path_fill(d, WHITE))
    p.append(rect_fill(40, 88, 48, 12, 6, NEUTRAL_LIGHT))
    p.append(rect_fill(36, 46, 48, 8, 4, o))
    p.append(light_line(40, 54, 40, 68, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 88 58 Q 106 64 100 84", "none", sw=5, stroke=OUTLINE))
    p.append(line(22, 108, 106, 108, OUTLINE, sw=6))
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 40 mug
def mug():
    v, vs, vl = FAM["vermelho"]
    p = steam(40)
    p.append(rect_fill(28, 38, 62, 66, 10, v))
    p.append(rect_fill(28, 90, 62, 14, 7, vs))
    p.append(light_line(36, 46, 36, 62, vl, sw=6))
    p.append(rect(28, 38, 62, 66, 10, "none"))
    p.append(f'<ellipse cx="59" cy="42" rx="27" ry="6" fill="{FAM["laranja"][0]}"/>')
    p.append(f'<ellipse cx="59" cy="42" rx="27" ry="6" fill="none" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(double_path("M 90 52 Q 108 62 102 88", NEUTRAL_DARK, w=9, ow=19))
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 41 glass
def glass():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    d = "M 36 28 H 92 L 86 104 H 42 Z"
    p = []
    p.append(double_line(84, 14, 72, 44, v, w=7, ow=13))
    p.append(path_fill(d, cl))
    p.append(path_fill("M 40 60 H 88 L 85 104 H 43 Z", c))
    p.append(light_line(44, 36, 44, 52, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 tumbler
def tumbler():
    r, rs, rl = FAM["roxo"]
    g, gs, gl = FAM["verde"]
    d = "M 40 38 H 88 L 84 108 H 44 Z"
    p = []
    p.append(double_line(70, 12, 64, 32, g, w=7, ow=13))
    p.append(rect(36, 24, 56, 14, 7, NEUTRAL_DARK))
    p.append(path_fill(d, r))
    p.append(path_fill("M 44 92 H 84 L 83 108 H 45 Z", rs))
    p.append(light_line(48, 46, 48, 62, rl, sw=6))
    p.append(path(d, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 43 jar
def jar():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect(34, 20, 60, 16, 6, NEUTRAL_MID))
    for lx in (44, 64, 84):
        p.append(line(lx, 20, lx, 36, OUTLINE))
    p.append(rect_fill(38, 36, 52, 72, 10, cl))
    p.append(rect_fill(38, 78, 52, 30, 8, v))
    p.append(light_line(46, 44, 46, 60, WHITE, sw=6))
    p.append(rect(38, 36, 52, 72, 10, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 44 canister
def canister():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(64, 12, 5, OUTLINE))
    p.append(rect(36, 16, 56, 14, 7, NEUTRAL_DARK))
    p.append(rect_fill(40, 30, 48, 78, 10, b))
    p.append(rect_fill(40, 94, 48, 14, 7, bs))
    p.append(light_line(48, 38, 48, 54, bl, sw=6))
    p.append(rect(40, 30, 48, 78, 10, "none"))
    p.append(rect(48, 58, 32, 22, 6, WHITE, sw=4))
    p.append(line(54, 66, 74, 66, OUTLINE))
    p.append(line(54, 73, 68, 73, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 45 lunchbox
def lunchbox():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path("M 48 24 Q 64 10 80 24", "none", sw=5, stroke=OUTLINE))
    p.append(rect_fill(20, 30, 88, 24, 10, v))
    p.append(rect_fill(20, 44, 88, 10, 5, vs))
    p.append(rect_fill(20, 54, 88, 54, 10, NEUTRAL_LIGHT))
    p.append(light_line(28, 38, 44, 38, vl, sw=6))
    p.append(rect(20, 30, 88, 78, 10, "none"))
    p.append(line(20, 54, 108, 54, OUTLINE, sw=5))
    p.append(rect(58, 46, 12, 16, 4, OUTLINE))
    p.append(spark(114, 14, 6))
    return "".join(p)


# ---------------------------------------------------------------- 46 thermos
def thermos():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect(48, 12, 32, 16, 6, c))
    p.append(rect_fill(44, 28, 40, 80, 12, NEUTRAL_DARK))
    p.append(rect_fill(44, 94, 40, 14, 7, OUTLINE))
    p.append(light_line(50, 36, 50, 56, NEUTRAL_MID, sw=6))
    p.append(rect(44, 28, 40, 80, 12, "none"))
    p.append(rect_fill(44, 64, 40, 12, 0, c))
    p.append(line(44, 64, 84, 64, OUTLINE))
    p.append(line(44, 76, 84, 76, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 ice-cube-tray
def ice_cube_tray():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(18, 42, 92, 46, 8, b))
    p.append(rect_fill(18, 74, 92, 14, 7, bs))
    p.append(light_line(26, 50, 42, 50, bl, sw=6))
    p.append(rect(18, 42, 92, 46, 8, "none"))
    for cx in (26, 52, 78):
        p.append(rect(cx, 48, 24, 32, 4, WHITE, sw=4))
    p.append(spark(64, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 bottle-opener
def bottle_opener():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(56, 14, 16, 58, 8, o))
    p.append(rect_fill(56, 58, 16, 14, 7, o_s))
    p.append(light_line(60, 22, 60, 38, o_l, sw=6))
    p.append(rect(56, 14, 16, 58, 8, "none"))
    p.append(circ_fill(64, 22, 3, OUTLINE))
    p.append(circ(64, 92, 20, NEUTRAL_MID))
    p.append(circ(64, 92, 10, WHITE, sw=4))
    p.append(line(64, 72, 64, 80, OUTLINE, sw=5))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 49 can-opener
def can_opener():
    p = []
    p.append(rect_fill(48, 14, 32, 66, 10, NEUTRAL_DARK))
    p.append(light_line(56, 22, 56, 40, NEUTRAL_MID, sw=6))
    p.append(rect(48, 14, 32, 66, 10, "none"))
    p.append(circ_fill(64, 26, 4, WHITE))
    p.append(rect(80, 60, 12, 12, 5, NEUTRAL_MID, sw=4))
    p.append(circ(64, 94, 18, NEUTRAL_MID))
    p.append(line(64, 72, 64, 78, OUTLINE))
    p.append(line(64, 110, 64, 116, OUTLINE))
    p.append(line(42, 94, 48, 94, OUTLINE))
    p.append(line(80, 94, 86, 94, OUTLINE))
    p.append(circ_fill(64, 94, 6, OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 50 corkscrew
def corkscrew():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(28, 16, 72, 16, 8, o))
    p.append(rect_fill(28, 24, 72, 8, 4, o_s))
    p.append(light_line(36, 20, 52, 20, o_l, sw=5))
    p.append(rect(28, 16, 72, 16, 8, "none"))
    p.append(line(64, 32, 64, 52, OUTLINE, sw=6))
    p.append(path("M 64 52 C 44 58 44 66 64 70 C 84 74 84 82 64 86 C 44 90 44 98 64 102 L 64 112",
                  "none", sw=5, stroke=OUTLINE))
    p.append(spark(112, 20, 7))
    return "".join(p)


ICONS = [
    ("frying-pan", frying_pan), ("saucepan", saucepan), ("pot", pot),
    ("wok", wok), ("kettle", kettle), ("teapot", teapot),
    ("coffee-maker", coffee_maker), ("blender", blender), ("mixer", mixer),
    ("toaster", toaster), ("oven", oven), ("microwave", microwave),
    ("refrigerator", refrigerator), ("freezer", freezer),
    ("dishwasher", dishwasher), ("stove", stove),
    ("cutting-board", cutting_board), ("knife", knife), ("fork", fork),
    ("spoon", spoon), ("chopsticks", chopsticks), ("spatula", spatula),
    ("ladle", ladle), ("whisk", whisk), ("peeler", peeler),
    ("grater", grater), ("colander", colander), ("strainer", strainer),
    ("measuring-cup", measuring_cup), ("rolling-pin", rolling_pin),
    ("apron", apron), ("oven-mitt", oven_mitt), ("pot-holder", pot_holder),
    ("dish-towel", dish_towel), ("dish-soap", dish_soap),
    ("scrub-brush", scrub_brush), ("plate", plate), ("bowl", bowl),
    ("cup", cup), ("mug", mug), ("glass", glass), ("tumbler", tumbler),
    ("jar", jar), ("canister", canister), ("lunchbox", lunchbox),
    ("thermos", thermos), ("ice-cube-tray", ice_cube_tray),
    ("bottle-opener", bottle_opener), ("can-opener", can_opener),
    ("corkscrew", corkscrew),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
    print(f"{len(ICONS)} ícones gerados")
