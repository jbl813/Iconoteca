#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de JOIAS E BELEZA (source).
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
    """Grava svg/<nome>.svg; se já existir, NÃO sobrescreve."""
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print(f"AVISO {name}: já existe, NÃO sobrescrito")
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


def donut(cx, cy, ro, ri, fill):
    """Anel (aro): círculo externo menos interno, fill-rule evenodd."""
    d = (f"M {cx - ro} {cy} A {ro} {ro} 0 1 0 {cx + ro} {cy} "
         f"A {ro} {ro} 0 1 0 {cx - ro} {cy} Z "
         f"M {cx - ri} {cy} A {ri} {ri} 0 1 0 {cx + ri} {cy} "
         f"A {ri} {ri} 0 1 0 {cx - ri} {cy} Z")
    return path(d, fill, sw=6, stroke=OUTLINE, fill_rule="evenodd")


# ---------------------------------------------------------------- 1 diamond
def diamond():
    c, cs, cl = FAM["ciano"]
    d = "M 28 20 H 100 L 114 52 L 64 114 L 14 52 Z"
    p = []
    p.append(path_fill(d, c))
    p.append(path_fill("M 14 52 L 114 52 L 64 114 Z", cs))
    p.append(light_line(26, 30, 40, 44, cl, sw=7))
    p.append(path(d, "none"))
    p.append(line(14, 52, 114, 52, OUTLINE))
    p.append(line(64, 52, 64, 114, OUTLINE))
    p.append(line(40, 52, 64, 114, OUTLINE))
    p.append(line(88, 52, 64, 114, OUTLINE))
    p.append(line(28, 20, 40, 52, OUTLINE))
    p.append(line(100, 20, 88, 52, OUTLINE))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 ruby
