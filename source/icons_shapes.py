#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de FORMAS E SÍMBOLOS (Expansão 2, source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Se o nome já existir em source/svg/ (e não for deste módulo), grava com
sufixo -shapes e avisa. Símbolos tipográficos (© ® ™ $ € ¥ π Ω α ∞ # @ %)
são desenhados como geometria pura (paths), nunca como texto.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

SAVED = {}

def save(name, inner):
    content = svg_wrap(inner, name)
    p = os.path.join(OUT, name + ".svg")
    fname = name
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            existing = f.read()
        if existing == content:
            SAVED[name] = fname
            print(name, os.path.getsize(p), "bytes (sem alteracao)")
            return
        # existe e não é nosso (conteúdo diferente): não sobrescreve.
        fname = name + "-shapes"
        p = os.path.join(OUT, fname + ".svg")
        print(f"AVISO colisao: {name}.svg ja existe — gravado como {fname}.svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    SAVED[name] = fname
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def solid_poly(points, base, shadow, light, shadow_pts=None, light_xy=None, light_sw=8):
    """Polígono cheio: base sem traço, sombra inferior, luz, contorno, faísca."""
    p = [polygon(points, base, stroke=None)]
    if shadow_pts:
        p.append(polygon(shadow_pts, shadow, stroke=None))
    if light_xy:
        p.append(light_line(light_xy[0], light_xy[1], light_xy[2], light_xy[3], light, sw=light_sw))
    p.append(polygon(points, "none"))
    p.append(sp())
    return "".join(p)

def solid_path(d, base, shadow, light, shadow_d=None, light_xy=None, light_sw=8):
    p = [path_fill(d, base)]
    if shadow_d:
        p.append(path_fill(shadow_d, shadow))
    if light_xy:
        p.append(light_line(light_xy[0], light_xy[1], light_xy[2], light_xy[3], light, sw=light_sw))
    p.append(path(d, "none"))
    p.append(sp())
    return "".join(p)

def outline_poly(points, color):
    return polygon(points, "none", sw=8, stroke=color) + sp()

def outline_path(d, color):
    return path(d, "none", sw=8, stroke=color) + sp()

# ---------------------------------------------------------------- 1 circle
def circle():
    b, bs, bl = FAM["azul"]
    return "".join([
        circ_fill(64, 64, 52, b),
        shadow_cap_circle(64, 64, 52, 87, bs),
        light_line(35, 41, 54, 28, bl, sw=8),
        circ(64, 64, 52, "none"),
        sp(),
    ])

# ---------------------------------------------------------------- 2 circle-outline
def circle_outline():
    return circ(64, 64, 52, "none", sw=8, stroke=FAM["azul"][0]) + sp()

# ---------------------------------------------------------------- 3 square
def square():
    b, bs, bl = FAM["vermelho"]
    return "".join([
        rect_fill(12, 12, 104, 104, 10, b),
        rect_fill(12, 84, 104, 32, 10, bs),
        light_line(28, 28, 44, 20, bl, sw=8),
        rect(12, 12, 104, 104, 10, "none"),
        sp(),
    ])

# ---------------------------------------------------------------- 4 square-outline
def square_outline():
    return rect(12, 12, 104, 104, 10, "none", sw=8, stroke=FAM["vermelho"][0]) + sp()

# ---------------------------------------------------------------- 5 triangle
def triangle():
    b, bs, bl = FAM["verde"]
    return solid_poly("64,12 116,112 12,112", b, bs, bl,
                      shadow_pts="24.5,88 103.5,88 116,112 12,112",
                      light_xy=(50, 42, 60, 30))

# ---------------------------------------------------------------- 6 triangle-outline
def triangle_outline():
    return outline_poly("64,12 116,112 12,112", FAM["verde"][0])

# ---------------------------------------------------------------- 7 diamond
def diamond():
    b, bs, bl = FAM["amarelo"]
    return solid_poly("64,12 116,64 64,116 12,64", b, bs, bl,
                      shadow_pts="36,88 92,88 64,116",
                      light_xy=(38, 40, 52, 30))

# ---------------------------------------------------------------- 8 diamond-outline
def diamond_outline():
    return outline_poly("64,12 116,64 64,116 12,64", FAM["amarelo"][0])

# ---------------------------------------------------------------- 9 pentagon
def pentagon():
    b, bs, bl = FAM["roxo"]
    return solid_poly("64,12 113.5,47.9 94.6,106.1 33.4,106.1 14.5,47.9", b, bs, bl,
                      shadow_pts="27.5,88 100.5,88 94.6,106.1 33.4,106.1",
                      light_xy=(38, 40, 50, 30))

# ---------------------------------------------------------------- 10 hexagon
def hexagon():
    b, bs, bl = FAM["ciano"]
    return solid_poly("64,12 109,38 109,90 64,116 19,90 19,38", b, bs, bl,
                      shadow_pts="19,88 109,88 64,116",
                      light_xy=(32, 32, 46, 24))

# ---------------------------------------------------------------- 11 octagon
def octagon():
    b, bs, bl = FAM["laranja"]
    return solid_poly("64,12 100.8,27.2 116,64 100.8,100.8 64,116 27.2,100.8 12,64 27.2,27.2",
                      b, bs, bl,
                      shadow_pts="22.7,90 105.3,90 100.8,100.8 64,116 27.2,100.8",
                      light_xy=(34, 32, 48, 24))

# ---------------------------------------------------------------- 12 oval
def oval():
    b, bs, bl = FAM["rosa"]
    d = "M 12 64 A 52 44 0 1 0 116 64 A 52 44 0 1 0 12 64 Z"
    return solid_path(d, b, bs, bl,
                      shadow_d="M 17.7 84 A 52 44 0 0 0 110.3 84 Z",
                      light_xy=(30, 42, 46, 32))

# ---------------------------------------------------------------- 13 rectangle
def rectangle():
    b, bs, bl = FAM["azul"]
    return "".join([
        rect_fill(12, 22, 104, 84, 10, b),
        rect_fill(12, 78, 104, 28, 10, bs),
        light_line(28, 38, 42, 30, bl, sw=8),
        rect(12, 22, 104, 84, 10, "none"),
        sp(),
    ])

# ---------------------------------------------------------------- 14 star-four (arestas retas)
def star_four():
    b, bs, bl = FAM["verde"]
    return solid_poly("64,12 76,52 116,64 76,76 64,116 52,76 12,64 52,52", b, bs, bl,
                      shadow_pts="56,84 72,84 64,116",
                      light_xy=(63, 20, 65, 32), light_sw=6)

# ---------------------------------------------------------------- 15 star-five
def star_five():
    b, bs, bl = FAM["amarelo"]
    d, _pts = star5_path(64, 64, 52, 21)
    p = [path_fill(d, b),
         polygon("38.2,90 56.7,90 33.4,106.1", bs, stroke=None),
         polygon("71.3,90 89.8,90 94.6,106.1", bs, stroke=None),
         light_line(62, 22, 66, 30, bl, sw=6),
         path(d, "none"),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 16 star-six
def star_six():
    b, bs, bl = FAM["azul"]
    return solid_poly("64,12 77,41.5 109,38 90,64 109,90 77,86.5 64,116 51,86.5 19,90 38,64 19,38 51,41.5",
                      b, bs, bl,
                      shadow_pts="56,92 72,92 64,116",
                      light_xy=(62, 22, 66, 30), light_sw=6)

# ---------------------------------------------------------------- 17 star-eight
def star_eight():
    b, bs, bl = FAM["ciano"]
    return solid_poly("64,12 75.5,36.3 100.8,27.2 91.7,52.5 116,64 91.7,75.5 100.8,100.8 75.5,91.7 "
                      "64,116 52.5,91.7 27.2,100.8 36.3,75.5 12,64 36.3,52.5 27.2,27.2 52.5,36.3",
                      b, bs, bl,
                      shadow_pts="56,92 72,92 64,116",
                      light_xy=(62, 22, 66, 30), light_sw=6)

# ---------------------------------------------------------------- 18 sparkle-four (curva, kit spark)
def sparkle_four():
    b, bs, bl = FAM["rosa"]
    d = spark_path(64, 64, 52)
    p = [path_fill(d, b),
         polygon("56,88 72,88 64,116", bs, stroke=None),
         circ_fill(60, 44, 4, bl),
         path(d, "none"),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 19 crescent
def crescent():
    b, bs, bl = FAM["amarelo"]
    d = "M 87 24.3 A 48 48 0 1 0 87 103.7 A 40 40 0 1 1 87 24.3 Z"
    return solid_path(d, b, bs, bl,
                      shadow_d="M 24.2 96 A 48 48 0 0 0 87 103.7 A 40 40 0 0 1 58 96 Z",
                      light_xy=(30, 38, 42, 28))

# ---------------------------------------------------------------- 20 half-moon (metade vertical)
def half_moon():
    b, bs, bl = FAM["laranja"]
    d = "M 64 12 A 52 52 0 0 1 64 116 Z"
    return solid_path(d, b, bs, bl,
                      shadow_d="M 64 88 L 110.1 88 A 52 52 0 0 1 64 116 Z",
                      light_xy=(76, 32, 88, 24))

# ---------------------------------------------------------------- 21 semicircle (cúpula, base reta)
def semicircle():
    b, bs, bl = FAM["verde"]
    d = "M 12 64 A 52 52 0 0 1 116 64 Z"
    return solid_path(d, b, bs, bl,
                      shadow_d="M 14.5 48 L 113.5 48 L 113.5 64 L 14.5 64 Z",
                      light_xy=(32, 40, 44, 30))

# ---------------------------------------------------------------- 22 quarter-circle
def quarter_circle():
    b, bs, bl = FAM["ciano"]
    d = "M 12 12 L 12 116 L 116 116 A 104 104 0 0 0 12 12 Z"
    return solid_path(d, b, bs, bl,
                      shadow_d="M 12 96 L 114 96 L 116 116 L 12 116 Z",
                      light_xy=(28, 40, 40, 30))

# ---------------------------------------------------------------- 23 heart-outline
def heart_outline():
    d = ("M 64 108 C 30 84 14 62 14 44 C 14 28 26 16 40 16 C 52 16 60 24 64 32 "
         "C 68 24 76 16 88 16 C 102 16 114 28 114 44 C 114 62 98 84 64 108 Z")
    return outline_path(d, FAM["vermelho"][0])

# ---------------------------------------------------------------- 24 cross
def cross():
    b, bs, bl = FAM["verde"]
    d = plus_path(64, 64, 52, 13)
    return solid_path(d, b, bs, bl,
                      shadow_d="M 51 88 L 77 88 L 77 116 L 51 116 Z",
                      light_xy=(60, 22, 68, 30), light_sw=6)

# ---------------------------------------------------------------- 25 cross-outline
def cross_outline():
    return outline_path(plus_path(64, 64, 52, 13), FAM["verde"][0])

# ---------------------------------------------------------------- 26 plus-circle
def plus_circle():
    b, bs, bl = FAM["azul"]
    return "".join([
        circ_fill(64, 64, 52, b),
        shadow_cap_circle(64, 64, 52, 87, bs),
        light_line(35, 41, 54, 28, bl, sw=8),
        circ(64, 64, 52, "none"),
        path(plus_path(64, 64, 30, 8), WHITE, sw=4),
        sp(),
    ])

# ---------------------------------------------------------------- 27 minus-square
def minus_square():
    b, bs, bl = FAM["vermelho"]
    return "".join([
        rect_fill(12, 12, 104, 104, 10, b),
        rect_fill(12, 84, 104, 32, 10, bs),
        light_line(28, 28, 44, 20, bl, sw=8),
        rect(12, 12, 104, 104, 10, "none"),
        rect_fill(34, 56, 60, 16, 8, WHITE),
        rect(34, 56, 60, 16, 8, "none", sw=4),
        sp(),
    ])

# ---------------------------------------------------------------- 28 check-mark
def check_mark():
    g, _gs, gl = FAM["verde"]
    return "".join([
        double_path("M 26 66 L 52 94 L 102 34", g, w=16, ow=26),
        light_line(74, 68, 88, 51, gl, sw=5),
        sp(),
    ])

# ---------------------------------------------------------------- 29 check-box
def check_box():
    b, bs, bl = FAM["azul"]
    return "".join([
        rect_fill(12, 12, 104, 104, 10, b),
        rect_fill(12, 84, 104, 32, 10, bs),
        light_line(28, 28, 44, 20, bl, sw=8),
        rect(12, 12, 104, 104, 10, "none"),
        polyline("34,64 52,82 96,40", OUTLINE, 14),
        polyline("34,64 52,82 96,40", WHITE, 8),
        sp(),
    ])

# ---------------------------------------------------------------- 30 x-mark
def x_mark():
    v, _vs, _vl = FAM["vermelho"]
    return "".join([
        double_line(26, 26, 102, 102, v, w=16, ow=26),
        double_line(102, 26, 26, 102, v, w=16, ow=26),
        sp(),
    ])

# ---------------------------------------------------------------- 31 x-box
def x_box():
    b, bs, bl = FAM["laranja"]
    return "".join([
        rect_fill(12, 12, 104, 104, 10, b),
        rect_fill(12, 84, 104, 32, 10, bs),
        light_line(28, 28, 44, 20, bl, sw=8),
        rect(12, 12, 104, 104, 10, "none"),
        line(38, 38, 90, 90, OUTLINE, sw=14),
        line(38, 38, 90, 90, WHITE, sw=8),
        line(90, 38, 38, 90, OUTLINE, sw=14),
        line(90, 38, 38, 90, WHITE, sw=8),
        sp(),
    ])

# ---------------------------------------------------------------- 32 asterisk
def asterisk():
    r, _rs, rl = FAM["roxo"]
    return "".join([
        double_line(64, 20, 64, 108, r, w=12, ow=20),
        double_line(19, 38, 109, 90, r, w=12, ow=20),
        double_line(109, 38, 19, 90, r, w=12, ow=20),
        line(64, 28, 64, 40, rl, sw=5),
        sp(),
    ])

# ---------------------------------------------------------------- 33 pound-sign (#)
def pound_sign():
    a, _as, _al = FAM["azul"]
    return "".join([
        double_line(44, 20, 44, 108, a, w=12, ow=22),
        double_line(84, 20, 84, 108, a, w=12, ow=22),
        double_line(20, 48, 108, 40, a, w=12, ow=22),
        double_line(20, 84, 108, 76, a, w=12, ow=22),
        sp(),
    ])

# ---------------------------------------------------------------- 34 at-sign (@)
def at_sign():
    r, _rs, _rl = FAM["roxo"]
    return "".join([
        circ(64, 64, 48, "none", sw=8, stroke=r),
        circ(70, 70, 15, "none", sw=6, stroke=r),
        line(88, 40, 88, 100, r, sw=6),
        sp(),
    ])

# ---------------------------------------------------------------- 35 percent-sign (%)
def percent_sign():
    g, _gs, _gl = FAM["verde"]
    return "".join([
        double_line(28, 100, 100, 28, g, w=12, ow=22),
        circ(40, 40, 14, g),
        circ(88, 88, 14, g),
        sp(),
    ])

# ---------------------------------------------------------------- 36 dollar-sign ($)
def dollar_sign():
    g, _gs, _gl = FAM["verde"]
    return "".join([
        double_line(64, 20, 64, 108, g, w=12, ow=22),
        double_path("M 94 44 C 94 30 80 22 64 22 C 46 22 34 32 34 44 C 34 56 48 60 64 62 "
                  "C 80 64 94 68 94 80 C 94 94 80 102 64 102 C 46 102 36 92 34 80", g, w=12, ow=22),
        sp(),
    ])

# ---------------------------------------------------------------- 37 euro-sign (€)
def euro_sign():
    a, _as, _al = FAM["azul"]
    return "".join([
        double_path("M 96 36 C 84 24 72 20 62 20 C 40 20 26 40 26 64 C 26 88 40 108 62 108 "
                  "C 74 108 86 102 96 90", a, w=14, ow=24),
        double_line(22, 52, 78, 52, a, w=10, ow=20),
        double_line(22, 76, 78, 76, a, w=10, ow=20),
        sp(),
    ])

# ---------------------------------------------------------------- 38 yen-sign (¥)
def yen_sign():
    v, _vs, _vl = FAM["vermelho"]
    return "".join([
        double_path("M 36 20 L 64 58 L 92 20", v, w=14, ow=24),
        double_line(64, 58, 64, 106, v, w=14, ow=24),
        double_line(30, 74, 98, 74, v, w=10, ow=20),
        double_line(30, 92, 98, 92, v, w=10, ow=20),
        sp(),
    ])

# ---------------------------------------------------------------- 39 copyright (©)
def copyright():
    a, _as, _al = FAM["azul"]
    return "".join([
        circ(64, 64, 50, "none", sw=8, stroke=a),
        double_path("M 88 44 A 28 28 0 1 0 88 84", a, w=10, ow=20),
        sp(),
    ])

# ---------------------------------------------------------------- 40 registered (®)
def registered():
    g, _gs, _gl = FAM["verde"]
    return "".join([
        circ(64, 64, 50, "none", sw=8, stroke=g),
        double_path("M 52 86 L 52 42 L 68 42 C 80 42 80 60 68 60 L 52 60 M 66 60 L 80 86",
                    g, w=9, ow=19),
        sp(),
    ])

# ---------------------------------------------------------------- 41 trademark (™)
def trademark():
    r, _rs, _rl = FAM["roxo"]
    return "".join([
        double_line(20, 32, 84, 32, r, w=12, ow=22),
        double_line(52, 32, 52, 96, r, w=12, ow=22),
        double_path("M 88 72 L 88 36 L 96 52 L 104 36 L 104 72", r, w=8, ow=16),
        sp(),
    ])

# ---------------------------------------------------------------- 42 infinity (∞)
def infinity():
    a, _as, _al = FAM["azul"]
    return "".join([
        double_path("M 64 64 C 54 42 38 30 26 38 C 16 46 20 82 34 90 C 48 98 60 80 64 64 "
                  "C 68 48 78 30 92 36 C 106 42 110 80 100 88 C 90 96 76 84 64 64 Z",
                  a, w=14, ow=24),
        sp(),
    ])

# ---------------------------------------------------------------- 43 pi-symbol (π)
def pi_symbol():
    a, _as, _al = FAM["azul"]
    return "".join([
        double_line(24, 32, 104, 32, a, w=12, ow=22),
        double_line(36, 32, 36, 104, a, w=12, ow=22),
        double_line(92, 32, 92, 104, a, w=12, ow=22),
        sp(),
    ])

# ---------------------------------------------------------------- 44 omega-symbol (Ω)
def omega_symbol():
    r, _rs, _rl = FAM["roxo"]
    return "".join([
        double_path("M 28 108 L 28 64 A 36 36 0 1 1 100 64 L 100 108", r, w=14, ow=24),
        sp(),
    ])

# ---------------------------------------------------------------- 45 alpha-symbol (α)
def alpha_symbol():
    g, _gs, _gl = FAM["verde"]
    return "".join([
        double_path("M 48 40 A 24 24 0 1 1 48 88 A 24 24 0 1 1 48 40", g, w=12, ow=22),
        double_line(80, 30, 54, 106, g, w=12, ow=22),
        sp(),
    ])

# ---------------------------------------------------------------- 46 peace-symbol
def peace_symbol():
    g, _gs, _gl = FAM["verde"]
    return "".join([
        circ(64, 64, 50, "none", sw=8, stroke=g),
        line(64, 16, 64, 64, OUTLINE, sw=6),
        line(64, 64, 30, 98, OUTLINE, sw=6),
        line(64, 64, 98, 98, OUTLINE, sw=6),
        sp(),
    ])

# ---------------------------------------------------------------- 47 yin-yang
def yin_yang():
    return "".join([
        path_fill("M 64 14 A 50 50 0 1 0 64 114 A 50 50 0 1 0 64 14 Z", WHITE),
        path_fill("M 14 64 A 50 50 0 0 1 114 64 A 25 25 0 0 1 64 64 A 25 25 0 0 0 14 64 Z", OUTLINE),
        circ_fill(89, 64, 8, WHITE),
        circ_fill(39, 64, 8, OUTLINE),
        circ(64, 64, 50, "none"),
        sp(),
    ])

# ---------------------------------------------------------------- 48 ankh
def ankh():
    y, _ys, _yl = FAM["amarelo"]
    return "".join([
        double_path("M 64 22 A 15 15 0 1 1 64 52 A 15 15 0 1 1 64 22", y, w=12, ow=22),
        double_line(64, 52, 64, 108, y, w=12, ow=22),
        double_line(36, 66, 92, 66, y, w=12, ow=22),
        sp(),
    ])

# ---------------------------------------------------------------- 49 om-symbol (ॐ, geometria simplificada)
def om_symbol():
    o, _os, _ol = FAM["laranja"]
    return "".join([
        double_path("M 96 44 C 104 32 96 20 82 20 C 66 20 56 32 58 46 C 60 58 74 62 86 58 "
                  "C 96 54 98 64 92 74 C 86 88 66 96 48 88 C 34 81 28 64 36 52", o, w=12, ow=22),
        double_path("M 46 30 Q 64 20 84 28", o, w=7, ow=15),
        circ_fill(65, 12, 4, OUTLINE),
        sp(),
    ])

# ---------------------------------------------------------------- 50 star-of-david
def star_of_david():
    b, bs, bl = FAM["azul"]
    up = "64,14 112,98 16,98"
    dn = "64,114 112,30 16,30"
    return "".join([
        polygon(up, b, stroke=None),
        polygon(dn, b, stroke=None),
        polygon("56,96 72,96 64,114", bs, stroke=None),
        light_line(60, 26, 68, 34, bl, sw=6),
        polygon(up, "none"),
        polygon(dn, "none"),
        sp(),
    ])

SHAPES = [
    ("circle", circle), ("circle-outline", circle_outline), ("square", square),
    ("square-outline", square_outline), ("triangle", triangle),
    ("triangle-outline", triangle_outline), ("diamond", diamond),
    ("diamond-outline", diamond_outline), ("pentagon", pentagon), ("hexagon", hexagon),
    ("octagon", octagon), ("oval", oval), ("rectangle", rectangle),
    ("star-four", star_four), ("star-five", star_five), ("star-six", star_six),
    ("star-eight", star_eight), ("sparkle-four", sparkle_four), ("crescent", crescent),
    ("half-moon", half_moon), ("semicircle", semicircle), ("quarter-circle", quarter_circle),
    ("heart-outline", heart_outline), ("cross", cross), ("cross-outline", cross_outline),
    ("plus-circle", plus_circle), ("minus-square", minus_square), ("check-mark", check_mark),
    ("check-box", check_box), ("x-mark", x_mark), ("x-box", x_box),
    ("asterisk", asterisk), ("pound-sign", pound_sign), ("at-sign", at_sign),
    ("percent-sign", percent_sign), ("dollar-sign", dollar_sign), ("euro-sign", euro_sign),
    ("yen-sign", yen_sign), ("copyright", copyright), ("registered", registered),
    ("trademark", trademark), ("infinity", infinity), ("pi-symbol", pi_symbol),
    ("omega-symbol", omega_symbol), ("alpha-symbol", alpha_symbol),
    ("peace-symbol", peace_symbol), ("yin-yang", yin_yang), ("ankh", ankh),
    ("om-symbol", om_symbol), ("star-of-david", star_of_david),
]

if __name__ == "__main__":
    assert len(SHAPES) == 50, len(SHAPES)
    for name, fn in SHAPES:
        save(name, fn())
