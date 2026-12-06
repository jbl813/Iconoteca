#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de COMIDA E BEBIDA (source).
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
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")


def fruit(cx, cy, r, fam):
    """Círculo apertado: base + sombra (calota) + luz + contorno."""
    base, sh, li = FAM[fam]
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + 20, sh),
            light_line(cx - 30, cy - 22, cx - 14, cy - 36, li, sw=10),
            circ(cx, cy, r, "none")]


def leaf(x, y, w, h):
    """Folha apontando para cima-direita, base em (x, y)."""
    g, gs, gl = FAM["verde"]
    d = (f"M {x} {y} Q {x + w * 0.4} {y - h} {x + w} {y - h * 0.7} "
         f"Q {x + w * 0.7} {y + h * 0.2} {x} {y} Z")
    return path(d, g, sw=4)


def stem(x1, y1, x2, y2, sw=6):
    return line(x1, y1, x2, y2, OUTLINE, sw=sw)


def circle_d(cx, cy, r):
    return (f"M {cx - r} {cy} A {r} {r} 0 1 0 {cx + r} {cy} "
            f"A {r} {r} 0 1 0 {cx - r} {cy} Z")


# ---------------------------------------------------------------- 1 apple
def apple():
    p = fruit(64, 70, 44, "vermelho")
    p.append(stem(64, 28, 64, 14))
    p.append(leaf(66, 20, 26, 14))
    p.append(spark(14, 52, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 banana
def banana():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 34 34 Q 36 100 98 92", a, w=16, ow=26))
    p.append(circ_fill(34, 34, 7, a_s))
    p.append(circ_fill(98, 92, 7, a_s))
    p.append(light_line(44, 52, 52, 72, a_l, sw=6))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 3 orange
def orange():
    p = fruit(64, 66, 46, "laranja")
    p.append(stem(64, 22, 64, 10))
    p.append(leaf(66, 16, 26, 14))
    p.append(spark(14, 30, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 strawberry
def strawberry():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    d = ("M 30 54 Q 26 30 46 26 Q 64 20 82 26 Q 102 30 98 54 "
         "Q 94 92 64 114 Q 34 92 30 54 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 40 30 L 52 12 L 64 28 L 76 12 L 88 30 Q 64 40 40 30 Z", g))
    p.append(path(d, "none"))
    p.append(path("M 40 30 L 52 12 L 64 28 L 76 12 L 88 30 Q 64 40 40 30 Z", "none", sw=4))
    p.append(path_fill("M 40 92 Q 64 112 88 92 Q 64 100 40 92 Z", vs))
    p.append(light_line(38, 44, 52, 34, vl, sw=7))
    for sx, sy in [(48, 56), (80, 56), (64, 66), (56, 80), (72, 80)]:
        p.append(circ_fill(sx, sy, 4, WHITE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 5 grapes
def grapes():
    r, rs, rl = FAM["roxo"]
    p = []
    for cx, cy, fill in [(52, 46, r), (76, 46, r), (40, 66, r), (64, 66, r),
                         (88, 66, r), (52, 86, rs), (76, 86, rs), (64, 104, rs)]:
        p.append(circ(cx, cy, 13, fill, sw=5))
    p.append(stem(64, 34, 64, 18))
    p.append(leaf(66, 22, 24, 12))
    p.append(light_line(44, 40, 52, 34, rl, sw=6))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 6 watermelon
def watermelon():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    d_out = "M 14 66 A 50 50 0 0 0 114 66 Z"
    d_in = "M 22 66 A 42 42 0 0 0 106 66 Z"
    p = []
    p.append(path_fill(d_out, g))
    p.append(path_fill(d_in, v))
    p.append(path(d_out, "none"))
    p.append(path(d_in, "none", sw=4))
    p.append(path("M 26 66 A 42 42 0 0 0 102 66", "none", sw=8, stroke=vs))
    p.append(light_line(24, 86, 32, 94, gl, sw=6))
    for sx, sy in [(44, 82), (64, 74), (84, 82), (54, 94), (74, 94)]:
        p.append(circ_fill(sx, sy, 4, OUTLINE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 7 lemon
def lemon():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(16, 66, 8, a))
    p.append(circ_fill(112, 66, 8, a))
    p.append(f'<ellipse cx="64" cy="66" rx="48" ry="32" fill="{a}"/>')
    p.append(f'<ellipse cx="78" cy="82" rx="26" ry="10" fill="{a_s}"/>')
    p.append(light_line(30, 52, 46, 44, a_l, sw=7))
    p.append(f'<ellipse cx="64" cy="66" rx="48" ry="32" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(circ(16, 66, 8, a, sw=5))
    p.append(circ(112, 66, 8, a, sw=5))
    p.append(leaf(70, 34, 24, 12))
    p.append(spark(108, 16, 8))
    return "".join(p)


# ---------------------------------------------------------------- 8 cherry
def cherry():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(44, 70, 72, 24, OUTLINE, sw=5))
    p.append(line(84, 70, 72, 24, OUTLINE, sw=5))
    p.append(leaf(74, 26, 24, 12))
    p.append(circ_fill(44, 88, 20, v))
    p.append(circ_fill(84, 88, 20, v))
    p.append(path_fill("M 30 96 A 20 20 0 0 0 58 96 Z", vs))
    p.append(path_fill("M 70 96 A 20 20 0 0 0 98 96 Z", vs))
    p.append(light_line(32, 80, 40, 72, vl, sw=6))
    p.append(light_line(72, 80, 80, 72, vl, sw=6))
    p.append(circ(44, 88, 20, "none"))
    p.append(circ(84, 88, 20, "none"))
    p.append(spark(112, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 9 peach
def peach():
    o, o_s, o_l = FAM["laranja"]
    p = fruit(64, 66, 46, "laranja")
    p.append(path("M 64 22 Q 56 60 64 100", "none", sw=4, stroke=OUTLINE))
    p.append(stem(64, 22, 64, 10))
    p.append(leaf(66, 16, 26, 14))
    p.append(spark(14, 30, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 mango
def mango():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(f'<ellipse cx="64" cy="66" rx="36" ry="48" fill="{o}"/>')
    p.append(f'<ellipse cx="76" cy="92" rx="22" ry="14" fill="{o_s}"/>')
    p.append(circ_fill(84, 84, 13, FAM["rosa"][2]))
    p.append(light_line(44, 40, 54, 30, o_l, sw=7))
    p.append(f'<ellipse cx="64" cy="66" rx="36" ry="48" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(stem(64, 20, 64, 10))
    p.append(leaf(66, 16, 24, 12))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 11 pineapple
def pineapple():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    for x1, y1, x2, y2 in [(44, 46, 52, 14), (56, 46, 64, 12), (68, 46, 76, 14)]:
        p.append(polygon(f"{x1},{y1} {x2},{y2} {x2 + 8},{y1}", g, sw=4))
    p.append(f'<ellipse cx="64" cy="78" rx="36" ry="38" fill="{a}"/>')
    p.append(f'<ellipse cx="74" cy="100" rx="20" ry="10" fill="{a_s}"/>')
    p.append(light_line(44, 56, 54, 48, a_l, sw=7))
    p.append(f'<ellipse cx="64" cy="78" rx="36" ry="38" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(line(40, 62, 88, 94, OUTLINE))
    p.append(line(88, 62, 40, 94, OUTLINE))
    p.append(line(34, 78, 94, 78, OUTLINE))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 12 carrot
def carrot():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    d = "M 42 34 H 86 L 66 112 Q 64 116 62 112 Z"
    p = []
    for x1, y1, x2, y2 in [(50, 40, 58, 12), (60, 40, 64, 10), (70, 40, 78, 12)]:
        p.append(polygon(f"{x1},{y1} {x2},{y2} {x2 + 8},{y1}", g, sw=4))
    p.append(path_fill(d, o))
    p.append(path_fill("M 56 84 L 72 84 L 66 112 Q 64 116 62 112 Z", o_s))
    p.append(light_line(50, 44, 56, 60, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(line(48, 58, 80, 58, OUTLINE))
    p.append(line(54, 80, 74, 80, OUTLINE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 13 tomato
def tomato():
    p = fruit(64, 68, 44, "vermelho")
    g, gs, gl = FAM["verde"]
    d, _ = star5_path(64, 26, 16, 7)
    p.append(path(d, g, sw=4))
    p.append(stem(64, 24, 64, 12))
    p.append(spark(110, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 14 potato
def potato():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(f'<ellipse cx="64" cy="66" rx="46" ry="34" fill="{o_l}"/>')
    p.append(f'<ellipse cx="76" cy="84" rx="24" ry="10" fill="{o}"/>')
    p.append(light_line(30, 52, 46, 44, WHITE, sw=7))
    p.append(f'<ellipse cx="64" cy="66" rx="46" ry="34" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    for sx, sy in [(44, 58), (76, 62), (60, 78)]:
        p.append(circ_fill(sx, sy, 4, OUTLINE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 15 broccoli
def broccoli():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(path_fill("M 52 76 L 76 76 L 82 108 L 46 108 Z", gl))
    p.append(path("M 52 76 L 76 76 L 82 108 L 46 108 Z", "none"))
    for cx, cy, r, fill in [(40, 58, 22, g), (64, 46, 24, g), (88, 58, 22, g)]:
        p.append(circ(cx, cy, r, fill, sw=5))
    p.append(circ_fill(48, 72, 10, gs))
    p.append(circ_fill(80, 72, 10, gs))
    p.append(light_line(48, 36, 58, 28, gl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 16 corn
def corn():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(polygon("40,82 20,110 42,98", g, sw=4))
    p.append(polygon("88,82 108,110 86,98", g, sw=4))
    p.append(rect_fill(40, 20, 48, 76, 20, a))
    p.append(rect_fill(40, 80, 48, 16, 8, a_s))
    p.append(light_line(48, 30, 48, 48, a_l, sw=6))
    p.append(rect(40, 20, 48, 76, 20, "none"))
    for kx in (52, 64, 76):
        for ky in (36, 54, 72):
            p.append(circ_fill(kx, ky, 5, a_s))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 17 cheese
def cheese():
    a, a_s, a_l = FAM["amarelo"]
    d = "M 22 92 L 22 48 L 106 92 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 22 82 L 106 82 L 106 92 L 22 92 Z", a_s))
    p.append(light_line(30, 56, 44, 48, a_l, sw=7))
    p.append(path(d, "none"))
    for hx, hy in [(48, 76), (72, 80), (60, 60)]:
        p.append(circ_fill(hx, hy, 7, a_s))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 18 egg
def egg():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(f'<ellipse cx="64" cy="66" rx="48" ry="40" fill="{WHITE}"/>')
    p.append(f'<ellipse cx="64" cy="96" rx="24" ry="8" fill="{NEUTRAL_LIGHT}"/>')
    p.append(f'<ellipse cx="64" cy="66" rx="48" ry="40" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(circ(64, 66, 20, a, sw=5))
    p.append(circ_fill(58, 60, 6, a_l))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 19 bread
def bread():
    o, o_s, o_l = FAM["laranja"]
    d = "M 26 110 V 74 A 38 30 0 0 1 102 74 V 110 Z"
    p = []
    p.append(path_fill(d, o_l))
    p.append(rect_fill(26, 96, 76, 14, 6, o))
    p.append(light_line(34, 60, 48, 52, WHITE, sw=7))
    p.append(path(d, "none"))
    for x1, y1, x2, y2 in [(44, 52, 58, 66), (62, 46, 76, 60), (80, 52, 94, 66)]:
        p.append(line(x1, y1, x2, y2, OUTLINE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 20 croissant
def croissant():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_path("M 30 86 Q 64 28 98 86", o, w=18, ow=28))
    p.append(line(48, 52, 56, 68, OUTLINE))
    p.append(line(72, 52, 80, 68, OUTLINE))
    p.append(light_line(44, 62, 52, 50, o_l, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 21 donut
def donut():
    r, rs, rl = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    d_dough = circle_d(64, 64, 48) + " " + circle_d(64, 64, 16)
    p.append(path(d_dough, o_l, sw=6, stroke=OUTLINE, fill_rule="evenodd"))
    p.append(path("M 20 84 A 48 48 0 0 0 108 84", "none", sw=8, stroke=o))
    d_frost = ("M 16 64 A 48 48 0 0 1 112 64 Q 100 78 88 70 Q 76 82 64 72 "
               "Q 52 82 40 70 Q 28 78 16 64 Z " + circle_d(64, 64, 16))
    p.append(path(d_frost, r, sw=5, stroke=OUTLINE, fill_rule="evenodd"))
    for sx, sy, c in [(36, 44, WHITE), (52, 34, FAM["amarelo"][0]), (76, 32, FAM["verde"][0]),
                      (92, 44, FAM["azul"][0]), (64, 50, WHITE), (88, 58, FAM["amarelo"][0])]:
        p.append(circ_fill(sx, sy, 3, c))
    p.append(light_line(28, 40, 42, 32, rl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 22 cake
def cake():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(24, 74, 80, 36, 8, r))
    p.append(rect_fill(24, 96, 80, 14, 6, rs))
    p.append(rect_fill(36, 44, 56, 30, 8, WHITE))
    p.append(rect_fill(36, 44, 56, 10, 5, rl))
    p.append(rect(24, 74, 80, 36, 8, "none"))
    p.append(rect(36, 44, 56, 30, 8, "none"))
    p.append(light_line(44, 52, 56, 52, rl, sw=6))
    p.append(rect_fill(60, 22, 8, 22, 4, a))
    p.append(rect(60, 22, 8, 22, 4, "none", sw=4))
    p.append(spark(64, 12, 7, fill=a_l))
    p.append(line(20, 110, 108, 110, OUTLINE, sw=6))
    p.append(spark(16, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 cupcake
def cupcake():
    r, rs, rl = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    d = "M 40 66 L 88 66 L 80 110 L 48 110 Z"
    p = []
    for cx, cy, rr in [(44, 54, 14), (64, 44, 18), (84, 54, 14)]:
        p.append(circ(cx, cy, rr, r, sw=5))
    p.append(circ_fill(64, 26, 7, FAM["vermelho"][0]))
    p.append(path_fill(d, o))
    p.append(rect_fill(48, 96, 32, 14, 6, o_s))
    p.append(path(d, "none"))
    p.append(line(54, 70, 52, 104, OUTLINE))
    p.append(line(74, 70, 76, 104, OUTLINE))
    p.append(light_line(52, 36, 60, 30, rl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 24 ice-cream
def ice_cream():
    r, rs, rl = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    d = "M 42 66 L 86 66 L 64 112 Z"
    p = []
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 56 92 L 72 92 L 64 112 Z", o))
    p.append(path(d, "none"))
    p.append(line(50, 78, 76, 100, OUTLINE))
    p.append(line(78, 78, 52, 100, OUTLINE))
    p.append(circ(64, 48, 26, r, sw=6))
    p.append(circ_fill(58, 42, 6, rl))
    p.append(circ_fill(64, 20, 6, FAM["vermelho"][0]))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 25 pizza
def pizza():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    d = "M 24 28 L 104 28 L 64 112 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 56 96 L 72 96 L 64 112 Z", a_s))
    p.append(rect_fill(20, 16, 88, 16, 8, o_l))
    p.append(rect(20, 16, 88, 16, 8, "none"))
    p.append(path(d, "none"))
    for px, py in [(52, 52), (76, 52), (64, 76)]:
        p.append(circ(px, py, 8, v, sw=4))
    p.append(light_line(30, 24, 44, 24, WHITE, sw=6))
    p.append(spark(110, 44, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 burger
def burger():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    d_top = "M 22 66 A 42 26 0 0 1 106 66 Z"
    p.append(path_fill(d_top, o_l))
    p.append(light_line(34, 48, 50, 40, WHITE, sw=7))
    p.append(path(d_top, "none"))
    for sx, sy in [(44, 44), (64, 38), (84, 44)]:
        p.append(circ_fill(sx, sy, 3, WHITE))
    p.append(path("M 22 66 Q 32 58 42 66 Q 52 58 62 66 Q 72 58 82 66 Q 92 58 102 66",
                  "none", sw=6, stroke=g))
    p.append(path_fill("M 22 72 L 106 72 L 96 84 L 84 72 L 68 86 L 54 72 L 38 84 L 28 72 Z", a))
    p.append(rect_fill(20, 72, 88, 16, 8, OUTLINE))
    p.append(rect_fill(22, 88, 84, 20, 10, o_l))
    p.append(rect_fill(22, 100, 84, 8, 4, o))
    p.append(rect(22, 88, 84, 20, 10, "none"))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 27 hot-dog
def hot_dog():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(18, 44, 92, 40, 20, o_l))
    p.append(rect_fill(18, 72, 92, 12, 6, o))
    p.append(rect_fill(24, 54, 80, 18, 9, v))
    p.append(rect(18, 44, 92, 40, 20, "none"))
    p.append(rect(24, 54, 80, 18, 9, "none", sw=4))
    p.append(polyline("30,63 40,58 50,66 60,58 70,66 80,58 90,63", a, 4))
    p.append(light_line(26, 52, 40, 52, WHITE, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 28 taco
def taco():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    d = "M 18 84 A 46 46 0 0 1 110 84 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path("M 30 84 A 34 34 0 0 1 98 84", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 24 84 A 46 46 0 0 0 104 84", "none", sw=8, stroke=a_s))
    p.append(path(d, "none"))
    for fx, fy, c in [(36, 78, g), (52, 72, v), (68, 72, g), (84, 78, o)]:
        p.append(circ(fx, fy, 8, c, sw=4))
    p.append(light_line(28, 56, 40, 48, a_l, sw=6))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 29 sushi
def sushi():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(f'<ellipse cx="64" cy="56" rx="42" ry="16" fill="{o}"/>')
    p.append(f'<ellipse cx="64" cy="56" rx="42" ry="16" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    for x1, y1, x2, y2 in [(44, 46, 52, 66), (60, 42, 68, 68), (76, 46, 84, 66)]:
        p.append(line(x1, y1, x2, y2, WHITE, sw=4))
    p.append(rect_fill(26, 66, 76, 36, 12, WHITE))
    p.append(rect_fill(26, 92, 76, 10, 5, NEUTRAL_MID))
    p.append(rect_fill(58, 66, 12, 36, 4, OUTLINE))
    p.append(rect(26, 66, 76, 36, 12, "none"))
    p.append(light_line(34, 74, 46, 74, WHITE, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 30 ramen
def ramen():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 22 62 H 106 L 98 102 A 10 10 0 0 1 88 110 H 40 A 10 10 0 0 1 30 102 Z"
    p = []
    p.append(path("M 44 42 Q 40 32 44 24", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 60 42 Q 64 32 60 24", "none", sw=4, stroke=OUTLINE))
    p.append(line(88, 18, 108, 54, OUTLINE, sw=5))
    p.append(line(96, 14, 112, 50, OUTLINE, sw=5))
    p.append(path_fill(d, b))
    p.append(rect_fill(30, 96, 68, 14, 7, bs))
    p.append(light_line(30, 70, 42, 70, bl, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 34 58 Q 44 50 54 58 Q 64 50 74 58 Q 84 50 94 58",
                  "none", sw=5, stroke=a))
    p.append(circ(84, 52, 9, WHITE, sw=4))
    p.append(circ_fill(84, 52, 4, a))
    p.append(spark(16, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 coffee
def coffee():
    p = []
    p.append(path("M 52 36 Q 48 28 52 20", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 72 36 Q 76 28 72 20", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(30, 44, 64, 60, 12, WHITE))
    p.append(rect_fill(36, 50, 52, 12, 6, FAM["laranja"][1]))
    p.append(rect_fill(30, 92, 64, 12, 6, NEUTRAL_MID))
    p.append(rect(30, 44, 64, 60, 12, "none"))
    p.append(path("M 94 58 A 14 14 0 0 1 94 86", "none", sw=6, stroke=OUTLINE))
    p.append(light_line(38, 64, 38, 80, NEUTRAL_LIGHT, sw=6))
    p.append(line(24, 110, 104, 110, OUTLINE, sw=6))
    p.append(spark(16, 30, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 tea
def tea():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path("M 52 40 Q 48 32 52 24", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 72 40 Q 76 32 72 24", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(30, 48, 64, 56, 12, c))
    p.append(rect_fill(36, 54, 52, 10, 5, a_s))
    p.append(rect_fill(30, 92, 64, 12, 6, cs))
    p.append(rect(30, 48, 64, 56, 12, "none"))
    p.append(path("M 94 62 A 14 14 0 0 1 94 90", "none", sw=6, stroke=OUTLINE))
    p.append(line(88, 58, 104, 74, OUTLINE))
    p.append(rect(98, 72, 14, 12, 3, WHITE, sw=4))
    p.append(light_line(38, 68, 38, 84, cl, sw=6))
    p.append(line(24, 110, 104, 110, OUTLINE, sw=6))
    p.append(spark(16, 30, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 milk
def milk():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(56, 12, 16, 12, 4, b))
    p.append(path_fill("M 36 44 L 46 24 H 82 L 92 44 Z", bl))
    p.append(path("M 36 44 L 46 24 H 82 L 92 44 Z", "none", sw=4))
    p.append(rect_fill(36, 44, 56, 64, 8, WHITE))
    p.append(rect_fill(36, 94, 56, 14, 7, NEUTRAL_MID))
    p.append(rect_fill(36, 72, 56, 20, 0, b))
    p.append(rect(36, 44, 56, 64, 8, "none"))
    p.append(path_fill("M 64 76 Q 74 88 64 94 Q 54 88 64 76 Z", WHITE))
    p.append(light_line(42, 52, 42, 64, NEUTRAL_LIGHT, sw=6))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 34 juice
def juice():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(84, 16, 96, 44, v, w=7, ow=13))
    p.append(rect_fill(34, 40, 60, 68, 10, o))
    p.append(rect_fill(34, 94, 60, 14, 7, o_s))
    p.append(rect_fill(40, 66, 48, 22, 6, WHITE))
    p.append(rect(34, 40, 60, 68, 10, "none"))
    p.append(circ(44, 40, 10, a, sw=4))
    p.append(light_line(42, 48, 42, 60, o_l, sw=6))
    p.append(spark(112, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 35 soda
def soda():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(40, 28, 48, 80, 10, v))
    p.append(rect_fill(40, 94, 48, 14, 7, vs))
    p.append(f'<ellipse cx="64" cy="28" rx="24" ry="8" fill="{NEUTRAL_MID}"/>')
    p.append(f'<ellipse cx="64" cy="28" rx="24" ry="8" fill="none" stroke="{OUTLINE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(rect_fill(58, 22, 12, 6, 3, NEUTRAL_DARK))
    p.append(rect(40, 28, 48, 80, 10, "none"))
    p.append(path("M 40 68 Q 52 60 64 68 Q 76 60 88 68", "none", sw=5, stroke=WHITE))
    for bx, by in [(52, 60), (66, 72), (76, 56)]:
        p.append(circ_fill(bx, by, 4, WHITE))
    p.append(light_line(48, 40, 48, 54, vl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 36 beer
def beer():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for cx, cy, rr in [(44, 40, 12), (64, 34, 14), (84, 40, 12)]:
        p.append(circ(cx, cy, rr, WHITE, sw=5))
    p.append(circ_fill(52, 48, 5, WHITE))
    p.append(circ_fill(76, 48, 5, WHITE))
    p.append(rect_fill(32, 44, 60, 60, 10, a))
    p.append(rect_fill(32, 90, 60, 14, 7, a_s))
    p.append(rect(32, 44, 60, 60, 10, "none"))
    p.append(path("M 92 58 A 14 14 0 0 1 92 86", "none", sw=6, stroke=OUTLINE))
    p.append(light_line(40, 56, 40, 72, a_l, sw=6))
    p.append(spark(112, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 37 wine
def wine():
    v, vs, vl = FAM["vermelho"]
    p = []
    d_bowl = "M 40 20 H 88 V 52 A 24 24 0 0 1 40 52 Z"
    p.append(path_fill(d_bowl, WHITE))
    p.append(path_fill("M 44 44 H 84 V 52 A 20 20 0 0 1 44 52 Z", v))
    p.append(path(d_bowl, "none"))
    p.append(line(64, 76, 64, 100, OUTLINE, sw=6))
    p.append(line(44, 104, 84, 104, OUTLINE, sw=6))
    p.append(light_line(48, 28, 48, 38, FAM["azul"][2], sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 38 cocktail
def cocktail():
    r, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    d = "M 28 24 L 100 24 L 64 66 Z"
    p = []
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 38 32 L 90 32 L 64 60 Z", r))
    p.append(path(d, "none"))
    p.append(line(70, 30, 86, 42, OUTLINE))
    p.append(circ(78, 36, 7, g, sw=4))
    p.append(line(64, 66, 64, 100, OUTLINE, sw=6))
    p.append(line(44, 104, 84, 104, OUTLINE, sw=6))
    p.append(light_line(36, 30, 44, 30, rl, sw=5))
    p.append(spark(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- 39 water-bottle
def water_bottle():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    d = ("M 52 14 H 76 V 30 Q 88 38 88 52 V 100 A 10 10 0 0 1 78 110 "
         "H 50 A 10 10 0 0 1 40 100 V 52 Q 40 38 52 30 Z")
    p = []
    p.append(path_fill(d, c))
    p.append(rect_fill(46, 62, 36, 42, 6, b))
    p.append(rect_fill(46, 74, 36, 16, 4, WHITE))
    p.append(path(d, "none"))
    p.append(rect_fill(52, 10, 24, 10, 4, bs))
    p.append(rect(52, 10, 24, 10, 4, "none", sw=4))
    p.append(light_line(48, 40, 48, 56, cl, sw=6))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 40 popcorn
def popcorn():
    v, vs, vl = FAM["vermelho"]
    p = []
    for cx, cy, rr in [(40, 44, 12), (56, 36, 13), (72, 36, 13), (88, 44, 12)]:
        p.append(circ(cx, cy, rr, WHITE, sw=5))
    d = "M 36 52 L 92 52 L 84 110 L 44 110 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(44, 96, 40, 14, 6, vs))
    p.append(path(d, "none"))
    p.append(line(52, 56, 50, 106, WHITE, sw=6))
    p.append(line(76, 56, 78, 106, WHITE, sw=6))
    p.append(light_line(42, 60, 42, 74, vl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 41 chocolate
def chocolate():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(28, 34, 72, 60, 10, o))
    p.append(rect_fill(28, 80, 72, 14, 6, o_s))
    p.append(rect(28, 34, 72, 60, 10, "none"))
    p.append(line(52, 34, 52, 94, OUTLINE))
    p.append(line(76, 34, 76, 94, OUTLINE))
    p.append(line(28, 64, 100, 64, OUTLINE))
    p.append(light_line(36, 42, 48, 42, o_l, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 42 candy
def candy():
    r, rs, rl = FAM["rosa"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(polygon("38,56 14,44 20,64 14,84 38,72", v, sw=4))
    p.append(polygon("90,56 114,44 108,64 114,84 90,72", v, sw=4))
    p.append(f'<ellipse cx="64" cy="64" rx="26" ry="20" fill="{r}"/>')
    p.append(f'<ellipse cx="72" cy="76" rx="14" ry="8" fill="{rs}"/>')
    p.append(f'<ellipse cx="64" cy="64" rx="26" ry="20" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(line(64, 48, 64, 80, WHITE, sw=5))
    p.append(light_line(46, 52, 54, 48, rl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 43 honey
def honey():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(40, 28, 48, 16, 6, o_l))
    p.append(rect(40, 28, 48, 16, 6, "none", sw=4))
    d = "M 36 44 H 92 V 96 A 12 12 0 0 1 80 108 H 48 A 12 12 0 0 1 36 96 Z"
    p.append(path_fill(d, a))
    p.append(rect_fill(36, 94, 56, 14, 7, a_s))
    p.append(rect_fill(46, 66, 36, 20, 6, WHITE))
    p.append(path_fill("M 64 70 Q 70 78 64 82 Q 58 78 64 70 Z", a))
    p.append(path(d, "none"))
    p.append(light_line(42, 52, 42, 60, a_l, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 44 salt
def salt():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 44 44 H 84 V 100 A 8 8 0 0 1 76 108 H 52 A 8 8 0 0 1 44 100 Z"
    p.append(rect_fill(48, 26, 32, 18, 6, NEUTRAL_MID))
    p.append(rect(48, 26, 32, 18, 6, "none", sw=4))
    p.append(path_fill(d, WHITE))
    p.append(rect_fill(44, 94, 40, 14, 7, NEUTRAL_MID))
    p.append(rect_fill(44, 66, 40, 14, 0, b))
    p.append(path(d, "none"))
    for hx in (56, 64, 72):
        p.append(circ_fill(hx, 35, 3, OUTLINE))
    p.append(light_line(50, 52, 50, 62, NEUTRAL_LIGHT, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 45 pepper
def pepper():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 44 44 H 84 V 100 A 8 8 0 0 1 76 108 H 52 A 8 8 0 0 1 44 100 Z"
    p.append(rect_fill(48, 26, 32, 18, 6, v))
    p.append(rect(48, 26, 32, 18, 6, "none", sw=4))
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(rect_fill(44, 94, 40, 14, 7, NEUTRAL_MID))
    p.append(rect_fill(44, 66, 40, 14, 0, v))
    p.append(path(d, "none"))
    for hx in (56, 64, 72):
        p.append(circ_fill(hx, 35, 3, OUTLINE))
    p.append(light_line(50, 52, 50, 62, NEUTRAL_LIGHT, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 46 avocado
def avocado():
    g, gs, gl = FAM["verde"]
    o, o_s, o_l = FAM["laranja"]
    d_out = ("M 64 16 Q 88 16 92 44 Q 96 78 84 100 Q 76 114 64 114 "
             "Q 52 114 44 100 Q 32 78 36 44 Q 40 16 64 16 Z")
    d_in = ("M 64 28 Q 80 28 82 48 Q 86 74 76 92 Q 70 102 64 102 "
            "Q 58 102 52 92 Q 42 74 46 48 Q 48 28 64 28 Z")
    p = []
    p.append(path_fill(d_out, g))
    p.append(path_fill(d_in, gl))
    p.append(path(d_out, "none"))
    p.append(path(d_in, "none", sw=4))
    p.append(circ(64, 76, 14, o_s, sw=4))
    p.append(light_line(44, 36, 50, 50, gl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 47 mushroom
def mushroom():
    v, vs, vl = FAM["vermelho"]
    d = "M 18 64 A 46 30 0 0 1 110 64 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path(d, "none"))
    p.append(rect_fill(52, 64, 24, 44, 8, WHITE))
    p.append(rect_fill(52, 96, 24, 12, 6, NEUTRAL_MID))
    p.append(rect(52, 64, 24, 44, 8, "none"))
    for dx, dy in [(44, 44), (64, 36), (84, 44)]:
        p.append(circ_fill(dx, dy, 6, WHITE))
    p.append(light_line(28, 44, 40, 36, vl, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 48 onion
def onion():
    r, rs, rl = FAM["roxo"]
    g, gs, gl = FAM["verde"]
    p = fruit(64, 70, 42, "roxo")
    p.append(polygon("56,32 72,32 64,20", r, sw=4))
    p.append(line(58, 30, 52, 14, g, sw=6))
    p.append(line(70, 30, 76, 14, g, sw=6))
    p.append(path("M 34 70 A 30 30 0 0 1 94 70", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 46 70 A 18 18 0 0 1 82 70", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 49 cookie
def cookie():
    o, o_s, o_l = FAM["laranja"]
    p = fruit(64, 64, 48, "laranja")
    # biscoito: base bege, não laranja viva
    p = [circ_fill(64, 64, 48, o_l),
         shadow_cap_circle(64, 64, 48, 84, o),
         light_line(34, 42, 50, 28, WHITE, sw=10),
         circ(64, 64, 48, "none")]
    for cx, cy in [(44, 48), (80, 52), (56, 80), (84, 76), (64, 64)]:
        p.append(circ_fill(cx, cy, 6, OUTLINE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 50 sandwich
def sandwich():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    d = "M 20 92 L 20 40 L 108 92 Z"
    p = []
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 20 82 L 100 82 L 108 92 L 20 92 Z", o))
    p.append(path(d, "none"))
    p.append(polyline("28,74 44,62 60,74 76,62 92,74", g, 5))
    p.append(polyline("32,86 48,78 64,86 80,78 96,86", v, 5))
    p.append(light_line(28, 48, 40, 48, WHITE, sw=6))
    p.append(spark(110, 18, 8))
    return "".join(p)


ICONS = [
    ("apple", apple), ("banana", banana), ("orange", orange),
    ("strawberry", strawberry), ("grapes", grapes), ("watermelon", watermelon),
    ("lemon", lemon), ("cherry", cherry), ("peach", peach), ("mango", mango),
    ("pineapple", pineapple), ("carrot", carrot), ("tomato", tomato),
    ("potato", potato), ("broccoli", broccoli), ("corn", corn),
    ("cheese", cheese), ("egg", egg), ("bread", bread), ("croissant", croissant),
    ("donut", donut), ("cake", cake), ("cupcake", cupcake),
    ("ice-cream", ice_cream), ("pizza", pizza), ("burger", burger),
    ("hot-dog", hot_dog), ("taco", taco), ("sushi", sushi), ("ramen", ramen),
    ("coffee", coffee), ("tea", tea), ("milk", milk), ("juice", juice),
    ("soda", soda), ("beer", beer), ("wine", wine), ("cocktail", cocktail),
    ("water-bottle", water_bottle), ("popcorn", popcorn),
    ("chocolate", chocolate), ("candy", candy), ("honey", honey),
    ("salt", salt), ("pepper", pepper), ("avocado", avocado),
    ("mushroom", mushroom), ("onion", onion), ("cookie", cookie),
    ("sandwich", sandwich),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
    print(f"{len(ICONS)} ícones gerados")
