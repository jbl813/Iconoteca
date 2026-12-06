#!/usr/bin/env python3
"""ICONOTECA — fonte: Natureza e Clima (50 ícones).
Estilo Lineal Color (mesmo kit do Pacote 1): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada de kit.py, objeto APERTADO (100-112).
A lista da tarefa traz 48 nomes; completei com "bamboo" (natureza)
e "aurora" (clima) para fechar 50. "star" virou "shooting-star"
para não colidir com a semente.
Gera source/svg/<nome>.svg (só a fonte; os 10 estilos são outro passo).
"""
import os, sys, math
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

def star_n_path(cx, cy, R, r, n):
    pts = []
    for i in range(2 * n):
        rad = R if i % 2 == 0 else r
        ang = math.radians(-90 + i * 180 / n)
        pts.append((round(cx + rad * math.cos(ang), 1),
                    round(cy + rad * math.sin(ang), 1)))
    return ("M " + " L ".join(f"{x} {y}" for x, y in pts) + " Z"), pts

def cloud_d(x0=26, y0=92, w=76):
    """Nuvem: base em (x0,y0), largura w. Retorna path."""
    x1, x2, x3 = x0, x0 + w * 0.53, x0 + w
    return (f"M {x0} {y0} A 18 18 0 0 1 {x0} {y0-34} "
            f"A 22 22 0 0 1 {x1} {y0-48} "
            f"A 20 20 0 0 1 {x3} {y0-30} "
            f"A 16 16 0 0 1 {x3} {y0} Z")

def drop(cx, cy, s=10):
    """Gota: ponta em cima, redonda embaixo."""
    return (f"M {cx} {cy-s} Q {cx+s} {cy+s*0.4} {cx} {cy+s} "
            f"Q {cx-s} {cy+s*0.4} {cx} {cy-s} Z")

