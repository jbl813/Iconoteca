#!/usr/bin/env python3
"""Lote ESPAÇO E ASTRONOMIA — 50 ícones novos para a ICONOTECA.
Lineal Color, objeto apertado (~100-112), reutiliza kit.py do Pacote 1.
Gera source/svg/<nome>.svg (NÃO sobrescreve arquivos existentes).
Uso: python3 icons_space.py"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)

NAMES = ["astronaut", "spaceship", "space-station", "lunar-module", "mars",
         "jupiter", "saturn", "venus", "mercury", "uranus", "neptune",
         "pluto", "star-cluster", "constellation", "milky-way", "andromeda",
         "black-hole", "quasar", "nebula", "galaxy", "supernova", "meteor",
         "asteroid", "meteor-shower", "ufo", "alien", "alien-ship",
         "space-suit", "space-helmet", "oxygen-tank", "moon-base", "crater",
         "lunar-rover", "space-shuttle", "launch-pad", "control-room",
         "space-telescope", "hubble", "gps-satellite", "weather-satellite",
         "space-debris", "astronaut-food", "zero-gravity", "spacewalk",
         "tether", "docking", "airlock", "mission-patch", "moon-rock",
         "wormhole"]


def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print(f"JA EXISTE (nao sobrescrito): {name}")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def disc(fill, shadow, light, cx=64, cy=64, r=52, chord=None):
    """Disco planetário apertado + sombra + luz + contorno."""
    return [circ_fill(cx, cy, r, fill),
            shadow_cap_circle(cx, cy, r, chord if chord is not None else cy + 20, shadow),
            light_line(cx - r + 10, cy - r + 22, cx - r + 26, cy - r + 8, light, sw=10),
            circ(cx, cy, r, "none")]


# ---------------------------------------------------------------- 1 astronaut (busto + mochila)
def astronaut():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(22, 66, 14, 34, 7, NEUTRAL_MID))
    p.append(rect(22, 66, 14, 34, 7, "none"))
    p.append(circ_fill(64, 40, 24, WHITE))
    p.append(shadow_cap_circle(64, 40, 24, 50, NEUTRAL_MID))
    p.append(light_line(48, 26, 58, 18, bl, sw=6))
    p.append(circ(64, 40, 24, "none"))
    p.append(rect(46, 30, 36, 20, 10, "#3F5BD6"))
    p.append(line(50, 36, 58, 36, WHITE, sw=4))
    p.append(rect_fill(38, 64, 52, 40, 12, WHITE))
    p.append(rect_fill(38, 92, 52, 12, 8, NEUTRAL_MID))
    p.append(light_line(46, 72, 58, 72, bl, sw=6))
    p.append(rect(38, 64, 52, 40, 12, "none"))
    p.append(rect_fill(24, 68, 12, 32, 6, WHITE))
    p.append(rect(24, 68, 12, 32, 6, "none"))
    p.append(rect_fill(92, 68, 12, 32, 6, WHITE))
    p.append(rect(92, 68, 12, 32, 6, "none"))
    p.append(rect(50, 76, 28, 18, 6, b))
    p.append(circ_fill(58, 85, 3, WHITE))
    p.append(circ_fill(70, 85, 3, "#FFC53D"))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 spaceship (foguete)
def spaceship():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    d_body = "M 64 10 C 82 26 88 48 88 70 L 88 92 L 40 92 L 40 70 C 40 48 46 26 64 10 Z"
    p = []
    p.append(path_fill("M 52 94 L 64 120 L 76 94 Z", a))
    p.append(path_fill("M 58 96 L 64 110 L 70 96 Z", o))
    p.append(path("M 52 94 L 64 120 L 76 94 Z", "none"))
    p.append(path_fill(d_body, WHITE))
    p.append(path_fill("M 64 10 C 74 20 80 30 82 42 L 46 42 C 48 30 54 20 64 10 Z", v))
    p.append(rect_fill(40, 78, 48, 14, 6, NEUTRAL_MID))
    p.append(light_line(50, 24, 58, 36, bl, sw=6))
    p.append(path(d_body, "none"))
    p.append(polygon("40,78 22,104 40,104", o))
    p.append(polygon("88,78 106,104 88,104", o))
    p.append(circ_fill(64, 60, 11, b))
    p.append(circ(64, 60, 11, "none", sw=4))
    p.append(spark(104, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 3 space-station
def space_station():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(rect(10, 58, 30, 16, 4, bs))
    p.append(line(20, 58, 20, 74, bl, sw=4))
    p.append(line(30, 58, 30, 74, bl, sw=4))
    p.append(rect(88, 58, 30, 16, 4, bs))
    p.append(line(98, 58, 98, 74, bl, sw=4))
    p.append(line(108, 58, 108, 74, bl, sw=4))
    p.append(line(40, 66, 44, 66, OUTLINE, sw=6))
    p.append(line(84, 66, 88, 66, OUTLINE, sw=6))
    p.append(rect_fill(44, 54, 40, 24, 12, c))
    p.append(rect_fill(44, 70, 40, 8, 4, cs))
    p.append(light_line(50, 60, 60, 60, cl, sw=6))
    p.append(rect(44, 54, 40, 24, 12, "none"))
    p.append(circ_fill(64, 66, 6, WHITE))
    p.append(rect_fill(58, 28, 12, 26, 6, c))
    p.append(rect(58, 28, 12, 26, 6, "none"))
    p.append(line(64, 28, 64, 16, OUTLINE, sw=4))
    p.append(circ_fill(64, 14, 4, a))
    p.append(rect_fill(58, 78, 12, 20, 6, c))
    p.append(rect(58, 78, 12, 20, 6, "none"))
    p.append(circ_fill(64, 102, 5, a))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 lunar-module
def lunar_module():
    a, as_, al = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(40, 78, 28, 104, OUTLINE, sw=6))
    p.append(line(88, 78, 100, 104, OUTLINE, sw=6))
    p.append(line(52, 78, 46, 104, OUTLINE, sw=6))
    p.append(line(76, 78, 82, 104, OUTLINE, sw=6))
    p.append(rect_fill(22, 104, 12, 6, 3, NEUTRAL_DARK))
    p.append(rect_fill(94, 104, 12, 6, 3, NEUTRAL_DARK))
    p.append(rect_fill(40, 104, 12, 6, 3, NEUTRAL_DARK))
    p.append(rect_fill(76, 104, 12, 6, 3, NEUTRAL_DARK))
    p.append(rect_fill(36, 44, 56, 34, 8, a))
    p.append(rect_fill(36, 66, 56, 12, 6, as_))
    p.append(rect_fill(36, 44, 10, 34, 6, o))
    p.append(light_line(54, 50, 66, 50, al, sw=6))
    p.append(rect(36, 44, 56, 34, 8, "none"))
    p.append(circ_fill(64, 58, 9, "#3F5BD6"))
    p.append(circ(64, 58, 9, "none", sw=4))
    p.append(rect_fill(52, 30, 24, 14, 6, a))
    p.append(rect(52, 30, 24, 14, 6, "none"))
    p.append(line(64, 30, 64, 18, OUTLINE, sw=4))
    p.append(circ_fill(64, 16, 4, v))
    p.append(spark(108, 26, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 mars
def mars():
    v, vs, vl = FAM["vermelho"]
    p = disc(v, vs, vl)
    p.append(path_fill("M 18 40 A 52 52 0 0 1 110 40 Z", WHITE))
    p.append(circ_fill(44, 80, 8, vs))
    p.append(circ_fill(84, 58, 6, vs))
    p.append(circ_fill(60, 48, 5, vs))
    p.append(light_line(34, 56, 48, 44, vl, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(110, 26, 7))
    return "".join(p)


# ---------------------------------------------------------------- 6 jupiter
def jupiter():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = disc(o, os_, ol)
    p.append(path("M 18 52 Q 64 40 110 52", "none", sw=7, stroke=os_))
    p.append(path("M 14 76 Q 64 64 114 76", "none", sw=7, stroke=os_))
    p.append(path("M 22 92 Q 64 84 106 92", "none", sw=7, stroke=os_))
    p.append(ell(88, 76, 12, 7, v, sw=4))
    p.append(light_line(32, 40, 46, 28, ol, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 7 saturn
def saturn():
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(path("M 12 64 A 56 15 0 0 1 116 64", "none", sw=8, stroke=as_))
    p.append(circ_fill(64, 64, 34, a))
    p.append(shadow_cap_circle(64, 64, 34, 80, as_))
    p.append(light_line(40, 44, 52, 34, al, sw=8))
    p.append(circ(64, 64, 34, "none"))
    p.append(double_path("M 12 64 A 56 15 0 0 0 116 64", a, w=8, ow=14))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 8 venus
def venus():
    a, as_, al = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = disc(a, as_, al)
    p.append(path("M 20 50 Q 64 36 108 50", "none", sw=7, stroke=ol))
    p.append(path("M 18 72 Q 64 58 110 72", "none", sw=7, stroke=ol))
    p.append(path("M 24 92 Q 64 82 104 92", "none", sw=7, stroke=ol))
    p.append(light_line(30, 44, 44, 32, al, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 9 mercury
def mercury():
    p = disc(NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(circ_fill(46, 50, 7, NEUTRAL_DARK))
    p.append(circ_fill(80, 74, 9, NEUTRAL_DARK))
    p.append(circ_fill(58, 86, 5, NEUTRAL_DARK))
    p.append(circ_fill(88, 44, 5, NEUTRAL_DARK))
    p.append(light_line(34, 42, 48, 30, WHITE, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 uranus
def uranus():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path("M 64 12 A 16 52 0 0 0 64 116", "none", sw=7, stroke="#BBCBFF"))
    p.append(circ_fill(64, 64, 40, c))
    p.append(shadow_cap_circle(64, 64, 40, 84, cs))
    p.append(light_line(40, 44, 52, 32, cl, sw=8))
    p.append(circ(64, 64, 40, "none"))
    p.append(path("M 64 12 A 16 52 0 0 1 64 116", "none", sw=7, stroke=WHITE))
    p.append(spark(106, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 11 neptune
def neptune():
    b, bs, bl = FAM["azul"]
    p = disc(b, bs, bl)
    p.append(path("M 24 48 Q 64 38 104 48", "none", sw=6, stroke=WHITE))
    p.append(path("M 30 88 Q 64 78 98 88", "none", sw=6, stroke=WHITE))
    p.append(ell(78, 76, 12, 7, bs, sw=4))
    p.append(light_line(32, 40, 46, 28, bl, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(106, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 12 pluto (+ Caronte)
def pluto():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(circ_fill(54, 68, 34, ol))
    p.append(shadow_cap_circle(54, 68, 34, 88, os_))
    p.append(light_line(30, 48, 42, 38, WHITE, sw=8))
    p.append(circ(54, 68, 34, "none"))
    p.append(circ_fill(48, 60, 7, o))
    p.append(circ_fill(64, 60, 7, o))
    p.append(circ_fill(104, 36, 12, NEUTRAL_MID))
    p.append(shadow_cap_circle(104, 36, 12, 42, NEUTRAL_DARK))
    p.append(circ(104, 36, 12, "none", sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)


# ---------------------------------------------------------------- 13 star-cluster
def star_cluster():
    a, as_, al = FAM["amarelo"]
    p = []
    d, _ = star5_path(64, 60, 34, 14)
    p.append(path_fill(d, a))
    p.append(path(d, "none"))
    d2, _ = star5_path(64, 60, 14, 6)
    p.append(path(d2, WHITE, sw=4))
    p.append(spark(28, 34, 9))
    p.append(spark(100, 30, 8))
    p.append(spark(98, 96, 9))
    p.append(spark(30, 98, 8))
    p.append(circ_fill(20, 64, 4, al))
    p.append(circ_fill(108, 64, 4, al))
    p.append(circ_fill(64, 14, 4, al))
    return "".join(p)


# ---------------------------------------------------------------- 14 constellation
def constellation():
    a, as_, al = FAM["amarelo"]
    pts = [(28, 30), (52, 44), (78, 34), (96, 62), (64, 92), (36, 88)]
    p = []
    p.append(polyline(" ".join(f"{x},{y}" for x, y in pts), OUTLINE, 4))
    for x, y in pts:
        p.append(circ_fill(x, y, 6, a))
        p.append(circ(x, y, 6, "none", sw=4))
    p.append(spark(104, 24, 7))
    p.append(circ_fill(108, 100, 4, al))
    p.append(circ_fill(16, 64, 4, al))
    return "".join(p)


# ---------------------------------------------------------------- 15 milky-way
def milky_way():
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(double_path("M 16 108 Q 64 46 112 20", bl, w=28, ow=38))
    p.append(circ_fill(38, 86, 4, WHITE))
    p.append(circ_fill(62, 62, 5, WHITE))
    p.append(circ_fill(86, 40, 4, WHITE))
    p.append(spark(28, 30, 8))
    p.append(spark(100, 100, 8))
    p.append(circ_fill(112, 64, 4, al))
    p.append(circ_fill(16, 64, 4, al))
    return "".join(p)


# ---------------------------------------------------------------- 16 andromeda
def andromeda():
    r, rs, rl = FAM["roxo"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(ell(64, 64, 54, 34, r))
    p.append(ell(64, 64, 52, 28, rs, sw=0, stroke=None))
    p.append(path("M 20 60 Q 40 44 62 56", "none", sw=5, stroke=rl))
    p.append(path("M 108 68 Q 88 84 66 72", "none", sw=5, stroke=rl))
    p.append(ell(64, 64, 54, 34, "none"))
    p.append(circ_fill(64, 64, 10, a))
    p.append(circ(64, 64, 10, "none", sw=4))
    p.append(light_line(24, 52, 36, 44, rl, sw=6))
    p.append(spark(104, 28, 7))
    p.append(circ_fill(20, 96, 4, WHITE))
    p.append(circ_fill(108, 96, 4, WHITE))
    return "".join(p)


# ---------------------------------------------------------------- 17 black-hole
def black_hole():
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(double_path("M 12 64 A 52 16 0 0 1 116 64", o, w=10, ow=18))
    p.append(circ_fill(64, 64, 28, OUTLINE))
    p.append(circ(64, 64, 32, "none", sw=4, stroke=a))
    p.append(circ(64, 64, 28, "none", sw=4, stroke=WHITE))
    p.append(double_path("M 12 64 A 52 16 0 0 0 116 64", a, w=10, ow=18))
    p.append(spark(104, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 quasar
def quasar():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(ell(64, 64, 52, 12, "none", sw=5, stroke=r))
    p.append(double_line(64, 14, 64, 42, c, w=10, ow=18))
    p.append(double_line(64, 86, 64, 114, c, w=10, ow=18))
    d, _ = star5_path(64, 64, 30, 12)
    p.append(path_fill(d, a))
    p.append(path(d, "none"))
    d2, _ = star5_path(64, 64, 13, 5)
    p.append(path(d2, WHITE, sw=4))
    p.append(spark(106, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 nebula
def nebula():
    r, rs, rl = FAM["roxo"]
    ro, ros, rol = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    d = ("M 34 78 C 20 78 14 62 22 50 C 16 38 28 22 42 28 C 48 14 68 12 76 24 "
         "C 90 16 106 28 100 42 C 112 50 108 68 96 70 C 98 84 82 96 68 88 "
         "C 58 98 40 94 34 78 Z")
    p = []
    p.append(path_fill(d, r))
    p.append(circ_fill(48, 52, 14, ro))
    p.append(circ_fill(78, 58, 12, c))
    p.append(circ_fill(62, 76, 10, a))
    p.append(light_line(34, 44, 46, 36, rl, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(40, 40, 4, WHITE))
    p.append(circ_fill(90, 44, 4, WHITE))
    p.append(spark(106, 26, 7))
    return "".join(p)


# ---------------------------------------------------------------- 20 galaxy
def galaxy():
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    p = disc(b, bs, bl, r=50)
    p.append(path("M 64 64 Q 90 50 104 30", "none", sw=6, stroke=bl))
    p.append(path("M 64 64 Q 38 78 24 98", "none", sw=6, stroke=bl))
    p.append(path("M 64 64 Q 44 44 30 26", "none", sw=6, stroke=bl))
    p.append(circ_fill(64, 64, 11, a))
    p.append(circ(64, 64, 11, "none", sw=4))
    p.append(circ_fill(30, 44, 4, WHITE))
    p.append(circ_fill(100, 88, 4, WHITE))
    p.append(light_line(30, 40, 44, 30, bl, sw=7))
    p.append(circ(64, 64, 50, "none"))
    p.append(spark(106, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 supernova
def supernova():
    a, as_, al = FAM["amarelo"]
    p = []
    d, _ = star5_path(64, 64, 40, 16)
    p.append(path_fill(d, a))
    p.append(path(d, "none"))
    d2, _ = star5_path(64, 64, 18, 7)
    p.append(path(d2, WHITE, sw=4))
    p.append(line(20, 20, 30, 30, as_, sw=6))
    p.append(line(108, 20, 98, 30, as_, sw=6))
    p.append(line(20, 108, 30, 98, as_, sw=6))
    p.append(line(108, 108, 98, 98, as_, sw=6))
    p.append(circ_fill(16, 64, 4, WHITE))
    p.append(circ_fill(112, 64, 4, WHITE))
    return "".join(p)


# ---------------------------------------------------------------- 22 meteor
def meteor():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(line(14, 108, 64, 68, v, sw=8))
    p.append(line(24, 116, 70, 74, o, sw=8))
    p.append(line(10, 94, 58, 58, a, sw=8))
    p.append(circ_fill(84, 48, 22, NEUTRAL_MID))
    p.append(shadow_cap_circle(84, 48, 22, 60, NEUTRAL_DARK))
    p.append(light_line(70, 36, 80, 28, WHITE, sw=6))
    p.append(circ(84, 48, 22, "none"))
    p.append(circ_fill(78, 44, 5, NEUTRAL_DARK))
    p.append(circ_fill(92, 56, 4, NEUTRAL_DARK))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 asteroid
def asteroid():
    d = "M 34 44 L 52 26 L 78 22 L 100 38 L 108 62 L 96 88 L 72 104 L 48 98 L 26 76 L 22 56 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(circ_fill(52, 58, 8, NEUTRAL_DARK))
    p.append(circ_fill(78, 70, 6, NEUTRAL_DARK))
    p.append(circ_fill(60, 84, 5, NEUTRAL_DARK))
    p.append(light_line(40, 40, 54, 30, WHITE, sw=7))
    p.append(path(d, "none"))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 meteor-shower
def meteor_shower():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    for (x, y, col, tx, ty) in [(36, 40, a, 14, 62), (72, 30, o, 52, 50),
                                (96, 66, v, 76, 86)]:
        p.append(line(tx, ty, x - 6, y + 6, col, sw=6))
        p.append(circ_fill(x, y, 10, NEUTRAL_MID))
        p.append(circ(x, y, 10, "none", sw=4))
    p.append(spark(28, 96, 8))
    p.append(spark(112, 104, 7))
    p.append(circ_fill(110, 26, 4, al))
    p.append(circ_fill(56, 92, 4, al))
    return "".join(p)


# ---------------------------------------------------------------- 25 ufo
def ufo():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    d_dome = "M 38 58 A 26 26 0 0 1 90 58 Z"
    p = []
    p.append(ell(64, 66, 54, 16, NEUTRAL_MID))
    p.append(path_fill(d_dome, cl))
    p.append(light_line(48, 40, 58, 34, WHITE, sw=6))
    p.append(path(d_dome, "none"))
    p.append(ell(64, 66, 54, 16, "none"))
    for x, y in [(40, 66), (64, 70), (88, 66)]:
        p.append(circ(x, y, 5, a, sw=4))
    p.append(ell(64, 82, 14, 5, NEUTRAL_DARK, sw=4))
    p.append(spark(106, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 26 alien
def alien():
    g, gs, gl = FAM["verde"]
    a, as_, al = FAM["amarelo"]
    d = ("M 64 18 C 90 18 104 40 100 64 C 96 90 82 110 64 110 "
         "C 46 110 32 90 28 64 C 24 40 38 18 64 18 Z")
    p = []
    p.append(line(52, 22, 46, 14, OUTLINE, sw=4))
    p.append(line(76, 22, 82, 14, OUTLINE, sw=4))
    p.append(circ_fill(46, 12, 4, a))
    p.append(circ_fill(82, 12, 4, a))
    p.append(path_fill(d, g))
    p.append(path_fill("M 28 78 C 32 96 46 110 64 110 C 82 110 96 96 100 78 "
                       "C 92 92 78 100 64 100 C 50 100 36 92 28 78 Z", gs))
    p.append(light_line(42, 32, 54, 24, gl, sw=6))
    p.append(path(d, "none"))
    p.append(path_fill("M 42 56 Q 50 44 60 54 Q 52 68 42 56 Z", OUTLINE))
    p.append(path_fill("M 68 54 Q 78 44 86 56 Q 76 68 68 54 Z", OUTLINE))
    p.append(line(58, 92, 70, 92, OUTLINE, sw=4))
    p.append(spark(108, 30, 6))
    return "".join(p)


# ---------------------------------------------------------------- 27 alien-ship
def alien_ship():
    r, rs, rl = FAM["roxo"]
    a, as_, al = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    d_dome = "M 38 56 A 26 26 0 0 1 90 56 Z"
    p = []
    p.append(ell(64, 64, 54, 16, r))
    p.append(path_fill(d_dome, cl))
    p.append(circ_fill(64, 44, 11, g))
    p.append(circ_fill(60, 43, 3, OUTLINE))
    p.append(circ_fill(68, 43, 3, OUTLINE))
    p.append(light_line(48, 38, 56, 32, WHITE, sw=5))
    p.append(path(d_dome, "none"))
    p.append(ell(64, 64, 54, 16, "none"))
    for x, y in [(40, 64), (64, 68), (88, 64)]:
        p.append(circ(x, y, 5, a, sw=4))
    p.append(spark(106, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 space-suit (corpo inteiro)
def space_suit():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 34, 22, WHITE))
    p.append(shadow_cap_circle(64, 34, 22, 44, NEUTRAL_MID))
    p.append(light_line(50, 22, 58, 16, bl, sw=6))
    p.append(circ(64, 34, 22, "none"))
    p.append(rect(46, 26, 36, 18, 9, "#3F5BD6"))
    p.append(line(50, 32, 58, 32, WHITE, sw=4))
    p.append(rect_fill(40, 56, 48, 34, 10, WHITE))
    p.append(rect_fill(40, 80, 48, 10, 6, NEUTRAL_MID))
    p.append(rect(40, 56, 48, 34, 10, "none"))
    p.append(rect(52, 64, 24, 14, 5, b))
    p.append(circ_fill(60, 71, 3, WHITE))
    p.append(circ_fill(68, 71, 3, a))
    p.append(rect_fill(26, 58, 12, 30, 6, WHITE))
    p.append(rect(26, 58, 12, 30, 6, "none"))
    p.append(rect_fill(90, 58, 12, 30, 6, WHITE))
    p.append(rect(90, 58, 12, 30, 6, "none"))
    p.append(rect_fill(42, 90, 18, 20, 6, WHITE))
    p.append(rect(42, 90, 18, 20, 6, "none"))
    p.append(rect_fill(68, 90, 18, 20, 6, WHITE))
    p.append(rect(68, 90, 18, 20, 6, "none"))
    p.append(rect(40, 108, 22, 8, 4, o))
    p.append(rect(66, 108, 22, 8, 4, o))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 29 space-helmet
def space_helmet():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 62, 46, WHITE))
    p.append(shadow_cap_circle(64, 62, 46, 84, NEUTRAL_MID))
    p.append(light_line(34, 38, 50, 26, bl, sw=8))
    p.append(circ(64, 62, 46, "none"))
    p.append(rect(38, 46, 52, 32, 14, "#3F5BD6"))
    p.append(line(46, 54, 58, 54, WHITE, sw=5))
    p.append(circ_fill(20, 62, 7, o))
    p.append(circ(20, 62, 7, "none", sw=4))
    p.append(circ_fill(108, 62, 7, o))
    p.append(circ(108, 62, 7, "none", sw=4))
    p.append(rect(36, 98, 56, 12, 6, NEUTRAL_DARK))
    p.append(spark(106, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 oxygen-tank
def oxygen_tank():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(path("M 84 80 Q 104 90 100 112", "none", sw=6, stroke=OUTLINE))
    p.append(rect(52, 10, 24, 8, 4, NEUTRAL_DARK))
    p.append(rect(56, 16, 16, 12, 4, NEUTRAL_DARK))
    p.append(rect_fill(44, 28, 40, 80, 16, c))
    p.append(rect_fill(44, 88, 40, 20, 10, cs))
    p.append(light_line(52, 40, 52, 60, cl, sw=7))
    p.append(line(44, 76, 84, 76, cs, sw=4))
    p.append(rect(44, 28, 40, 80, 16, "none"))
    p.append(circ_fill(64, 52, 11, WHITE))
    p.append(circ(64, 52, 11, "none", sw=4))
    p.append(line(64, 52, 70, 46, OUTLINE, sw=4))
    p.append(spark(22, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 moon-base
def moon_base():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    d_dome = "M 28 104 A 36 36 0 0 1 100 104 Z"
    p = []
    p.append(line(12, 104, 116, 104, OUTLINE, sw=6))
    p.append(rect_fill(16, 60, 10, 44, 4, NEUTRAL_DARK))
    p.append(rect(16, 60, 10, 44, 4, "none"))
    p.append(line(21, 60, 21, 44, OUTLINE, sw=4))
    p.append(circ_fill(21, 42, 4, v))
    p.append(path_fill(d_dome, NEUTRAL_LIGHT))
    p.append(rect(56, 80, 16, 24, 6, b))
    p.append(circ_fill(44, 80, 6, c))
    p.append(circ(44, 80, 6, "none", sw=4))
    p.append(circ_fill(84, 80, 6, c))
    p.append(circ(84, 80, 6, "none", sw=4))
    p.append(path(d_dome, "none"))
    p.append(circ_fill(30, 112, 5, NEUTRAL_MID))
    p.append(circ_fill(100, 112, 6, NEUTRAL_MID))
    p.append(circ_fill(24, 30, 4, a))
    p.append(spark(110, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 crater
def crater():
    c, cs, cl = FAM["ciano"]
    p = disc(NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(circ_fill(48, 52, 14, NEUTRAL_DARK))
    p.append(circ_fill(84, 80, 10, NEUTRAL_DARK))
    p.append(circ_fill(76, 38, 7, NEUTRAL_DARK))
    p.append(circ(88, 44, 9, "none", sw=4, stroke=NEUTRAL_DARK))
    p.append(light_line(32, 40, 46, 28, WHITE, sw=8))
    p.append(circ(64, 64, 52, "none"))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 lunar-rover
def lunar_rover():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    p = []
    for x in (34, 94):
        p.append(circ_fill(x, 92, 12, NEUTRAL_DARK))
        p.append(circ(x, 92, 12, "none"))
        p.append(circ_fill(x, 92, 4, NEUTRAL_MID))
    p.append(rect_fill(28, 58, 72, 26, 8, o))
    p.append(rect_fill(28, 76, 72, 8, 4, os_))
    p.append(light_line(36, 64, 52, 64, ol, sw=6))
    p.append(rect(28, 58, 72, 26, 8, "none"))
    p.append(rect(44, 44, 20, 14, 5, b))
    p.append(line(88, 58, 88, 38, OUTLINE, sw=5))
    p.append(rect(82, 30, 14, 10, 4, NEUTRAL_DARK))
    p.append(line(36, 58, 36, 42, OUTLINE, sw=4))
    p.append(circ_fill(36, 40, 4, a))
    p.append(spark(112, 24, 6))
    return "".join(p)


# ---------------------------------------------------------------- 34 space-shuttle
def space_shuttle():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    d = "M 14 64 L 36 48 L 96 48 L 112 58 L 112 70 L 96 80 L 36 80 Z"
    p = []
    p.append(path_fill("M 112 58 L 120 64 L 112 70 Z", a))
    p.append(polygon("56,78 84,78 104,102 72,102", b))
    p.append(polygon("88,48 100,24 110,24 110,48", v))
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 36 72 L 96 72 L 96 80 L 36 80 Z", NEUTRAL_MID))
    p.append(light_line(44, 54, 60, 54, bl, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(28, 58, 4, "#3F5BD6"))
    p.append(circ_fill(38, 56, 4, "#3F5BD6"))
    for y in (56, 64, 72):
        p.append(circ_fill(110, y, 4, NEUTRAL_DARK))
    p.append(spark(20, 22, 6))
    return "".join(p)


# ---------------------------------------------------------------- 35 launch-pad
def launch_pad():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect(22, 16, 18, 92, 4, NEUTRAL_DARK))
    for y in (40, 64, 88):
        p.append(line(22, y, 40, y, WHITE, sw=4))
    p.append(line(40, 28, 66, 28, OUTLINE, sw=5))
    p.append(rect_fill(14, 108, 100, 10, 4, NEUTRAL_MID))
    p.append(rect(14, 108, 100, 10, 4, "none"))
    p.append(path_fill("M 68 80 L 74 96 L 80 80 Z", a))
    p.append(path_fill("M 70 80 L 74 90 L 78 80 Z", o))
    p.append(rect_fill(66, 36, 16, 44, 8, WHITE))
    p.append(rect(66, 36, 16, 44, 8, "none"))
    p.append(polygon("66,36 74,22 82,36", v))
    p.append(circ_fill(74, 52, 4, b))
    p.append(polygon("66,72 58,86 66,86", o))
    p.append(polygon("82,72 90,86 82,86", o))
    p.append(spark(108, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 36 control-room
def control_room():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    d_desk = "M 28 78 L 100 78 L 112 108 L 16 108 Z"
    p = []
    p.append(rect_fill(20, 14, 88, 46, 8, bs))
    p.append(polyline("30,48 44,36 58,42 72,28 86,34 98,26", WHITE, 4))
    p.append(light_line(28, 22, 44, 22, bl, sw=6))
    p.append(rect(20, 14, 88, 46, 8, "none"))
    p.append(path_fill(d_desk, NEUTRAL_MID))
    p.append(path_fill("M 16 96 L 112 96 L 112 108 L 16 108 Z", NEUTRAL_DARK))
    p.append(path(d_desk, "none"))
    for x, col in [(40, v), (58, a), (76, g)]:
        p.append(circ(x, 90, 5, col, sw=4))
    p.append(spark(114, 16, 6))
    return "".join(p)


# ---------------------------------------------------------------- 37 space-telescope
def space_telescope():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(18, 50, 72, 26, 13, NEUTRAL_LIGHT))
    p.append(rect_fill(18, 68, 72, 8, 6, NEUTRAL_MID))
    p.append(rect_fill(18, 50, 14, 26, 8, a))
    p.append(light_line(40, 56, 56, 56, WHITE, sw=6))
    p.append(rect(18, 50, 72, 26, 13, "none"))
    p.append(rect_fill(90, 56, 12, 14, 5, NEUTRAL_DARK))
    p.append(rect(90, 56, 12, 14, 5, "none"))
    p.append(rect(44, 76, 28, 20, 4, bs))
    p.append(line(53, 76, 53, 96, bl, sw=4))
    p.append(line(62, 76, 62, 96, bl, sw=4))
    p.append(line(96, 56, 108, 44, OUTLINE, sw=4))
    p.append(circ_fill(110, 42, 4, "#F25C66"))
    p.append(spark(20, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 38 hubble
def hubble():
    a, as_, al = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect(8, 56, 18, 16, 3, a))
    p.append(line(14, 56, 14, 72, as_, sw=4))
    p.append(line(20, 56, 20, 72, as_, sw=4))
    p.append(rect(102, 56, 18, 16, 3, a))
    p.append(line(108, 56, 108, 72, as_, sw=4))
    p.append(line(114, 56, 114, 72, as_, sw=4))
    p.append(line(26, 64, 28, 64, OUTLINE, sw=5))
    p.append(line(100, 64, 102, 64, OUTLINE, sw=5))
    p.append(rect_fill(28, 52, 72, 24, 12, NEUTRAL_LIGHT))
    p.append(rect_fill(28, 68, 72, 8, 6, NEUTRAL_MID))
    p.append(rect_fill(60, 52, 12, 24, 0, a))
    p.append(light_line(36, 58, 50, 58, WHITE, sw=6))
    p.append(rect(28, 52, 72, 24, 12, "none"))
    p.append(rect(28, 54, 6, 20, 3, "#3F5BD6"))
    p.append(line(64, 52, 64, 36, OUTLINE, sw=4))
    p.append(circ_fill(64, 34, 4, v))
    p.append(rect_fill(52, 88, 24, 10, 4, NEUTRAL_DARK))
    p.append(rect(52, 88, 24, 10, 4, "none"))
    p.append(spark(112, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 gps-satellite
def gps_satellite():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(path("M 90 34 Q 98 26 106 34", "none", sw=5, stroke=c))
    p.append(path("M 96 26 Q 106 16 116 26", "none", sw=5, stroke=c))
    p.append(rect(10, 54, 32, 20, 4, bs))
    p.append(line(20, 54, 20, 74, bl, sw=4))
    p.append(line(30, 54, 30, 74, bl, sw=4))
    p.append(rect(86, 54, 32, 20, 4, bs))
    p.append(line(96, 54, 96, 74, bl, sw=4))
    p.append(line(106, 54, 106, 74, bl, sw=4))
    p.append(line(42, 64, 46, 64, OUTLINE, sw=5))
    p.append(line(82, 64, 86, 64, OUTLINE, sw=5))
    p.append(rect_fill(46, 46, 36, 36, 8, b))
    p.append(rect_fill(46, 72, 36, 10, 5, bs))
    p.append(light_line(52, 54, 64, 54, bl, sw=6))
    p.append(rect(46, 46, 36, 36, 8, "none"))
    p.append(path_fill("M 54 46 A 10 10 0 0 1 74 46 Z", a))
    p.append(path("M 54 46 A 10 10 0 0 1 74 46 Z", "none", sw=4))
    p.append(line(64, 46, 64, 34, OUTLINE, sw=4))
    p.append(circ_fill(64, 32, 4, v))
    p.append(line(64, 82, 64, 94, OUTLINE, sw=4))
    p.append(circ_fill(64, 96, 4, a))
    return "".join(p)


# ---------------------------------------------------------------- 40 weather-satellite
def weather_satellite():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(rect(10, 52, 32, 18, 4, cs))
    p.append(line(20, 52, 20, 70, cl, sw=4))
    p.append(line(30, 52, 30, 70, cl, sw=4))
    p.append(rect(86, 52, 32, 18, 4, cs))
    p.append(line(96, 52, 96, 70, cl, sw=4))
    p.append(line(106, 52, 106, 70, cl, sw=4))
    p.append(line(42, 61, 46, 61, OUTLINE, sw=5))
    p.append(line(82, 61, 86, 61, OUTLINE, sw=5))
    p.append(rect_fill(46, 44, 36, 32, 8, c))
    p.append(rect_fill(46, 66, 36, 10, 5, cs))
    p.append(light_line(52, 52, 64, 52, cl, sw=6))
    p.append(rect(46, 44, 36, 32, 8, "none"))
    p.append(path_fill("M 52 76 A 12 12 0 0 0 76 76 Z", a))
    p.append(path("M 52 76 A 12 12 0 0 0 76 76 Z", "none", sw=4))
    p.append(circ_fill(52, 98, 8, WHITE))
    p.append(circ_fill(76, 98, 8, WHITE))
    p.append(ell(64, 102, 24, 10, WHITE))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 space-debris
def space_debris():
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(polygon("30,30 52,22 58,40 40,52 26,44", NEUTRAL_MID))
    p.append(polygon("78,60 100,54 108,72 92,84 76,76", NEUTRAL_DARK))
    p.append(polygon("88,26 108,20 112,32 92,38", b))
    p.append(line(14, 52, 24, 48, OUTLINE, sw=4))
    p.append(line(96, 92, 106, 88, OUTLINE, sw=4))
    p.append(circ_fill(60, 70, 4, a))
    p.append(circ_fill(30, 84, 4, a))
    p.append(circ_fill(104, 100, 4, a))
    p.append(spark(20, 100, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 astronaut-food
def astronaut_food():
    o, os_, ol = FAM["laranja"]
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(double_line(82, 32, 94, 16, c, w=6, ow=12))
    p.append(rect_fill(40, 30, 48, 68, 10, o))
    p.append(rect_fill(40, 84, 48, 14, 8, os_))
    p.append(light_line(48, 46, 48, 62, ol, sw=6))
    p.append(line(40, 40, 88, 40, OUTLINE, sw=4))
    p.append(rect(40, 30, 48, 68, 10, "none"))
    p.append(rect(50, 54, 28, 26, 6, WHITE))
    p.append(spark_no_stroke(64, 67, 8, a))
    p.append(rect(56, 98, 16, 12, 4, NEUTRAL_DARK))
    p.append(spark(110, 26, 6))
    return "".join(p)


# ---------------------------------------------------------------- 43 zero-gravity
def zero_gravity():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(38, 64, 20, WHITE))
    p.append(shadow_cap_circle(38, 64, 20, 74, NEUTRAL_MID))
    p.append(light_line(26, 52, 34, 46, bl, sw=6))
    p.append(circ(38, 64, 20, "none"))
    p.append(rect(22, 56, 20, 16, 8, "#3F5BD6"))
    p.append(rect_fill(58, 52, 40, 24, 12, WHITE))
    p.append(rect_fill(58, 68, 40, 8, 6, NEUTRAL_MID))
    p.append(rect(58, 52, 40, 24, 12, "none"))
    p.append(rect_fill(60, 38, 10, 14, 4, WHITE))
    p.append(rect(60, 38, 10, 14, 4, "none"))
    p.append(rect_fill(98, 54, 14, 8, 4, WHITE))
    p.append(rect(98, 54, 14, 8, 4, "none"))
    p.append(rect_fill(98, 66, 14, 8, 4, WHITE))
    p.append(rect(98, 66, 14, 8, 4, "none"))
    p.append(circ_fill(108, 32, 7, v))
    p.append(circ(108, 32, 7, "none", sw=4))
    p.append(rect(24, 100, 12, 12, 3, a))
    p.append(circ_fill(92, 100, 4, c))
    p.append(circ_fill(16, 84, 4, bl))
    return "".join(p)


# ---------------------------------------------------------------- 44 spacewalk
def spacewalk():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(circ_fill(40, 52, 16, WHITE))
    p.append(shadow_cap_circle(40, 52, 16, 60, NEUTRAL_MID))
    p.append(circ(40, 52, 16, "none"))
    p.append(rect(28, 46, 18, 12, 6, "#3F5BD6"))
    p.append(rect_fill(30, 68, 22, 26, 8, WHITE))
    p.append(rect(30, 68, 22, 26, 8, "none"))
    p.append(rect_fill(20, 70, 8, 18, 4, WHITE))
    p.append(rect(20, 70, 8, 18, 4, "none"))
    p.append(rect_fill(32, 94, 8, 12, 3, WHITE))
    p.append(rect(32, 94, 8, 12, 3, "none"))
    p.append(rect_fill(42, 94, 8, 12, 3, WHITE))
    p.append(rect(42, 94, 8, 12, 3, "none"))
    p.append(double_path("M 52 80 Q 80 100 104 84", a, w=5, ow=11))
    p.append(rect_fill(104, 60, 14, 48, 6, NEUTRAL_DARK))
    p.append(rect(104, 60, 14, 48, 6, "none"))
    p.append(circ_fill(111, 76, 4, c))
    p.append(spark(88, 24, 7))
    p.append(circ_fill(20, 20, 4, a))
    p.append(circ_fill(76, 44, 4, a))
    return "".join(p)


# ---------------------------------------------------------------- 45 tether
def tether():
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(rect(58, 14, 12, 10, 4, a))
    p.append(circ_fill(64, 58, 34, NEUTRAL_LIGHT))
    p.append(circ(64, 58, 34, "none"))
    p.append(circ(64, 58, 24, "none"))
    p.append(circ(64, 58, 14, "none"))
    p.append(path("M 64 92 Q 64 104 78 108", "none", sw=6, stroke=OUTLINE))
    p.append(double_path("M 78 106 Q 94 106 92 94", o, w=6, ow=12))
    p.append(spark(108, 24, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 docking
def docking():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(rect_fill(12, 52, 44, 24, 12, b))
    p.append(rect_fill(12, 68, 44, 8, 6, "#3F5BD6"))
    p.append(light_line(20, 58, 32, 58, bl, sw=6))
    p.append(rect(12, 52, 44, 24, 12, "none"))
    p.append(polygon("56,52 70,64 56,76", "#3F5BD6"))
    p.append(rect_fill(72, 52, 44, 24, 12, o))
    p.append(rect_fill(72, 68, 44, 8, 6, os_))
    p.append(light_line(96, 58, 108, 58, ol, sw=6))
    p.append(rect(72, 52, 44, 24, 12, "none"))
    p.append(polygon("72,52 58,64 72,76", os_))
    p.append(circ(64, 64, 11, a, sw=4))
    p.append(circ_fill(30, 64, 5, WHITE))
    p.append(circ_fill(98, 64, 5, WHITE))
    p.append(spark(64, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 airlock
def airlock():
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    p.append(rect(14, 58, 8, 12, 3, NEUTRAL_DARK))
    p.append(circ_fill(64, 64, 46, NEUTRAL_MID))
    p.append(shadow_cap_circle(64, 64, 46, 84, NEUTRAL_DARK))
    p.append(light_line(32, 40, 46, 30, WHITE, sw=7))
    p.append(circ(64, 64, 46, "none"))
    p.append(circ_fill(64, 64, 30, NEUTRAL_DARK))
    p.append(circ(64, 64, 30, "none", sw=4))
    p.append(circ_fill(64, 34, 6, c))
    p.append(circ(64, 34, 6, "none", sw=4))
    p.append(circ(64, 64, 14, "none", sw=5))
    p.append(line(64, 50, 64, 78, OUTLINE, sw=4))
    p.append(line(50, 64, 78, 64, OUTLINE, sw=4))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(spark(106, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 mission-patch
def mission_patch():
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    d = "M 64 12 L 106 26 V 62 A 42 42 0 0 1 64 114 A 42 42 0 0 1 22 62 V 26 Z"
    p = []
    p.append(path_fill(d, b))
    p.append(path_fill("M 22 84 A 42 42 0 0 0 106 84 A 42 42 0 0 1 64 114 "
                       "A 42 42 0 0 1 22 84 Z", "#3F5BD6"))
    p.append(light_line(36, 28, 52, 28, bl, sw=7))
    p.append(path(d, "none"))
    p.append(ell(64, 58, 30, 10, "none", sw=4, stroke=WHITE))
    d2, _ = star5_path(64, 58, 20, 8)
    p.append(path_fill(d2, a))
    p.append(path(d2, "none", sw=4))
    p.append(circ_fill(40, 88, 4, WHITE))
    p.append(circ_fill(88, 88, 4, WHITE))
    p.append(spark(110, 20, 6))
    return "".join(p)


# ---------------------------------------------------------------- 49 moon-rock
def moon_rock():
    d = "M 30 52 L 48 30 L 74 24 L 96 38 L 104 62 L 92 88 L 66 102 L 42 94 L 24 76 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(circ_fill(52, 58, 8, NEUTRAL_DARK))
    p.append(circ_fill(76, 72, 6, NEUTRAL_DARK))
    p.append(circ_fill(60, 82, 5, NEUTRAL_DARK))
    p.append(light_line(38, 42, 52, 32, WHITE, sw=7))
    p.append(path(d, "none"))
    p.append(spark(108, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 50 wormhole
def wormhole():
    r, rs, rl = FAM["roxo"]
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ(64, 64, 50, "none", sw=6, stroke=r))
    p.append(circ(62, 62, 38, "none", sw=6, stroke=b))
    p.append(circ(66, 66, 26, "none", sw=6, stroke=c))
    p.append(circ_fill(64, 64, 14, OUTLINE))
    p.append(circ(64, 64, 14, "none", sw=4, stroke=WHITE))
    p.append(spark(20, 24, 7))
    p.append(spark(108, 100, 7))
    p.append(circ_fill(108, 28, 4, WHITE))
    p.append(circ_fill(20, 100, 4, WHITE))
    return "".join(p)


SPACE = [
    ("astronaut", astronaut), ("spaceship", spaceship),
    ("space-station", space_station), ("lunar-module", lunar_module),
    ("mars", mars), ("jupiter", jupiter), ("saturn", saturn),
    ("venus", venus), ("mercury", mercury), ("uranus", uranus),
    ("neptune", neptune), ("pluto", pluto), ("star-cluster", star_cluster),
    ("constellation", constellation), ("milky-way", milky_way),
    ("andromeda", andromeda), ("black-hole", black_hole),
    ("quasar", quasar), ("nebula", nebula), ("galaxy", galaxy),
    ("supernova", supernova), ("meteor", meteor), ("asteroid", asteroid),
    ("meteor-shower", meteor_shower), ("ufo", ufo), ("alien", alien),
    ("alien-ship", alien_ship), ("space-suit", space_suit),
    ("space-helmet", space_helmet), ("oxygen-tank", oxygen_tank),
    ("moon-base", moon_base), ("crater", crater),
    ("lunar-rover", lunar_rover), ("space-shuttle", space_shuttle),
    ("launch-pad", launch_pad), ("control-room", control_room),
    ("space-telescope", space_telescope), ("hubble", hubble),
    ("gps-satellite", gps_satellite), ("weather-satellite", weather_satellite),
    ("space-debris", space_debris), ("astronaut-food", astronaut_food),
    ("zero-gravity", zero_gravity), ("spacewalk", spacewalk),
    ("tether", tether), ("docking", docking), ("airlock", airlock),
    ("mission-patch", mission_patch), ("moon-rock", moon_rock),
    ("wormhole", wormhole),
]

if __name__ == "__main__":
    assert [n for n, _ in SPACE] == NAMES, "ordem/nomes divergem de NAMES"
    assert len(SPACE) == 50
    n_ok = 0
    for name, fn in SPACE:
        if save(name, fn()):
            n_ok += 1
    print(f"gerados: {n_ok}/50")