def ruby():
    v, vs, vl = FAM["vermelho"]
    pts = "44,16 84,16 112,44 112,84 84,112 44,112 16,84 16,44"
    p = []
    p.append(polygon(pts, v))
    p.append(polygon("16,84 112,84 84,112 44,112", vs, sw=4))
    p.append(light_line(28, 32, 44, 24, vl, sw=7))
    p.append(polygon(pts, "none"))
    p.append(line(64, 16, 64, 112, OUTLINE))
    p.append(line(16, 64, 112, 64, OUTLINE))
    p.append(line(64, 64, 44, 16, OUTLINE))
    p.append(line(64, 64, 84, 16, OUTLINE))
    p.append(line(64, 64, 16, 84, OUTLINE))
    p.append(line(64, 64, 112, 84, OUTLINE))
    p.append(spark(108, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 3 emerald
def emerald():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(20, 20, 88, 88, 12, g))
    p.append(rect_fill(20, 88, 88, 20, 10, gs))
    p.append(light_line(30, 32, 48, 32, gl, sw=7))
    p.append(rect(20, 20, 88, 88, 12, "none"))
    p.append(rect(34, 34, 60, 60, 8, "none", sw=4))
    p.append(rect(48, 48, 32, 32, 6, "none", sw=4))
    p.append(line(20, 20, 34, 34, OUTLINE))
    p.append(line(108, 20, 94, 34, OUTLINE))
    p.append(line(20, 108, 34, 94, OUTLINE))
    p.append(line(108, 108, 94, 94, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 sapphire
def sapphire():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(ell_fill(64, 64, 42, 50, b))
    p.append(path_fill("M 24 84 A 42 50 0 0 0 104 84 Z", bs))
    p.append(light_line(36, 32, 50, 22, bl, sw=7))
    p.append(ell(64, 64, 42, 50, "none"))
    p.append(line(64, 14, 64, 114, OUTLINE))
    p.append(line(22, 64, 106, 64, OUTLINE))
    p.append(line(34, 28, 94, 100, OUTLINE))
    p.append(line(94, 28, 34, 100, OUTLINE))
    p.append(spark(108, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 pearl
def pearl():
    p = []
    p.append(circ_fill(64, 66, 50, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 66, 50, 90, NEUTRAL_MID))
    p.append(light_line(30, 42, 48, 26, WHITE, sw=10))
    p.append(circ(64, 66, 50, "none"))
    p.append(circ_fill(48, 48, 8, WHITE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 6 gem
def gem():
    r, rs, rl = FAM["roxo"]
    pts = "64,14 108,38 108,90 64,114 20,90 20,38"
    p = []
    p.append(polygon(pts, r))
    p.append(polygon("20,90 108,90 64,114", rs, sw=4))
    p.append(light_line(34, 28, 48, 20, rl, sw=7))
    p.append(polygon(pts, "none"))
    for x2, y2 in [(64, 14), (108, 38), (108, 90), (64, 114), (20, 90), (20, 38)]:
        p.append(line(64, 64, x2, y2, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 7 crystal
def crystal():
    c, cs, cl = FAM["ciano"]
    d_mid = "M 52 112 V 44 L 64 16 L 76 44 V 112 Z"
    d_l = "M 26 112 V 68 L 38 46 L 50 68 V 112 Z"
    d_r = "M 78 112 V 68 L 90 46 L 102 68 V 112 Z"
    p = []
    p.append(path_fill(d_l, cl))
    p.append(path_fill(d_r, cl))
    p.append(path_fill(d_mid, c))
    p.append(path_fill("M 52 92 H 76 V 112 H 52 Z", cs))
    p.append(light_line(58, 28, 62, 42, WHITE, sw=6))
    p.append(path(d_mid, "none"))
    p.append(path(d_l, "none", sw=5))
    p.append(path(d_r, "none", sw=5))
    p.append(line(64, 44, 64, 112, OUTLINE))
    p.append(line(38, 68, 38, 112, OUTLINE))
    p.append(line(90, 68, 90, 112, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 8 gold-bar
def gold_bar():
    a, a_s, a_l = FAM["amarelo"]
    d_top = "M 44 34 H 84 L 92 48 H 36 Z"
    d_front = "M 36 48 H 92 L 106 86 H 22 Z"
    p = []
    p.append(path_fill(d_top, a_l))
    p.append(path_fill(d_front, a))
    p.append(rect_fill(24, 74, 80, 12, 6, a_s))
    p.append(light_line(30, 56, 44, 56, a_l, sw=6))
    p.append(path(d_top, "none", sw=4))
    p.append(path(d_front, "none"))
    p.append(line(56, 48, 52, 86, OUTLINE))
    p.append(line(72, 48, 76, 86, OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 9 gold-chain
def gold_chain():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for i, (cx, cy) in enumerate([(24, 24), (40, 40), (56, 56),
                                  (72, 72), (88, 88), (104, 104)]):
        p.append(circ(cx, cy, 12, a if i % 2 == 0 else a_l, sw=5))
    p.append(light_line(18, 18, 26, 12, WHITE, sw=5))
    p.append(light_line(50, 50, 58, 44, WHITE, sw=5))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 silver-chain
def silver_chain():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for i, (cx, cy) in enumerate([(24, 48), (40, 62), (56, 70),
                                  (72, 70), (88, 62), (104, 48)]):
        p.append(circ(cx, cy, 11, NEUTRAL_LIGHT if i % 2 == 0 else NEUTRAL_MID, sw=5))
    p.append(light_line(18, 42, 26, 36, WHITE, sw=5))
    p.append(line(64, 80, 64, 82, OUTLINE))
    p.append(circ(64, 90, 8, a, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 11 pendant
def pendant():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 64 58 L 84 78 L 64 106 L 44 78 Z"
    p = []
    p.append(double_path("M 16 16 Q 64 66 112 16", a, w=8, ow=18))
    p.append(circ(64, 52, 8, a, sw=4))
    p.append(path_fill(d, c))
    p.append(path_fill("M 44 78 L 84 78 L 64 106 Z", cs))
    p.append(light_line(52, 66, 60, 60, cl, sw=5))
    p.append(path(d, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 12 charm
def charm():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 64 108 C 40 92 26 74 34 58 C 40 46 56 44 64 56 "
         "C 72 44 88 46 94 58 C 102 74 88 92 64 108 Z")
    p = []
    p.append(circ(64, 26, 11, a, sw=5))
    p.append(line(64, 37, 64, 46, OUTLINE))
    p.append(path_fill(d, r))
    p.append(path_fill("M 42 94 Q 64 110 86 94 L 86 98 Q 64 112 42 98 Z", rs))
    p.append(light_line(40, 62, 50, 54, rl, sw=6))
    p.append(path(d, "none"))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 13 anklet
def anklet():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 16 36 Q 64 104 112 36", a, w=8, ow=18))
    p.append(circ(36, 68, 9, c, sw=4))
    p.append(circ(64, 82, 10, r, sw=4))
    p.append(circ(92, 68, 9, g, sw=4))
    p.append(light_line(22, 40, 32, 48, a_l, sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 toe-ring
def toe_ring():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(donut(64, 72, 34, 22, a))
    p.append(path("M 34 88 A 34 34 0 0 0 94 88", "none", sw=8, stroke=a_s))
    p.append(light_line(44, 56, 54, 48, a_l, sw=6))
    p.append(polygon("52,26 76,26 64,44", c, sw=4))
    p.append(rect(56, 40, 16, 8, 4, a, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 15 nose-ring
def nose_ring():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(donut(64, 64, 36, 24, a))
    p.append(path("M 32 82 A 36 36 0 0 0 96 82", "none", sw=8, stroke=a_s))
    p.append(light_line(36, 40, 48, 32, a_l, sw=6))
    p.append(circ(64, 100, 9, r, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 16 lipstick
def lipstick():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 48 18 H 74 L 80 30 V 64 H 48 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 48 52 H 80 V 64 H 48 Z", vs))
    p.append(light_line(54, 24, 54, 40, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(38, 64, 52, 48, 8, a))
    p.append(rect_fill(38, 98, 52, 14, 7, a_s))
    p.append(rect(38, 64, 52, 48, 8, "none"))
    p.append(line(38, 76, 90, 76, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 17 lip-gloss
def lip_gloss():
    r, rs, rl = FAM["rosa"]
    ro, ros, rol = FAM["roxo"]
    p = []
    p.append(rect_fill(42, 48, 44, 64, 12, r))
    p.append(rect_fill(42, 96, 44, 16, 8, rs))
    p.append(rect_fill(50, 66, 28, 20, 6, WHITE))
    p.append(rect(42, 48, 44, 64, 12, "none"))
    p.append(light_line(48, 56, 48, 72, rl, sw=6))
    p.append(rect(52, 14, 24, 34, 6, ro, sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 mascara
def mascara():
    ro, ros, rol = FAM["roxo"]
    p = []
    p.append(rect_fill(28, 60, 36, 52, 10, ro))
    p.append(rect_fill(28, 96, 36, 16, 8, ros))
    p.append(rect_fill(34, 72, 24, 8, 4, WHITE))
    p.append(rect(28, 60, 36, 52, 10, "none"))
    p.append(line(60, 60, 96, 24, OUTLINE, sw=6))
    p.append(polygon("94,30 104,20 112,28 102,38", ros, sw=4))
    p.append(line(100, 26, 112, 14, OUTLINE))
    p.append(line(98, 32, 110, 20, OUTLINE))
    p.append(spark(16, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 eyeliner
def eyeliner():
    b, bs, bl = FAM["azul"]
    d = "M 30 98 L 90 38 L 100 48 L 40 108 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 36 102 L 96 42 L 100 48 L 40 108 Z", bs))
    p.append(light_line(40, 92, 56, 76, bl, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("90,38 104,24 108,28 100,48", OUTLINE, sw=4))
    p.append(line(78, 50, 88, 60, WHITE, sw=5))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 20 eyeshadow
def eyeshadow():
    ro, ros, rol = FAM["roxo"]
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(18, 34, 92, 60, 14, rol))
    p.append(rect_fill(18, 80, 92, 14, 7, ro))
    p.append(rect(18, 34, 92, 60, 14, "none"))
    p.append(light_line(26, 42, 40, 42, WHITE, sw=6))
    p.append(circ(40, 64, 13, r, sw=4))
    p.append(circ(64, 64, 13, a, sw=4))
    p.append(circ(88, 64, 13, b, sw=4))
    p.append(rect_fill(24, 100, 80, 10, 5, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 21 blush
def blush():
    r, rs, rl = FAM["rosa"]
    ro, ros, rol = FAM["roxo"]
    p = []
    p.append(circ_fill(64, 58, 42, r))
    p.append(shadow_cap_circle(64, 58, 42, 76, rs))
    p.append(light_line(34, 36, 48, 26, rl, sw=8))
    p.append(circ(64, 58, 42, "none"))
    p.append(circ(64, 58, 28, rl, sw=4))
    p.append(polygon("84,88 96,76 104,84 92,96", ro, sw=4))
    p.append(line(92, 94, 108, 110, OUTLINE, sw=6))
    p.append(spark(16, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 22 foundation
def foundation():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(56, 16, 16, 20, 4, OUTLINE))
    p.append(rect_fill(56, 22, 26, 10, 5, OUTLINE))
    p.append(rect_fill(42, 36, 44, 76, 12, o_l))
    p.append(rect_fill(42, 96, 44, 16, 8, o))
    p.append(rect(42, 36, 44, 76, 12, "none"))
    p.append(rect_fill(50, 60, 28, 28, 6, WHITE))
    p.append(circ_fill(64, 74, 6, o))
    p.append(light_line(48, 44, 48, 56, WHITE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 powder
def powder():
    r, rs, rl = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(circ_fill(64, 66, 44, r))
    p.append(shadow_cap_circle(64, 66, 44, 88, rs))
    p.append(light_line(34, 44, 48, 34, rl, sw=7))
    p.append(circ(64, 66, 44, "none"))
    p.append(circ(64, 66, 30, o_l, sw=4))
    p.append(circ_fill(52, 58, 4, WHITE))
    p.append(circ_fill(72, 66, 4, WHITE))
    p.append(circ_fill(60, 78, 4, WHITE))
    p.append(rect_fill(56, 108, 16, 8, 4, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 perfume
def perfume():
    c, cs, cl = FAM["ciano"]
    d = ("M 52 44 V 34 H 76 V 44 Q 90 50 90 64 V 100 "
         "A 12 12 0 0 1 78 112 H 50 A 12 12 0 0 1 38 100 V 64 Q 38 50 52 44 Z")
    p = []
    p.append(path_fill(d, cl))
    p.append(path_fill("M 44 76 H 84 V 100 A 6 6 0 0 1 78 106 H 50 A 6 6 0 0 1 44 100 Z", c))
    p.append(rect_fill(44, 100, 40, 12, 6, cs))
    p.append(light_line(46, 52, 46, 66, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(58, 22, 12, 12, 4, OUTLINE))
    p.append(rect_fill(52, 84, 24, 14, 4, WHITE))
    p.append(circ_fill(82, 18, 3, OUTLINE))
    p.append(circ_fill(90, 14, 3, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 25 cologne
def cologne():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(52, 14, 24, 20, 6, NEUTRAL_DARK))
    p.append(rect(52, 14, 24, 20, 6, "none", sw=4))
    p.append(rect_fill(42, 34, 44, 78, 10, b))
    p.append(rect_fill(42, 96, 44, 16, 8, bs))
    p.append(rect(42, 34, 44, 78, 10, "none"))
    p.append(rect_fill(50, 58, 28, 30, 6, WHITE))
    p.append(line(56, 68, 72, 68, OUTLINE))
    p.append(line(56, 78, 72, 78, OUTLINE))
    p.append(light_line(48, 42, 48, 54, bl, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 26 nail-polish
def nail_polish():
    v, vs, vl = FAM["vermelho"]
    d = ("M 42 62 Q 42 50 64 50 Q 86 50 86 62 V 100 "
         "A 12 12 0 0 1 74 112 H 54 A 12 12 0 0 1 42 100 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 42 96 A 12 12 0 0 0 86 96 V 100 A 12 12 0 0 1 74 112 H 54 A 12 12 0 0 1 42 100 Z", vs))
    p.append(light_line(50, 60, 50, 74, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(52, 78, 24, 16, 4, WHITE))
    p.append(rect_fill(54, 14, 20, 36, 6, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 27 manicure
def manicure():
    r, rs, rl = FAM["rosa"]
    d = "M 26 110 L 90 46 L 102 58 L 38 116 Z"
    p = []
    p.append(ell_fill(42, 38, 22, 28, rl))
    p.append(ell(42, 38, 22, 28, "none", sw=5))
    p.append(path("M 28 34 A 16 16 0 0 1 56 34", "none", sw=4, stroke=OUTLINE))
    p.append(light_line(30, 26, 38, 20, WHITE, sw=5))
    p.append(path_fill(d, r))
    p.append(path_fill("M 30 106 L 94 42 L 102 58 L 38 116 Z", rs))
    p.append(path(d, "none"))
    p.append(circ_fill(48, 94, 3, OUTLINE))
    p.append(circ_fill(64, 78, 3, OUTLINE))
    p.append(circ_fill(80, 62, 3, OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 pedicure
def pedicure():
    r, rs, rl = FAM["rosa"]
    d = ("M 26 110 V 72 Q 26 48 46 38 L 54 20 Q 56 12 64 14 "
         "Q 70 16 70 24 L 72 36 Q 92 46 98 68 Q 104 92 98 110 Z")
    p = []
    p.append(path_fill(d, rl))
    p.append(path_fill("M 26 96 H 98 Q 100 104 96 110 H 26 Z", rs))
    p.append(light_line(32, 60, 40, 48, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(ell(60, 28, 8, 10, WHITE, sw=4))
    p.append(ell(76, 44, 6, 8, WHITE, sw=4))
    p.append(ell(86, 58, 6, 8, WHITE, sw=4))
    p.append(ell(92, 74, 6, 8, WHITE, sw=4))
    p.append(ell(95, 88, 5, 7, WHITE, sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 29 hair-dryer
def hair_dryer():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(polygon("14,52 40,44 40,76 14,68", NEUTRAL_MID, sw=5))
    p.append(rect_fill(40, 40, 56, 40, 20, o))
    p.append(rect_fill(40, 68, 56, 12, 8, o_s))
    p.append(rect(40, 40, 56, 40, 20, "none"))
    p.append(circ(96, 60, 14, o_s, sw=5))
    p.append(light_line(48, 48, 62, 48, o_l, sw=6))
    p.append(line(20, 52, 32, 52, OUTLINE))
    p.append(line(20, 68, 32, 68, OUTLINE))
    p.append(rect_fill(52, 80, 20, 32, 8, NEUTRAL_DARK))
    p.append(rect(52, 80, 20, 32, 8, "none", sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 curling-iron
def curling_iron():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 26 88 L 88 26", NEUTRAL_DARK, w=6, ow=14))
    p.append(double_path("M 34 96 L 96 34", r, w=14, ow=24))
    p.append(circ(100, 30, 8, a, sw=4))
    p.append(polygon("18,96 30,84 44,98 32,110", NEUTRAL_DARK, sw=4))
    p.append(circ_fill(70, 60, 4, WHITE))
    p.append(light_line(44, 86, 54, 76, rl, sw=6))
    p.append(spark(16, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 straightener
def straightener():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    d1 = "M 18 34 L 100 62 V 82 L 18 54 Z"
    d2 = "M 18 94 L 100 82 V 62 L 18 110 Z"
    p = []
    p.append(path_fill(d1, ro))
    p.append(path_fill(d2, ro))
    p.append(path_fill("M 18 102 L 100 78 V 82 L 18 110 Z", ros))
    p.append(light_line(28, 40, 48, 46, rol, sw=6))
    p.append(path(d1, "none"))
    p.append(path(d2, "none"))
    p.append(line(22, 44, 96, 70, OUTLINE))
    p.append(line(22, 100, 96, 74, OUTLINE))
    p.append(circ(104, 72, 10, a, sw=4))
    p.append(spark(16, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 hairbrush
def hairbrush():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(ell_fill(58, 46, 38, 30, ro))
    p.append(ell_fill(66, 58, 24, 12, ros))
    p.append(light_line(30, 30, 42, 24, rol, sw=6))
    p.append(ell(58, 46, 38, 30, "none"))
    for cx, cy in [(40, 34), (58, 30), (76, 34), (40, 50), (58, 46), (76, 50)]:
        p.append(circ_fill(cx, cy, 4, WHITE))
    p.append(rect_fill(46, 72, 24, 40, 10, a))
    p.append(rect(46, 72, 24, 40, 10, "none", sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 comb
def comb():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(12, 26, 104, 18, 9, b))
    p.append(rect_fill(12, 38, 104, 6, 3, bs))
    p.append(light_line(20, 32, 38, 32, bl, sw=5))
    p.append(rect(12, 26, 104, 18, 9, "none"))
    for x in (18, 30, 42, 54, 66, 78, 90, 102):
        p.append(rect(x, 44, 8, 52, 4, b, sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 34 vanity
def vanity():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(circ_fill(64, 42, 30, cl))
    p.append(light_line(44, 28, 56, 20, WHITE, sw=7))
    p.append(circ(64, 42, 30, "none"))
    p.append(line(64, 72, 64, 80, OUTLINE, sw=6))
    p.append(rect_fill(20, 80, 88, 12, 6, r))
    p.append(rect(20, 80, 88, 12, 6, "none"))
    p.append(rect_fill(48, 84, 32, 8, 4, rs))
    p.append(line(28, 92, 28, 112, OUTLINE, sw=6))
    p.append(line(100, 92, 100, 112, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 35 makeup-bag
def makeup_bag():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 22 58 Q 22 44 38 44 H 90 Q 106 44 106 58 "
         "L 110 98 Q 110 112 96 112 H 32 Q 18 112 18 98 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(rect_fill(22, 98, 84, 14, 7, rs))
    p.append(light_line(30, 52, 46, 52, rl, sw=6))
    p.append(path(d, "none"))
    p.append(line(22, 58, 106, 58, OUTLINE))
    p.append(rect_fill(60, 58, 10, 14, 4, a))
    p.append(rect(60, 58, 10, 14, 4, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 36 cosmetic-case
def cosmetic_case():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 44 34 Q 44 18 64 18 Q 84 18 84 34", OUTLINE, w=8, ow=18))
    p.append(rect_fill(18, 34, 92, 62, 12, ro))
    p.append(rect_fill(18, 82, 92, 14, 7, ros))
    p.append(rect(18, 34, 92, 62, 12, "none"))
    p.append(line(18, 60, 110, 60, OUTLINE))
    p.append(light_line(26, 42, 42, 42, rol, sw=6))
    p.append(rect_fill(56, 54, 16, 14, 4, a))
    p.append(rect(56, 54, 16, 14, 4, "none", sw=4))
    p.append(spark(16, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 37 face-cream
def face_cream():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(path("M 50 38 Q 58 30 64 38 Q 70 30 78 38", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(28, 30, 72, 16, 8, b))
    p.append(rect(28, 30, 72, 16, 8, "none", sw=5))
    p.append(rect_fill(32, 46, 64, 62, 12, WHITE))
    p.append(rect_fill(32, 94, 64, 14, 7, NEUTRAL_MID))
    p.append(rect(32, 46, 64, 62, 12, "none"))
    p.append(rect_fill(44, 64, 40, 26, 6, r))
    p.append(light_line(38, 54, 38, 66, NEUTRAL_LIGHT, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 38 serum
def serum():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ(64, 20, 10, a, sw=4))
    p.append(rect_fill(58, 30, 12, 22, 4, NEUTRAL_DARK))
    p.append(rect(58, 30, 12, 22, 4, "none", sw=4))
    p.append(rect_fill(44, 52, 40, 60, 10, gl))
    p.append(rect_fill(44, 98, 40, 14, 7, g))
    p.append(rect(44, 52, 40, 60, 10, "none"))
    p.append(rect_fill(52, 70, 24, 22, 5, WHITE))
    p.append(path_fill("M 64 74 Q 70 82 64 86 Q 58 82 64 74 Z", g))
    p.append(light_line(50, 60, 50, 72, WHITE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 moisturizer
def moisturizer():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(44, 24, 40, 8, 4, cs))
    p.append(rect_fill(44, 30, 40, 68, 10, c))
    p.append(rect_fill(44, 84, 40, 14, 7, cs))
    p.append(rect(44, 30, 40, 68, 10, "none"))
    p.append(light_line(50, 38, 50, 50, cl, sw=6))
    p.append(circ(64, 58, 12, WHITE, sw=4))
    p.append(rect_fill(50, 98, 28, 14, 6, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 40 sunscreen
def sunscreen():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(52, 16, 24, 18, 6, a))
    p.append(rect(52, 16, 24, 18, 6, "none", sw=4))
    p.append(rect_fill(42, 34, 44, 78, 10, a))
    p.append(rect_fill(42, 98, 44, 14, 7, a_s))
    p.append(rect(42, 34, 44, 78, 10, "none"))
    p.append(light_line(48, 42, 48, 54, a_l, sw=6))
    p.append(circ(64, 58, 11, WHITE, sw=4))
    p.append(line(64, 41, 64, 47, OUTLINE))
    p.append(line(64, 69, 64, 75, OUTLINE))
    p.append(line(47, 58, 53, 58, OUTLINE))
    p.append(line(75, 58, 81, 58, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 41 face-mask
def face_mask():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(ell_fill(64, 64, 42, 50, WHITE))
    p.append(ell_fill(72, 88, 26, 14, NEUTRAL_LIGHT))
    p.append(light_line(36, 30, 50, 22, bl, sw=6))
    p.append(ell(64, 64, 42, 50, "none"))
    p.append(ell_fill(48, 56, 8, 5, OUTLINE))
    p.append(ell_fill(80, 56, 8, 5, OUTLINE))
    p.append(line(64, 62, 64, 74, OUTLINE))
    p.append(path("M 52 84 Q 64 92 76 84", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 22 64 Q 10 64 12 78", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 106 64 Q 118 64 116 78", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 facial-roller
def facial_roller():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(26, 22, 76, 26, 13, r))
    p.append(rect_fill(26, 38, 76, 10, 5, rs))
    p.append(rect(26, 22, 76, 26, 13, "none"))
    p.append(light_line(34, 30, 50, 30, rl, sw=6))
    p.append(line(40, 48, 56, 66, OUTLINE, sw=5))
    p.append(line(88, 48, 72, 66, OUTLINE, sw=5))
    p.append(rect_fill(56, 66, 16, 46, 8, a))
    p.append(rect(56, 66, 16, 46, 8, "none", sw=5))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 43 bath-bomb
def bath_bomb():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(circ_fill(64, 64, 46, r))
    p.append(shadow_cap_circle(64, 64, 46, 86, rs))
    p.append(light_line(34, 40, 50, 28, rl, sw=9))
    p.append(circ(64, 64, 46, "none"))
    p.append(circ_fill(48, 52, 6, WHITE))
    p.append(circ_fill(78, 44, 5, WHITE))
    p.append(circ_fill(84, 72, 6, WHITE))
    p.append(circ_fill(52, 80, 5, WHITE))
    p.append(path("M 40 66 L 56 74 L 48 88", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 44 soap-bar
def soap_bar():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(circ(44, 28, 8, WHITE, sw=4))
    p.append(circ(64, 22, 10, WHITE, sw=4))
    p.append(circ(84, 30, 7, WHITE, sw=4))
    p.append(rect_fill(22, 46, 84, 42, 20, o_l))
    p.append(rect_fill(22, 74, 84, 14, 7, o))
    p.append(rect(22, 46, 84, 42, 20, "none"))
    p.append(path("M 34 58 Q 44 50 54 58 Q 64 50 74 58 Q 84 50 94 58",
                  "none", sw=4, stroke=OUTLINE))
    p.append(light_line(30, 66, 44, 66, WHITE, sw=6))
    p.append(spark(14, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 45 shampoo
def shampoo():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(56, 14, 16, 18, 4, OUTLINE))
    p.append(rect_fill(56, 20, 26, 10, 5, OUTLINE))
    p.append(rect_fill(44, 32, 40, 80, 10, g))
    p.append(rect_fill(44, 98, 40, 14, 7, gs))
    p.append(rect(44, 32, 40, 80, 10, "none"))
    p.append(rect_fill(50, 58, 28, 30, 6, WHITE))
    p.append(path_fill("M 64 62 Q 71 71 64 76 Q 57 71 64 62 Z", g))
    p.append(light_line(50, 40, 50, 52, gl, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 conditioner
def conditioner():
    b, bs, bl = FAM["azul"]
    d = ("M 46 34 Q 46 22 64 22 Q 82 22 82 34 L 86 52 V 88 "
         "A 12 12 0 0 1 74 100 H 54 A 12 12 0 0 1 42 88 V 52 Z")
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 42 86 H 86 V 88 A 12 12 0 0 1 74 100 H 54 A 12 12 0 0 1 42 88 Z", bs))
    p.append(light_line(50, 40, 50, 52, bl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(52, 58, 24, 22, 5, WHITE))
    p.append(path("M 56 66 Q 60 62 64 66 Q 68 70 72 66", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(50, 100, 28, 12, 6, NEUTRAL_DARK))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 body-lotion
def body_lotion():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(rect_fill(54, 16, 20, 18, 4, OUTLINE))
    p.append(rect_fill(54, 22, 28, 10, 5, OUTLINE))
    p.append(rect_fill(38, 34, 52, 78, 12, rl))
    p.append(rect_fill(38, 98, 52, 14, 7, r))
    p.append(rect(38, 34, 52, 78, 12, "none"))
    p.append(rect_fill(48, 60, 32, 28, 6, WHITE))
    p.append(path_fill("M 64 80 C 58 75 56 71 58 68 C 60 66 63 66 64 69 "
                       "C 65 66 68 66 70 68 C 72 71 70 75 64 80 Z", r))
    p.append(light_line(44, 42, 44, 54, WHITE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 deodorant
def deodorant():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 46 40 Q 46 22 64 22 Q 82 22 82 40 Z", cl))
    p.append(path("M 46 40 Q 46 22 64 22 Q 82 22 82 40 Z", "none", sw=5))
    p.append(rect_fill(44, 40, 40, 72, 10, c))
    p.append(rect_fill(44, 98, 40, 14, 7, cs))
    p.append(rect(44, 40, 40, 72, 10, "none"))
    p.append(rect_fill(44, 100, 40, 12, 6, NEUTRAL_DARK))
    p.append(line(52, 56, 76, 56, WHITE))
    p.append(line(52, 66, 76, 66, WHITE))
    p.append(light_line(50, 48, 50, 60, cl, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 49 razor
def razor():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 30 102 L 88 44", b, w=12, ow=22))
    p.append(line(40, 92, 48, 84, WHITE))
    p.append(line(48, 84, 56, 76, WHITE))
    p.append(polygon("80,54 96,32 116,48 100,70", NEUTRAL_MID, sw=5))
    p.append(line(86, 48, 104, 64, OUTLINE))
    p.append(line(91, 41, 109, 57, OUTLINE))
    p.append(spark(16, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 50 tweezers
def tweezers():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(polygon("46,14 58,14 66,104 54,104", a))
    p.append(polygon("70,14 82,14 74,104 62,104", a_s))
    p.append(polygon("54,104 74,104 64,114", a_s, sw=4))
    p.append(light_line(50, 24, 54, 40, a_l, sw=5))
    p.append(spark(110, 16, 7))
    return "".join(p)


ICONS = [
    ("diamond", diamond), ("ruby", ruby), ("emerald", emerald),
    ("sapphire", sapphire), ("pearl", pearl), ("gem", gem),
    ("crystal", crystal), ("gold-bar", gold_bar), ("gold-chain", gold_chain),
    ("silver-chain", silver_chain), ("pendant", pendant), ("charm", charm),
    ("anklet", anklet), ("toe-ring", toe_ring), ("nose-ring", nose_ring),
    ("lipstick", lipstick), ("lip-gloss", lip_gloss), ("mascara", mascara),
    ("eyeliner", eyeliner), ("eyeshadow", eyeshadow), ("blush", blush),
    ("foundation", foundation), ("powder", powder), ("perfume", perfume),
    ("cologne", cologne), ("nail-polish", nail_polish),
    ("manicure", manicure), ("pedicure", pedicure),
    ("hair-dryer", hair_dryer), ("curling-iron", curling_iron),
    ("straightener", straightener), ("hairbrush", hairbrush),
    ("comb", comb), ("vanity", vanity), ("makeup-bag", makeup_bag),
    ("cosmetic-case", cosmetic_case), ("face-cream", face_cream),
    ("serum", serum), ("moisturizer", moisturizer),
    ("sunscreen", sunscreen), ("face-mask", face_mask),
    ("facial-roller", facial_roller), ("bath-bomb", bath_bomb),
    ("soap-bar", soap_bar), ("shampoo", shampoo),
    ("conditioner", conditioner), ("body-lotion", body_lotion),
    ("deodorant", deodorant), ("razor", razor), ("tweezers", tweezers),
]

if __name__ == "__main__":
    done, skipped = 0, 0
    for name, fn in ICONS:
        if save(name, fn()):
            done += 1
        else:
            skipped += 1
    print(f"{done} ícones gravados, {skipped} já existiam (não sobrescritos)")