# ================================================================ NATUREZA
# ---------------------------------------------------------------- 1 tree
def tree():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(58, 72, 12, 40, 6, o))
    p.append(rect_fill(58, 96, 12, 16, 6, os_))
    p.append(circ_fill(64, 46, 30, g))
    p.append(circ_fill(40, 60, 18, g))
    p.append(circ_fill(88, 60, 18, g))
    p.append(path_fill("M 34 74 A 30 30 0 0 0 94 74 L 88 60 L 40 60 Z", gs))
    p.append(light_line(44, 30, 56, 22, gl, sw=8))
    p.append(circ(64, 46, 30, "none"))
    p.append(circ(40, 60, 18, "none"))
    p.append(circ(88, 60, 18, "none"))
    p.append(path("M 58 76 L 58 104 A 6 6 0 0 0 70 104 L 70 76", "none"))
    p.append(spark(106, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 2 pine-tree
def pine_tree():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    d = "M 64 12 L 92 52 H 80 L 102 90 H 26 L 48 52 H 36 Z"
    p = []
    p.append(rect_fill(58, 90, 12, 22, 6, o))
    p.append(path_fill(d, g))
    p.append(path_fill("M 26 90 L 102 90 L 94 74 L 34 74 Z", gs))
    p.append(light_line(54, 24, 64, 38, gl, sw=7))
    p.append(path(d, "none"))
    p.append(path("M 58 90 L 58 106 A 6 6 0 0 0 70 106 L 70 90", "none"))
    p.append(spark(108, 22, 8))
    return "".join(p)

# ---------------------------------------------------------------- 3 palm-tree
def palm_tree():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    # tronco curvo
    p.append(double_path("M 58 112 Q 52 78 66 52", o, w=13, ow=23))
    # folhas: 5 arcos grossos verdes com contorno
    for d in ("M 66 52 Q 40 22 14 30 Q 38 44 64 58",
              "M 66 52 Q 52 18 30 16 Q 48 36 62 56",
              "M 66 52 Q 78 16 104 16 Q 88 38 68 56",
              "M 66 52 Q 96 26 116 36 Q 92 48 66 58",
              "M 66 52 Q 66 22 66 12 Q 74 34 70 54"):
        p.append(double_path(d, g, w=10, ow=20))
    # cocos
    p.append(circ_fill(58, 58, 7, o))
    p.append(circ_fill(72, 60, 7, o))
    p.append(circ(58, 58, 7, "none", sw=4))
    p.append(circ(72, 60, 7, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 4 flower
def flower():
    r_, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(64, 62, 64, 108, g, w=10, ow=20))
    p.append(path_fill("M 64 92 Q 88 78 104 88 Q 88 102 64 96 Z", g))
    p.append(path("M 64 92 Q 88 78 104 88 Q 88 102 64 96 Z", "none", sw=4))
    for (cx, cy) in [(64, 24), (87, 41), (78, 68), (50, 68), (41, 41)]:
        p.append(circ_fill(cx, cy, 15, r_))
        p.append(circ(cx, cy, 15, "none", sw=4))
    p.append(circ_fill(64, 46, 13, a))
    p.append(circ(64, 46, 13, "none", sw=4))
    p.append(circ_fill(64, 46, 5, os_ if False else "#E6A010"))
    return "".join(p)

# ---------------------------------------------------------------- 5 rose
def rose():
    v, vs, vl = FAM["vermelho"]
    r_, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(64, 74, 64, 110, g, w=10, ow=20))
    p.append(path_fill("M 64 96 Q 40 84 26 92 Q 42 106 64 100 Z", g))
    p.append(path("M 64 96 Q 40 84 26 92 Q 42 106 64 100 Z", "none", sw=4))
    p.append(circ_fill(64, 46, 34, v))
    p.append(circ_fill(64, 46, 22, r_))
    p.append(circ_fill(64, 46, 11, v))
    p.append(light_line(42, 28, 54, 22, vl, sw=7))
    p.append(circ(64, 46, 34, "none"))
    p.append(circ(64, 46, 22, "none", sw=4))
    p.append(spark(106, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 6 sunflower
def sunflower():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    d, _ = star_n_path(64, 48, 40, 30, 12)
    p = []
    p.append(double_line(64, 84, 64, 110, g, w=10, ow=20))
    p.append(path_fill(d, a))
    p.append(path(d, "none", sw=5))
    p.append(circ_fill(64, 48, 20, o))
    p.append(circ(64, 48, 20, "none", sw=4))
    p.append(circ_fill(58, 44, 3, os_))
    p.append(circ_fill(70, 50, 3, os_))
    p.append(circ_fill(64, 56, 3, os_))
    return "".join(p)

# ---------------------------------------------------------------- 7 tulip
def tulip():
    r_, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    d = "M 38 34 L 48 22 L 56 32 L 64 20 L 72 32 L 80 22 L 90 34 Q 90 66 64 66 Q 38 66 38 34 Z"
    p = []
    p.append(double_line(64, 66, 64, 110, g, w=10, ow=20))
    p.append(path_fill("M 64 94 Q 88 80 104 90 Q 88 104 64 98 Z", g))
    p.append(path("M 64 94 Q 88 80 104 90 Q 88 104 64 98 Z", "none", sw=4))
    p.append(path_fill(d, r_))
    p.append(path_fill("M 38 52 Q 38 66 64 66 Q 90 66 90 52 L 90 58 Q 90 66 64 66 Q 38 66 38 58 Z", rs))
    p.append(light_line(46, 30, 54, 30, rl, sw=6))
    p.append(path(d, "none"))
    return "".join(p)

# ---------------------------------------------------------------- 8 leaf
def leaf():
    g, gs, gl = FAM["verde"]
    d = "M 64 10 Q 106 46 64 112 Q 22 46 64 10 Z"
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 64 112 Q 106 46 64 10 L 64 112 Z", gs))
    p.append(light_line(52, 28, 60, 44, gl, sw=6))
    p.append(path(d, "none"))
    p.append(line(64, 18, 64, 104, OUTLINE))
    p.append(line(64, 44, 82, 58, OUTLINE))
    p.append(line(64, 44, 46, 58, OUTLINE))
    p.append(line(64, 70, 80, 82, OUTLINE))
    p.append(line(64, 70, 48, 82, OUTLINE))
    return "".join(p)

# ---------------------------------------------------------------- 9 cactus
def cactus():
    g, gs, gl = FAM["verde"]
    r_, rs, rl = FAM["rosa"]
    p = []
    # braços
    p.append(rect_fill(30, 52, 14, 34, 7, g))
    p.append(rect_fill(30, 66, 28, 14, 7, g))
    p.append(rect_fill(84, 38, 14, 34, 7, g))
    p.append(rect_fill(70, 52, 28, 14, 7, g))
    p.append(rect_fill(56, 14, 16, 98, 8, g))
    p.append(rect_fill(56, 96, 16, 16, 8, gs))
    p.append(light_line(62, 22, 62, 44, gl, sw=6))
    for (x, y, w, h) in [(30, 52, 14, 34), (84, 38, 14, 34), (56, 14, 16, 98)]:
        p.append(rect(x, y, w, h, 7 if h != 98 else 8, "none"))
    p.append(line(30, 66, 58, 66, OUTLINE))
    p.append(line(70, 52, 98, 52, OUTLINE))
    # espinhos
    for (x1, y1, x2, y2) in [(44, 58, 52, 58), (84, 44, 76, 44), (56, 30, 48, 30), (72, 80, 80, 80)]:
        p.append(line(x1, y1, x2, y2, OUTLINE))
    # florzinha no topo
    p.append(circ_fill(64, 12, 8, r_))
    p.append(circ(64, 12, 8, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 10 mushroom
def mushroom():
    v, vs, vl = FAM["vermelho"]
    d = "M 16 66 A 48 48 0 0 1 112 66 Z"
    p = []
    p.append(rect_fill(50, 66, 28, 44, 10, NEUTRAL_LIGHT))
    p.append(rect_fill(50, 96, 28, 14, 8, NEUTRAL_MID))
    p.append(path_fill(d, v))
    p.append(path_fill("M 16 66 A 48 48 0 0 1 112 66 L 100 66 A 36 36 0 0 0 28 66 Z", vs))
    p.append(light_line(30, 34, 46, 28, vl, sw=7))
    p.append(path(d, "none"))
    p.append(path("M 50 66 L 50 100 A 10 10 0 0 0 78 100 L 78 66", "none"))
    for (cx, cy, r) in [(44, 40, 7), (72, 30, 8), (92, 48, 6), (60, 52, 5)]:
        p.append(circ_fill(cx, cy, r, WHITE))
        p.append(circ(cx, cy, r, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 11 mountain
def mountain():
    b, bs, bl = FAM["azul"]
    d = "M 64 12 L 114 110 H 14 Z"
    p = []
    p.append(path_fill("M 28 60 L 52 26 L 76 60 Z", NEUTRAL_MID))
    p.append(path("M 28 60 L 52 26 L 76 60 Z", "none", sw=5))
    p.append(path_fill(d, b))
    p.append(path_fill("M 64 12 L 114 110 H 86 L 64 54 Z", bs))
    p.append(path_fill("M 64 12 L 80 36 L 70 44 L 58 34 L 48 44 L 64 12 Z", WHITE))
    p.append(path(d, "none"))
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 volcano
def volcano():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    d = "M 34 34 H 94 L 112 110 H 16 Z"
    p = []
    # fumaça
    p.append(circ_fill(44, 22, 12, NEUTRAL_MID))
    p.append(circ_fill(64, 16, 14, NEUTRAL_LIGHT))
    p.append(circ_fill(84, 22, 12, NEUTRAL_MID))
    p.append(circ(44, 22, 12, "none", sw=4))
    p.append(circ(64, 16, 14, "none", sw=4))
    p.append(circ(84, 22, 12, "none", sw=4))
    p.append(path_fill(d, o))
    p.append(path_fill("M 94 34 L 112 110 H 84 L 72 60 Z", os_))
    p.append(path_fill("M 34 34 H 94 L 90 48 H 38 Z", v))
    p.append(path_fill("M 52 48 Q 56 66 50 78 Q 62 70 60 52 Z", v))
    p.append(path_fill("M 76 48 Q 80 64 74 74 Q 84 68 82 50 Z", v))
    p.append(light_line(28, 60, 36, 78, ol, sw=6))
    p.append(path(d, "none"))
    p.append(line(16, 110, 112, 110, OUTLINE, sw=6))
    return "".join(p)

# ---------------------------------------------------------------- 13 island
def island():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 60 84 Q 56 56 64 40", "#FF8A3D", w=10, ow=20))
    for d in ("M 64 40 Q 44 22 24 28 Q 44 40 62 46",
              "M 64 40 Q 74 18 96 18 Q 84 36 66 46",
              "M 64 40 Q 88 28 108 34 Q 88 44 64 48"):
        p.append(double_path(d, g, w=8, ow=18))
    p.append(path_fill("M 20 84 Q 64 68 108 84 Q 108 100 64 100 Q 20 100 20 84 Z", a))
    p.append(path_fill("M 20 92 Q 64 84 108 92 Q 108 100 64 100 Q 20 100 20 92 Z", a_s))
    p.append(path("M 20 84 Q 64 68 108 84 Q 108 100 64 100 Q 20 100 20 84 Z", "none"))
    p.append(double_path("M 16 112 Q 36 104 56 112 Q 76 120 96 112 Q 106 108 116 112", c, w=7, ow=15))
    return "".join(p)

# ---------------------------------------------------------------- 14 beach
def beach():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    d = "M 22 58 A 42 42 0 0 1 106 58 Z"
    p = []
    # mar
    p.append(rect_fill(12, 92, 104, 18, 9, c))
    p.append(rect_fill(12, 102, 104, 8, 4, cs))
    p.append(rect(12, 92, 104, 18, 9, "none"))
    # areia
    p.append(path_fill("M 12 92 Q 64 76 116 92 L 116 110 L 12 110 Z", a))
    p.append(path("M 12 92 Q 64 76 116 92 L 116 110 L 12 110 Z", "none"))
    # guarda-sol
    p.append(path_fill(d, v))
    p.append(path_fill("M 64 16 A 42 42 0 0 1 106 58 L 85 58 A 21 21 0 0 0 43 58 L 22 58 A 42 42 0 0 1 64 16 Z", WHITE))
    p.append(path(d, "none"))
    p.append(line(64, 58, 64, 92, OUTLINE, sw=6))
    p.append(circ_fill(64, 14, 5, a))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 wave
def wave():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 14 44 Q 34 24 54 44 Q 74 64 94 44 Q 104 34 114 40", c, w=13, ow=23))
    p.append(double_path("M 14 78 Q 34 58 54 78 Q 74 98 94 78 Q 104 68 114 74", b, w=13, ow=23))
    p.append(double_path("M 22 108 Q 42 94 62 108 Q 82 120 102 108", c, w=9, ow=17))
    p.append(circ_fill(100, 24, 6, WHITE))
    p.append(circ_fill(28, 62, 5, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 16 waterfall
def waterfall():
    n_d = NEUTRAL_DARK
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    # penhasco
    p.append(path_fill("M 16 20 H 112 V 110 H 16 Z", n_d))
    p.append(path_fill("M 16 20 H 112 V 40 H 16 Z", NEUTRAL_MID))
    p.append(light_line(24, 28, 40, 28, NEUTRAL_LIGHT, sw=6))
    p.append(path("M 16 20 H 112 V 110 H 16 Z", "none"))
    # água caindo
    d = "M 48 20 L 48 96 Q 48 108 60 108 Q 64 100 68 108 Q 80 108 80 96 L 80 20 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 48 20 L 48 96 Q 48 108 60 108 Q 64 100 68 108 Q 80 108 80 96 L 80 20 L 72 20 L 72 92 Q 72 100 64 100 Q 56 100 56 92 L 56 20 Z", cl))
    p.append(path(d, "none", sw=5))
    p.append(line(56, 30, 56, 88, WHITE, sw=5))
    # espuma e pedras na base
    p.append(circ_fill(44, 112, 8, WHITE))
    p.append(circ_fill(84, 112, 8, WHITE))
    p.append(circ_fill(64, 114, 6, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 17 river
def river():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    # margens verdes
    p.append(path_fill("M 12 12 H 116 V 116 H 12 Z", g))
    p.append(path_fill("M 12 100 Q 64 92 116 100 V 116 H 12 Z", gs))
    p.append(light_line(20, 22, 36, 22, gl, sw=6))
    p.append(path("M 12 12 H 116 V 116 H 12 Z", "none"))
    # rio sinuoso
    p.append(double_path("M 76 12 Q 44 32 68 54 Q 92 76 60 96 Q 48 108 52 116", c, w=16, ow=26))
    p.append(line(66, 30, 76, 40, WHITE, sw=5))
    p.append(line(62, 66, 72, 76, WHITE, sw=5))
    return "".join(p)

# ---------------------------------------------------------------- 18 lake
def lake():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 22 52 L 44 18 L 66 52 Z", NEUTRAL_MID))
    p.append(path("M 22 52 L 44 18 L 66 52 Z", "none", sw=5))
    p.append(path_fill("M 62 52 L 86 14 L 110 52 Z", NEUTRAL_DARK))
    p.append(path("M 62 52 L 86 14 L 110 52 Z", "none", sw=5))
    p.append(circ_fill(104, 18, 9, a))
    p.append(circ(104, 18, 9, "none", sw=4))
    d = "M 14 78 Q 64 62 114 78 Q 114 102 64 102 Q 14 102 14 78 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 14 90 Q 64 82 114 90 Q 114 102 64 102 Q 14 102 14 90 Z", cs))
    p.append(light_line(26, 72, 44, 70, cl, sw=6))
    p.append(path(d, "none"))
    p.append(line(44, 88, 84, 88, WHITE, sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 19 forest
def forest():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    def pine(cx, top, w, h, base_y):
        x0, x1 = cx - w // 2, cx + w // 2
        d = (f"M {cx} {top} L {cx+w//4} {top+h//2} H {cx+w//6} "
             f"L {x1} {base_y} H {x0} L {cx-w//6} {top+h//2} H {cx-w//4} Z")
        return d
    p = []
    p.append(rect_fill(14, 102, 100, 12, 6, gs))
    for (cx, top, w, h, by) in [(34, 34, 36, 68, 102), (64, 14, 44, 88, 102), (96, 44, 32, 58, 102)]:
        d = pine(cx, top, w, h, by)
        p.append(path_fill(d, g))
        p.append(path(d, "none", sw=5))
    p.append(rect_fill(60, 96, 8, 12, 4, o))
    p.append(rect_fill(30, 96, 8, 12, 4, o))
    p.append(rect_fill(92, 96, 8, 12, 4, o))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 seedling
def seedling():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(path_fill("M 14 96 Q 64 84 114 96 L 114 110 L 14 110 Z", "#8A97B1"))
    p.append(path("M 14 96 Q 64 84 114 96 L 114 110 L 14 110 Z", "none"))
    p.append(double_line(64, 92, 64, 52, g, w=10, ow=20))
    p.append(path_fill("M 64 62 Q 36 34 16 44 Q 34 68 64 66 Z", g))
    p.append(path("M 64 62 Q 36 34 16 44 Q 34 68 64 66 Z", "none", sw=4))
    p.append(path_fill("M 64 52 Q 92 22 112 32 Q 94 58 64 56 Z", gl))
    p.append(path("M 64 52 Q 92 22 112 32 Q 94 58 64 56 Z", "none", sw=4))
    p.append(circ_fill(64, 48, 6, "#FFC53D"))
    p.append(circ(64, 48, 6, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 21 acorn
def acorn():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 64 14 Q 100 44 100 74 A 36 36 0 1 1 28 74 Q 28 44 64 14 Z"
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 64 14 Q 100 44 100 74 A 36 36 0 0 1 64 110 L 64 14 Z", os_))
    p.append(light_line(44, 34, 54, 48, ol, sw=6))
    p.append(path(d, "none"))
    # chapéu
    cap = "M 26 52 Q 64 30 102 52 Q 102 66 64 66 Q 26 66 26 52 Z"
    p.append(path_fill(cap, "#E6A010"))
    p.append(path(cap, "none", sw=5))
    p.append(line(44, 50, 44, 60, OUTLINE))
    p.append(line(64, 48, 64, 62, OUTLINE))
    p.append(line(84, 50, 84, 60, OUTLINE))
    p.append(line(64, 16, 64, 8, OUTLINE, sw=6))
    return "".join(p)

# ---------------------------------------------------------------- 22 shell
def shell():
    r_, rs, rl = FAM["rosa"]
    d = "M 16 84 A 48 40 0 0 1 112 84 Z"
    p = []
    p.append(path_fill(d, r_))
    p.append(path_fill("M 16 84 A 48 40 0 0 1 112 84 L 96 84 A 32 26 0 0 0 32 84 Z", rs))
    p.append(light_line(30, 58, 44, 50, rl, sw=6))
    p.append(path(d, "none"))
    for ang in (-50, -25, 0, 25, 50):
        import math as _m
        x2 = 64 + 40 * _m.sin(_m.radians(ang))
        y2 = 84 - 38 * _m.cos(_m.radians(ang))
        p.append(line(64, 84, round(x2), round(y2), OUTLINE))
    p.append(line(12, 84, 116, 84, OUTLINE, sw=6))
    p.append(spark(108, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 coral
def coral():
    r_, rs, rl = FAM["rosa"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 28 104 Q 64 94 100 104 L 100 114 L 28 114 Z", NEUTRAL_DARK))
    p.append(path("M 28 104 Q 64 94 100 104 L 100 114 L 28 114 Z", "none"))
    for d, col in (("M 64 104 Q 60 70 64 40", r_),
                   ("M 64 88 Q 40 66 30 44", v),
                   ("M 64 88 Q 88 66 98 42", r_),
                   ("M 56 76 Q 44 58 44 40", r_),
                   ("M 72 76 Q 84 58 84 40", v)):
        p.append(double_path(d, col, w=11, ow=21))
    for (cx, cy) in [(64, 34), (30, 38), (98, 36), (44, 34), (84, 34)]:
        p.append(circ_fill(cx, cy, 7, rl))
        p.append(circ(cx, cy, 7, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 24 starfish
def starfish():
    o, os_, ol = FAM["laranja"]
    d, pts = star5_path(64, 64, 50, 21)
    top = f"{pts[0][0]},{pts[0][1]} {pts[1][0]},{pts[1][1]} {pts[9][0]},{pts[9][1]}"
    bot = f"{pts[4][0]},{pts[4][1]} {pts[3][0]},{pts[3][1]} {pts[5][0]},{pts[5][1]}"
    p = []
    p.append(path_fill(d, o))
    p.append(polygon(bot, os_, stroke=None))
    p.append(polygon(top, ol, stroke=None))
    p.append(path(d, "none"))
    p.append(circ_fill(64, 64, 6, WHITE))
    for (cx, cy) in [(64, 30), (88, 52), (80, 86), (48, 86), (40, 52)]:
        p.append(circ_fill(cx, cy, 4, os_))
    return "".join(p)

# ---------------------------------------------------------------- 25 bamboo
def bamboo():
    g, gs, gl = FAM["verde"]
    p = []
    for (x, h, top) in [(34, 96, 20), (58, 110, 12), (84, 92, 24)]:
        p.append(rect_fill(x, top, 14, h, 7, g))
        p.append(rect_fill(x, top + h - 14, 14, 14, 7, gs))
        p.append(rect(x, top, 14, h, 7, "none"))
        p.append(line(x, top + h // 2, x + 14, top + h // 2, OUTLINE))
    p.append(path_fill("M 72 24 Q 96 10 110 18 Q 96 32 72 30 Z", gl))
    p.append(path("M 72 24 Q 96 10 110 18 Q 96 32 72 30 Z", "none", sw=4))
    p.append(path_fill("M 48 18 Q 28 6 16 14 Q 30 28 48 26 Z", g))
    p.append(path("M 48 18 Q 28 6 16 14 Q 30 28 48 26 Z", "none", sw=4))
    return "".join(p)

# ================================================================ CLIMA
# ---------------------------------------------------------------- 26 sun
def sun():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for ang in range(0, 360, 45):
        x1 = 64 + 36 * math.cos(math.radians(ang))
        y1 = 64 + 36 * math.sin(math.radians(ang))
        x2 = 64 + 52 * math.cos(math.radians(ang))
        y2 = 64 + 52 * math.sin(math.radians(ang))
        p.append(double_line(round(x1), round(y1), round(x2), round(y2), a, w=9, ow=17))
    p.append(circ_fill(64, 64, 30, a))
    p.append(shadow_cap_circle(64, 64, 30, 74, a_s))
    p.append(light_line(48, 48, 58, 40, a_l, sw=8))
    p.append(circ(64, 64, 30, "none"))
    return "".join(p)

# ---------------------------------------------------------------- 27 moon
def moon():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 46, a_l))
    p.append(shadow_cap_circle(64, 64, 46, 82, a))
    p.append(circ(64, 64, 46, "none"))
    for (cx, cy, r) in [(48, 48, 8), (76, 60, 6), (58, 78, 7), (80, 36, 5)]:
        p.append(circ_fill(cx, cy, r, a_s))
        p.append(circ(cx, cy, r, "none", sw=4))
    p.append(spark(110, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 28 crescent-moon
def crescent_moon():
    a, a_s, a_l = FAM["amarelo"]
    # arco externo (semicírculo esquerdo, r=48) + arco interno (r=67.6,
    # passa por (44,64)): lua crescente com a parte grossa à esquerda
    d = "M 64 16 A 48 48 0 0 0 64 112 A 67.6 67.6 0 0 1 64 16 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(light_line(26, 52, 34, 64, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(spark(104, 24, 8))
    p.append(circ_fill(100, 60, 4, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 29 shooting-star
def shooting_star():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(20, 96, 52, 72, a_l, w=8, ow=16))
    p.append(double_line(16, 76, 44, 58, a_l, w=8, ow=16))
    p.append(double_line(28, 112, 56, 92, a, w=8, ow=16))
    d = spark_path(88, 40, 26)
    p.append(path_fill(d, a))
    p.append(path_fill("M 88 66 L 82 46 L 94 46 Z", a_s))
    p.append(path(d, "none", sw=5))
    p.append(spark(112, 84, 8))
    p.append(circ_fill(24, 36, 5, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 30 cloud
def cloud():
    d = cloud_d(26, 92, 76)
    p = []
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path_fill("M 26 92 A 18 18 0 0 1 26 58 L 26 78 A 14 14 0 0 0 102 78 L 102 92 Z", NEUTRAL_MID))
    p.append(light_line(38, 60, 54, 54, WHITE, sw=7))
    p.append(path(d, "none"))
    p.append(spark(108, 24, 8))
    return "".join(p)

# ---------------------------------------------------------------- 31 rain-cloud
def rain_cloud():
    c, cs, cl = FAM["ciano"]
    d = cloud_d(26, 72, 76)
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 26 72 A 18 18 0 0 1 26 44 L 26 60 A 14 14 0 0 0 102 60 L 102 72 Z", NEUTRAL_DARK))
    p.append(light_line(38, 42, 54, 38, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    for cx in (40, 64, 88):
        p.append(path_fill(drop(cx, 94, 10), c))
        p.append(path(drop(cx, 94, 10), "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 32 thunderstorm
def thunderstorm():
    a, a_s, a_l = FAM["amarelo"]
    d = cloud_d(26, 68, 76)
    p = []
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(light_line(38, 40, 52, 36, NEUTRAL_MID, sw=6))
    p.append(path(d, "none"))
    bolt = "M 70 66 L 48 98 H 62 L 54 116 L 84 84 H 68 L 78 66 Z"
    p.append(path_fill(bolt, a))
    p.append(path(bolt, "none", sw=5))
    return "".join(p)

# ---------------------------------------------------------------- 33 snowflake
def snowflake():
    c, cs, cl = FAM["ciano"]
    p = []
    for ang in (0, 60, 120):
        x1 = 64 + 48 * math.cos(math.radians(ang))
        y1 = 64 + 48 * math.sin(math.radians(ang))
        x2 = 64 - 48 * math.cos(math.radians(ang))
        y2 = 64 - 48 * math.sin(math.radians(ang))
        p.append(double_line(round(x1), round(y1), round(x2), round(y2), c, w=9, ow=17))
    # raminhos nas pontas
    for (x1, y1, x2, y2) in [(112, 64, 100, 52), (112, 64, 100, 76), (16, 64, 28, 52), (16, 64, 28, 76),
                             (88, 22, 76, 30), (88, 22, 84, 36), (40, 106, 52, 98), (40, 106, 44, 92)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=5))
    p.append(circ_fill(64, 64, 8, cl))
    p.append(circ(64, 64, 8, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 34 snowman
def snowman():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_line(34, 84, 16, 66, NEUTRAL_DARK, w=7, ow=13))
    p.append(double_line(94, 84, 112, 66, NEUTRAL_DARK, w=7, ow=13))
    p.append(circ_fill(64, 88, 26, WHITE))
    p.append(shadow_cap_circle(64, 88, 26, 98, NEUTRAL_MID))
    p.append(circ(64, 88, 26, "none"))
    p.append(circ_fill(64, 44, 20, WHITE))
    p.append(circ(64, 44, 20, "none"))
    p.append(polygon("64,46 88,52 64,58", o))
    p.append(circ_fill(56, 40, 3, OUTLINE))
    p.append(circ_fill(72, 40, 3, OUTLINE))
    # chapéu
    p.append(rect_fill(48, 18, 32, 12, 6, OUTLINE))
    p.append(rect_fill(54, 6, 20, 14, 5, OUTLINE))
    # cachecol
    p.append(rect_fill(46, 62, 36, 10, 5, v))
    p.append(rect(46, 62, 36, 10, 5, "none", sw=4))
    p.append(rect_fill(70, 70, 10, 18, 5, v))
    p.append(rect(70, 70, 10, 18, 5, "none", sw=4))
    p.append(circ_fill(64, 84, 4, OUTLINE))
    p.append(circ_fill(64, 96, 4, OUTLINE))
    return "".join(p)

# ---------------------------------------------------------------- 35 rainbow
def rainbow():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 16 100 A 48 48 0 0 1 112 100", v, w=10, ow=20))
    p.append(double_path("M 28 100 A 36 36 0 0 1 100 100", a, w=10, ow=20))
    p.append(double_path("M 40 100 A 24 24 0 0 1 88 100", g, w=10, ow=20))
    p.append(double_path("M 52 100 A 12 12 0 0 1 76 100", c, w=10, ow=20))
    for (cx, cy) in [(22, 102), (106, 102)]:
        p.append(circ_fill(cx, cy, 10, NEUTRAL_LIGHT))
        p.append(circ(cx, cy, 10, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 36 wind
def wind():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 16 44 H 72 A 12 12 0 1 0 72 20", c, w=11, ow=21))
    p.append(double_path("M 16 68 H 88 A 12 12 0 1 1 88 92", b, w=11, ow=21))
    p.append(double_path("M 16 92 H 56 A 10 10 0 1 0 56 112", c, w=10, ow=20))
    p.append(spark(110, 28, 8))
    return "".join(p)

# ---------------------------------------------------------------- 37 tornado
def tornado():
    p = []
    d = "M 24 22 H 104 L 92 46 H 36 Z M 36 50 H 92 L 82 70 H 46 Z M 46 74 H 82 L 74 92 H 54 Z"
    # funil como 3 trapézios empilhados (um path por trapézio para sombra)
    for (dd, fill) in (("M 24 22 H 104 L 92 46 H 36 Z", NEUTRAL_MID),
                       ("M 36 50 H 92 L 82 70 H 46 Z", NEUTRAL_DARK),
                       ("M 46 74 H 82 L 74 92 H 54 Z", NEUTRAL_MID)):
        p.append(path_fill(dd, fill))
        p.append(path(dd, "none", sw=5))
    p.append(path_fill("M 54 92 H 74 L 70 108 H 58 Z", NEUTRAL_DARK))
    p.append(path("M 54 92 H 74 L 70 108 H 58 Z", "none", sw=5))
    p.append(line(28, 114, 100, 114, OUTLINE, sw=6))
    p.append(circ_fill(36, 112, 5, NEUTRAL_MID))
    p.append(circ_fill(92, 112, 5, NEUTRAL_MID))
    return "".join(p)

# ---------------------------------------------------------------- 38 fog
def fog():
    d = cloud_d(30, 62, 68)
    p = []
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path(d, "none", sw=5))
    for (y, x1, x2) in [(78, 22, 106), (94, 14, 98), (110, 26, 110)]:
        p.append(double_line(x1, y, x2, y, NEUTRAL_MID, w=8, ow=16))
    return "".join(p)

# ---------------------------------------------------------------- 39 thermometer
def thermometer():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(54, 14, 20, 70, 10, NEUTRAL_LIGHT))
    p.append(rect(54, 14, 20, 70, 10, "none"))
    p.append(rect_fill(59, 30, 10, 54, 5, v))
    p.append(circ_fill(64, 92, 20, v))
    p.append(circ_fill(64, 92, 12, vl))
    p.append(circ(64, 92, 20, "none"))
    for y in (28, 42, 56):
        p.append(line(74, y, 84, y, OUTLINE))
    p.append(spark(106, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 40 umbrella
def umbrella():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 16 62 A 48 48 0 0 1 112 62 Q 100 72 88 62 Q 76 72 64 62 Q 52 72 40 62 Q 28 72 16 62 Z"
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 64 14 A 48 48 0 0 1 112 62 Q 100 72 88 62 L 88 52 A 24 24 0 0 0 64 30 Z", vl))
    p.append(light_line(30, 32, 44, 26, vl, sw=6))
    p.append(path(d, "none"))
    p.append(double_path("M 64 62 V 104 A 10 10 0 0 0 84 104", "#FF8A3D", w=9, ow=17))
    p.append(circ_fill(64, 12, 5, a))
    return "".join(p)

# ---------------------------------------------------------------- 41 sunrise
def sunrise():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    c, cs, cl = FAM["ciano"]
    p = []
    for ang in (-60, -30, 0, 30, 60):
        x1 = 64 + 34 * math.sin(math.radians(ang))
        y1 = 62 - 34 * math.cos(math.radians(ang))
        x2 = 64 + 50 * math.sin(math.radians(ang))
        y2 = 62 - 50 * math.cos(math.radians(ang))
        p.append(double_line(round(x1), round(y1), round(x2), round(y2), a, w=8, ow=16))
    d = "M 34 76 A 30 30 0 0 1 94 76 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 64 46 A 30 30 0 0 1 94 76 L 64 76 Z", a_s))
    p.append(path(d, "none"))
    p.append(line(14, 76, 114, 76, OUTLINE, sw=6))
    p.append(double_path("M 20 92 H 108", c, w=8, ow=16))
    p.append(double_path("M 32 108 H 96", c, w=8, ow=16))
    return "".join(p)

# ---------------------------------------------------------------- 42 sunset
def sunset():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 34 76 A 30 30 0 0 1 94 76 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 64 46 A 30 30 0 0 1 94 76 L 64 76 Z", os_))
    p.append(light_line(44, 56, 56, 52, ol, sw=6))
    p.append(path(d, "none"))
    p.append(line(14, 76, 114, 76, OUTLINE, sw=6))
    for (y, x1, x2) in [(90, 22, 52), (90, 76, 106), (106, 30, 98)]:
        p.append(double_line(x1, y, x2, y, v, w=8, ow=16))
    p.append(circ_fill(102, 34, 7, a))
    p.append(circ(102, 34, 7, "none", sw=4))
    return "".join(p)

# ---------------------------------------------------------------- 43 eclipse
def eclipse():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 48, a))
    p.append(shadow_cap_circle(64, 64, 48, 84, a_s))
    p.append(circ(64, 64, 48, "none"))
    p.append(circ_fill(64, 64, 34, OUTLINE))
    p.append(circ(64, 64, 34, "none"))
    for ang in range(0, 360, 45):
        x1 = 64 + 52 * math.cos(math.radians(ang))
        y1 = 64 + 52 * math.sin(math.radians(ang))
        x2 = 64 + 60 * math.cos(math.radians(ang))
        y2 = 64 + 60 * math.sin(math.radians(ang))
        p.append(line(round(x1), round(y1), round(x2), round(y2), a, sw=7))
    return "".join(p)

# ---------------------------------------------------------------- 44 comet
def comet():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(18, 104, 62, 72, cl, w=10, ow=18))
    p.append(double_line(16, 84, 58, 56, c, w=10, ow=18))
    p.append(double_line(28, 116, 68, 88, cs, w=8, ow=16))
    p.append(circ_fill(84, 44, 24, a))
    p.append(shadow_cap_circle(84, 44, 24, 54, a_s))
    p.append(light_line(72, 30, 82, 24, a_l, sw=7))
    p.append(circ(84, 44, 24, "none"))
    p.append(spark(112, 84, 8))
    return "".join(p)

# ---------------------------------------------------------------- 45 planet
def planet():
    r_, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 36, r_))
    p.append(shadow_cap_circle(64, 64, 36, 78, rs))
    p.append(light_line(44, 44, 56, 36, rl, sw=7))
    p.append(circ(64, 64, 36, "none"))
    # anel inclinado (elipse aproximada por path)
    p.append(path("M 16 84 Q 64 52 112 44 Q 64 76 16 84 Z", a, sw=5))
    p.append(path("M 16 84 Q 64 52 112 44", "none", sw=6, stroke=a))
    p.append(circ_fill(104, 28, 5, WHITE))
    p.append(circ_fill(24, 36, 4, WHITE))
    return "".join(p)

# ---------------------------------------------------------------- 46 earth
def earth():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 64, 48, b))
    p.append(shadow_cap_circle(64, 64, 48, 84, bs))
    p.append(light_line(38, 40, 52, 30, bl, sw=8))
    p.append(circ(64, 64, 48, "none"))
    p.append(path_fill("M 40 44 Q 58 30 72 42 Q 64 58 46 56 Z", g))
    p.append(path("M 40 44 Q 58 30 72 42 Q 64 58 46 56 Z", "none", sw=4))
    p.append(path_fill("M 52 78 Q 74 66 90 80 Q 78 96 58 92 Z", g))
    p.append(path("M 52 78 Q 74 66 90 80 Q 78 96 58 92 Z", "none", sw=4))
    p.append(line(78, 40, 92, 36, WHITE, sw=5))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 fire
def fire():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 64 12 Q 78 34 92 52 Q 104 70 100 88 A 36 36 0 1 1 28 88 "
         "Q 24 68 38 52 Q 50 38 52 26 Q 60 36 64 12 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 64 44 Q 80 60 84 76 A 20 20 0 1 1 44 76 Q 48 62 64 44 Z", o))
    p.append(path_fill("M 64 66 Q 72 74 74 82 A 10 10 0 1 1 54 82 Q 56 74 64 66 Z", a))
    p.append(light_line(40, 60, 48, 76, vl, sw=6))
    p.append(path(d, "none"))
    return "".join(p)

# ---------------------------------------------------------------- 48 water-drop
def water_drop():
    c, cs, cl = FAM["ciano"]
    d = drop(64, 66, 46)
    p = []
    p.append(path_fill(d, c))
    p.append(path_fill("M 64 20 Q 96 56 96 74 A 32 32 0 0 1 64 106 L 64 20 Z", cs))
    p.append(light_line(48, 52, 56, 70, cl, sw=8))
    p.append(path(d, "none"))
    p.append(spark(106, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 lightning
def lightning():
    a, a_s, a_l = FAM["amarelo"]
    d = "M 74 12 L 38 70 H 58 L 50 116 L 94 54 H 72 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 74 12 L 38 70 H 58 L 50 116 L 94 54 H 72 Z", a))
    p.append(path_fill("M 58 70 L 50 116 L 94 54 H 72 L 66 70 Z", a_s))
    p.append(light_line(66, 22, 58, 40, a_l, sw=6))
    p.append(path(d, "none"))
    return "".join(p)

# ---------------------------------------------------------------- 50 aurora
def aurora():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    r_, rs, rl = FAM["roxo"]
    p = []
    p.append(double_path("M 14 52 Q 44 28 74 48 Q 96 62 114 44", g, w=13, ow=23))
    p.append(double_path("M 14 72 Q 44 50 74 68 Q 96 80 114 64", c, w=13, ow=23))
    p.append(double_path("M 14 92 Q 44 74 74 90 Q 96 100 114 86", r_, w=12, ow=22))
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    for (cx, cy) in [(100, 22), (30, 30), (64, 18)]:
        p.append(circ_fill(cx, cy, 4, WHITE))
    return "".join(p)

ICONS = [
    ("tree", tree), ("pine-tree", pine_tree), ("palm-tree", palm_tree),
    ("flower", flower), ("rose", rose), ("sunflower", sunflower),
    ("tulip", tulip), ("leaf", leaf), ("cactus", cactus),
    ("mushroom", mushroom), ("mountain", mountain), ("volcano", volcano),
    ("island", island), ("beach", beach), ("wave", wave),
    ("waterfall", waterfall), ("river", river), ("lake", lake),
    ("forest", forest), ("seedling", seedling), ("acorn", acorn),
    ("shell", shell), ("coral", coral), ("starfish", starfish),
    ("bamboo", bamboo),
    ("sun", sun), ("moon", moon), ("crescent-moon", crescent_moon),
    ("shooting-star", shooting_star), ("cloud", cloud),
    ("rain-cloud", rain_cloud), ("thunderstorm", thunderstorm),
    ("snowflake", snowflake), ("snowman", snowman), ("rainbow", rainbow),
    ("wind", wind), ("tornado", tornado), ("fog", fog),
    ("thermometer", thermometer), ("umbrella", umbrella),
    ("sunrise", sunrise), ("sunset", sunset), ("eclipse", eclipse),
    ("comet", comet), ("planet", planet), ("earth", earth),
    ("fire", fire), ("water-drop", water_drop), ("lightning", lightning),
    ("aurora", aurora),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
