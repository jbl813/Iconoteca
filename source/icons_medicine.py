#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de MEDICINA E CORPO HUMANO (Expansão 2).
Estilo Lineal Color (kit do Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada, objeto apertado 100-112, conteúdo em 8-120, centro (64,64).
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
"""
import os, sys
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

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def eye_dot(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

# ---------------------------------------------------------------- 1 eye-chart
def eye_chart():
    p = []
    p.append(rect_fill(20, 14, 80, 100, 10, NEUTRAL_LIGHT))
    p.append(rect_fill(20, 94, 80, 20, 10, NEUTRAL_MID))
    p.append(light_line(28, 22, 46, 22, WHITE, sw=8))
    p.append(rect(20, 14, 80, 100, 10, "none"))
    # olho no topo do quadro
    p.append(path("M 38 46 Q 64 30 90 46 Q 64 60 38 46 Z", WHITE, sw=4))
    p.append(circ_fill(64, 45, 8, FAM["azul"][0]))
    p.append(circ(64, 45, 8, "none", sw=4))
    p.append(circ_fill(64, 45, 3, OUTLINE))
    # fileiras de barras decrescentes (sem letras)
    p.append(line(42, 68, 86, 68, OUTLINE, sw=6))
    p.append(line(50, 82, 78, 82, OUTLINE, sw=6))
    p.append(line(57, 96, 71, 96, OUTLINE, sw=6))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 ear
def ear():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path_fill("M 62 14 Q 92 16 96 48 Q 100 80 82 98 Q 64 114 46 104 Q 30 94 30 72 Q 30 52 42 40 Q 50 32 52 22 Q 54 14 62 14 Z", o))
    p.append(path_fill("M 44 88 Q 58 98 74 88 Q 84 78 84 64 L 76 64 Q 74 78 62 82 Q 50 84 44 78 Z", os_))
    p.append(light_line(44, 30, 54, 22, ol, sw=8))
    p.append(path("M 62 14 Q 92 16 96 48 Q 100 80 82 98 Q 64 114 46 104 Q 30 94 30 72 Q 30 52 42 40 Q 50 32 52 22 Q 54 14 62 14 Z", "none"))
    p.append(path("M 66 32 Q 80 36 80 52 Q 80 66 68 70 Q 58 72 56 64 Q 55 57 62 56", "none", sw=4, stroke=OUTLINE))
    p.append(sp(14, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 nose
def nose():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path_fill("M 64 14 Q 80 14 80 34 L 84 76 Q 84 98 64 98 Q 44 98 44 76 L 48 34 Q 48 14 64 14 Z", o))
    p.append(path_fill("M 48 82 Q 64 92 80 82 Q 80 96 64 98 Q 48 98 48 82 Z", os_))
    p.append(light_line(54, 24, 58, 40, ol, sw=8))
    p.append(path("M 64 14 Q 80 14 80 34 L 84 76 Q 84 98 64 98 Q 44 98 44 76 L 48 34 Q 48 14 64 14 Z", "none"))
    p.append(circ_fill(56, 86, 4, OUTLINE))
    p.append(circ_fill(72, 86, 4, OUTLINE))
    p.append(line(64, 30, 64, 62, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 mouth-open
def mouth_open():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(path_fill("M 20 62 Q 64 40 108 62 Q 100 100 64 104 Q 28 100 20 62 Z", r))
    p.append(path_fill("M 28 92 Q 64 104 100 92 Q 92 102 64 104 Q 36 102 28 92 Z", rs))
    p.append(light_line(32, 52, 48, 46, rl, sw=8))
    p.append(path("M 20 62 Q 64 40 108 62 Q 100 100 64 104 Q 28 100 20 62 Z", "none"))
    p.append(path_fill("M 32 64 Q 64 52 96 64 Q 92 90 64 94 Q 36 90 32 64 Z", OUTLINE))
    p.append(path_fill("M 38 62 Q 64 54 90 62 L 88 72 Q 64 66 40 72 Z", WHITE))
    p.append(line(52, 60, 52, 70, OUTLINE))
    p.append(line(64, 58, 64, 70, OUTLINE))
    p.append(line(76, 60, 76, 70, OUTLINE))
    p.append(path_fill("M 48 86 Q 64 78 80 86 Q 78 94 64 94 Q 50 94 48 86 Z", rl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 lips
def lips():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(path_fill("M 20 62 Q 40 40 64 52 Q 88 40 108 62 Q 88 82 64 82 Q 40 82 20 62 Z", r))
    p.append(path_fill("M 28 72 Q 64 82 100 72 Q 88 82 64 82 Q 40 82 28 72 Z", rs))
    p.append(light_line(36, 52, 52, 46, rl, sw=8))
    p.append(path("M 20 62 Q 40 40 64 52 Q 88 40 108 62 Q 88 82 64 82 Q 40 82 20 62 Z", "none"))
    p.append(path("M 20 62 Q 64 72 108 62", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 teeth
def teeth():
    p = []
    p.append(path_fill("M 26 46 Q 64 28 102 46 L 98 86 Q 64 102 30 86 Z", WHITE))
    p.append(path_fill("M 32 84 Q 64 98 96 84 Q 92 98 64 100 Q 36 98 32 84 Z", NEUTRAL_MID))
    p.append(path("M 26 46 Q 64 28 102 46 L 98 86 Q 64 102 30 86 Z", "none"))
    p.append(line(64, 34, 64, 96, OUTLINE))
    p.append(line(44, 38, 44, 92, OUTLINE))
    p.append(line(84, 38, 84, 92, OUTLINE))
    p.append(line(30, 58, 98, 58, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 toothbrush
def toothbrush():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("22,102 74,50 84,60 32,112", b, stroke=None))
    p.append(path_fill("M 24 106 L 76 54 L 80 58 L 28 110 Z", bs))
    p.append(light_line(30, 96, 62, 64, bl, sw=8))
    p.append(polygon("22,102 74,50 84,60 32,112", "none"))
    p.append(polygon("74,50 100,24 110,34 84,60", WHITE, stroke=None))
    p.append(polygon("74,50 100,24 110,34 84,60", "none", sw=4))
    p.append(line(100, 24, 108, 16, FAM["ciano"][0], sw=5))
    p.append(line(106, 30, 114, 22, FAM["ciano"][0], sw=5))
    p.append(line(110, 34, 118, 26, FAM["ciano"][0], sw=5))
    p.append(line(38, 92, 46, 100, OUTLINE))
    p.append(line(46, 84, 54, 92, OUTLINE))
    p.append(sp(112, 96, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 toothpaste
def toothpaste():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 58 20 Q 56 10 64 8 Q 72 10 70 20 Z", WHITE))
    p.append(path("M 58 20 Q 56 10 64 8 Q 72 10 70 20 Z", "none", sw=4))
    p.append(rect_fill(52, 20, 24, 22, 6, cs))
    p.append(rect(52, 20, 24, 22, 6, "none", sw=4))
    p.append(path_fill("M 44 42 L 84 42 L 80 104 L 48 104 Z", c))
    p.append(path_fill("M 48 88 L 80 88 L 79 104 L 49 104 Z", cs))
    p.append(light_line(50, 50, 50, 78, cl, sw=8))
    p.append(path("M 44 42 L 84 42 L 80 104 L 48 104 Z", "none"))
    p.append(rect_fill(46, 58, 36, 12, 6, WHITE))
    p.append(rect(46, 58, 36, 12, 6, "none", sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 arm
def arm():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(24, 14, 34, 26, 10, FAM["azul"][0]))
    p.append(rect(24, 14, 34, 26, 10, "none"))
    p.append(double_path("M 41 40 L 41 74 Q 41 92 59 92 L 90 92", o, w=20, ow=30))
    p.append(light_line(34, 48, 34, 66, ol, sw=8))
    p.append(circ_fill(98, 92, 12, o))
    p.append(circ(98, 92, 12, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 leg
def leg():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(28, 12, 36, 24, 10, FAM["azul"][0]))
    p.append(rect(28, 12, 36, 24, 10, "none"))
    p.append(double_path("M 46 36 L 46 68 Q 46 86 64 86 L 84 86", o, w=20, ow=30))
    p.append(light_line(38, 44, 38, 62, ol, sw=8))
    p.append(path_fill("M 82 74 L 104 74 Q 114 74 114 86 Q 114 96 100 96 L 82 96 Z", FAM["vermelho"][0]))
    p.append(path("M 82 74 L 104 74 Q 114 74 114 86 Q 114 96 100 96 L 82 96 Z", "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 foot
def foot():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path_fill("M 22 92 Q 22 76 40 72 L 54 68 Q 62 56 76 56 L 98 56 Q 110 56 110 68 Q 110 78 98 82 L 90 92 Q 90 100 78 100 L 36 100 Q 22 100 22 92 Z", o))
    p.append(path_fill("M 26 90 Q 40 98 78 98 L 78 100 L 36 100 Q 22 100 22 92 Z", os_))
    p.append(light_line(34, 78, 52, 72, ol, sw=8))
    p.append(path("M 22 92 Q 22 76 40 72 L 54 68 Q 62 56 76 56 L 98 56 Q 110 56 110 68 Q 110 78 98 82 L 90 92 Q 90 100 78 100 L 36 100 Q 22 100 22 92 Z", "none"))
    p.append(line(88, 58, 88, 70, OUTLINE))
    p.append(line(98, 58, 98, 70, OUTLINE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 knee
def knee():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(50, 12, 28, 44, 10, o))
    p.append(rect_fill(50, 72, 28, 44, 10, o))
    p.append(rect_fill(50, 88, 28, 28, 10, os_))
    p.append(light_line(56, 20, 56, 44, ol, sw=8))
    p.append(rect(50, 12, 28, 44, 10, "none"))
    p.append(rect(50, 72, 28, 44, 10, "none", sw=4))
    p.append(circ_fill(64, 64, 15, WHITE))
    p.append(circ(64, 64, 15, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 elbow
def elbow():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("36,12 62,12 56,64 30,64", o, stroke=None))
    p.append(polygon("34,64 100,64 100,88 34,88", o, stroke=None))
    p.append(path_fill("M 34 78 L 100 78 L 100 88 L 34 88 Z", os_))
    p.append(light_line(42, 20, 46, 52, ol, sw=8))
    p.append(polygon("36,12 62,12 56,64 30,64", "none"))
    p.append(polygon("34,64 100,64 100,88 34,88", "none"))
    p.append(circ_fill(46, 64, 12, WHITE))
    p.append(circ(46, 64, 12, "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 finger
def finger():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(52, 14, 24, 96, 12, o))
    p.append(rect_fill(52, 88, 24, 22, 12, os_))
    p.append(light_line(58, 22, 58, 48, ol, sw=8))
    p.append(rect(52, 14, 24, 96, 12, "none"))
    p.append(rect_fill(58, 22, 12, 18, 6, FAM["rosa"][2]))
    p.append(rect(58, 22, 12, 18, 6, "none", sw=4))
    p.append(line(54, 62, 74, 62, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 thumb
def thumb():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path_fill("M 44 110 L 44 56 Q 44 40 54 30 Q 60 16 72 16 Q 84 16 84 30 L 84 110 Z", o))
    p.append(path_fill("M 44 92 L 84 92 L 84 110 L 44 110 Z", os_))
    p.append(light_line(50, 26, 56, 48, ol, sw=8))
    p.append(path("M 44 110 L 44 56 Q 44 40 54 30 Q 60 16 72 16 Q 84 16 84 30 L 84 110 Z", "none"))
    p.append(rect_fill(60, 24, 12, 20, 6, FAM["rosa"][2]))
    p.append(rect(60, 24, 12, 20, 6, "none", sw=4))
    p.append(line(46, 66, 82, 66, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 bone
def bone():
    p = []
    for (x, y) in [(30, 54), (30, 74), (98, 54), (98, 74)]:
        p.append(circ_fill(x, y, 12, WHITE))
    p.append(rect_fill(30, 62, 68, 12, 6, WHITE))
    p.append(rect_fill(30, 68, 68, 6, 3, NEUTRAL_MID))
    for (x, y) in [(30, 54), (30, 74), (98, 54), (98, 74)]:
        p.append(circ(x, y, 12, "none"))
    p.append(line(40, 62, 88, 62, OUTLINE))
    p.append(line(40, 74, 88, 74, OUTLINE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 skeleton
def skeleton():
    p = []
    p.append(circ_fill(64, 28, 16, WHITE))
    p.append(circ(64, 28, 16, "none"))
    p.append(circ_fill(58, 26, 3, OUTLINE))
    p.append(circ_fill(70, 26, 3, OUTLINE))
    p.append(line(58, 40, 70, 40, OUTLINE))
    p.append(rect_fill(40, 52, 48, 34, 12, WHITE))
    p.append(rect(40, 52, 48, 34, 12, "none", sw=4))
    p.append(line(44, 62, 84, 62, OUTLINE))
    p.append(line(44, 72, 84, 72, OUTLINE))
    p.append(line(44, 82, 84, 82, OUTLINE))
    p.append(line(64, 86, 64, 96, OUTLINE, sw=5))
    p.append(line(40, 52, 28, 70, OUTLINE, sw=5))
    p.append(line(88, 52, 100, 70, OUTLINE, sw=5))
    p.append(line(56, 96, 52, 114, OUTLINE, sw=5))
    p.append(line(72, 96, 76, 114, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 ribcage
def ribcage():
    p = []
    p.append(double_path("M 64 14 L 64 114", WHITE, w=10, ow=18))
    for y in (28, 46, 64, 82):
        p.append(double_path(f"M 64 {y} Q 44 {y} 32 {y+12}", WHITE, w=8, ow=16))
        p.append(double_path(f"M 64 {y} Q 84 {y} 96 {y+12}", WHITE, w=8, ow=16))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 spine
def spine():
    p = []
    for y in (16, 34, 52, 70, 88):
        p.append(rect_fill(48, y, 32, 14, 7, WHITE))
        p.append(rect(48, y, 32, 14, 7, "none", sw=4))
        p.append(circ_fill(64, y + 7, 3, NEUTRAL_MID))
    p.append(line(64, 102, 64, 112, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 muscle
def muscle():
    v, vs, vl = FAM["vermelho"]
    p = []
    # braço superior com bíceps
    p.append(path_fill("M 36 110 L 36 58 Q 36 34 56 28 Q 76 26 78 44 Q 79 56 70 62 L 70 110 Z", v))
    p.append(path_fill("M 36 92 L 70 92 L 70 110 L 36 110 Z", vs))
    p.append(light_line(44, 40, 52, 52, vl, sw=8))
    p.append(path("M 36 110 L 36 58 Q 36 34 56 28 Q 76 26 78 44 Q 79 56 70 62 L 70 110 Z", "none"))
    # antebraço levantado + punho
    p.append(polygon("62,72 86,42 98,52 76,78", v, stroke=None))
    p.append(polygon("62,72 86,42 98,52 76,78", "none", sw=4))
    p.append(circ_fill(96, 42, 12, v))
    p.append(circ(96, 42, 12, "none", sw=4))
    p.append(sp(14, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 lungs
def lungs():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(rect_fill(57, 12, 14, 34, 6, FAM["vermelho"][2]))
    p.append(rect(57, 12, 14, 34, 6, "none", sw=4))
    p.append(line(64, 46, 50, 60, OUTLINE, sw=5))
    p.append(line(64, 46, 78, 60, OUTLINE, sw=5))
    p.append(path_fill("M 56 52 Q 32 54 28 76 Q 24 100 48 106 Q 58 108 58 92 L 58 52 Z", r))
    p.append(path_fill("M 72 52 Q 96 54 100 76 Q 104 100 80 106 Q 70 108 70 92 L 70 52 Z", r))
    p.append(path_fill("M 32 92 Q 44 104 56 100 L 56 106 Q 40 106 32 92 Z", rs))
    p.append(path_fill("M 96 92 Q 84 104 72 100 L 72 106 Q 88 106 96 92 Z", rs))
    p.append(path("M 56 52 Q 32 54 28 76 Q 24 100 48 106 Q 58 108 58 92 L 58 52 Z", "none"))
    p.append(path("M 72 52 Q 96 54 100 76 Q 104 100 80 106 Q 70 108 70 92 L 70 52 Z", "none"))
    p.append(light_line(36, 62, 44, 58, rl, sw=8))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 liver
def liver():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 16 64 Q 16 34 50 30 L 94 30 Q 112 30 112 58 Q 112 88 86 92 L 38 96 Q 16 96 16 64 Z", v))
    p.append(path_fill("M 20 76 Q 60 88 106 80 L 106 86 Q 86 92 38 96 Q 16 96 16 80 Z", vs))
    p.append(light_line(30, 42, 52, 40, vl, sw=8))
    p.append(path("M 16 64 Q 16 34 50 30 L 94 30 Q 112 30 112 58 Q 112 88 86 92 L 38 96 Q 16 96 16 64 Z", "none"))
    p.append(path("M 64 32 Q 64 54 58 90", "none", sw=4, stroke=OUTLINE))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 kidney
def kidney():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 66 14 Q 94 16 96 46 Q 98 72 84 90 Q 68 108 50 100 Q 32 92 32 64 Q 32 38 48 26 Q 56 18 66 14 Z", v))
    p.append(path_fill("M 40 84 Q 56 100 74 92 Q 84 86 88 74 Q 76 96 56 100 Q 40 98 40 84 Z", vs))
    p.append(light_line(44, 30, 54, 24, vl, sw=8))
    p.append(path("M 66 14 Q 94 16 96 46 Q 98 72 84 90 Q 68 108 50 100 Q 32 92 32 64 Q 32 38 48 26 Q 56 18 66 14 Z", "none"))
    p.append(path("M 52 44 Q 64 52 62 64 Q 60 76 48 78", "none", sw=4, stroke=OUTLINE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 stomach
def stomach():
    v, vs, vl = FAM["vermelho"]
    p = []
    # silhueta única em J: esôfago + fundo + gancho do piloro
    p.append(path_fill("M 42 12 L 68 12 L 68 38 L 96 38 L 96 56 Q 96 84 74 94 Q 58 100 60 108 Q 62 116 76 114 Q 92 112 98 98 L 110 102 Q 104 120 78 120 Q 54 120 46 104 Q 40 88 54 78 Q 68 70 68 52 L 68 38 L 42 38 Z", v))
    p.append(path_fill("M 48 102 Q 54 116 76 116 Q 94 114 102 100 L 108 102 Q 102 118 78 120 Q 56 120 48 102 Z", vs))
    p.append(light_line(74, 46, 90, 46, vl, sw=8))
    p.append(path("M 42 12 L 68 12 L 68 38 L 96 38 L 96 56 Q 96 84 74 94 Q 58 100 60 108 Q 62 116 76 114 Q 92 112 98 98 L 110 102 Q 104 120 78 120 Q 54 120 46 104 Q 40 88 54 78 Q 68 70 68 52 L 68 38 L 42 38 Z", "none"))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 intestine
def intestine():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(double_path("M 24 36 L 96 36 Q 106 36 106 48 Q 106 60 94 60 L 34 60 Q 22 60 22 72 Q 22 84 34 84 L 94 84 Q 106 84 106 96 Q 106 108 94 108 L 24 108", r, w=14, ow=24))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 bladder
def bladder():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 64 16 Q 92 16 98 44 Q 104 72 86 92 Q 64 108 42 92 Q 24 72 30 44 Q 36 16 64 16 Z", a))
    p.append(path_fill("M 34 72 Q 48 96 64 100 Q 80 96 94 72 Q 86 92 64 100 Q 42 92 34 72 Z", a_s))
    p.append(light_line(42, 30, 54, 24, a_l, sw=8))
    p.append(path("M 64 16 Q 92 16 98 44 Q 104 72 86 92 Q 64 108 42 92 Q 24 72 30 44 Q 36 16 64 16 Z", "none"))
    p.append(rect_fill(57, 100, 14, 16, 6, a_s))
    p.append(rect(57, 100, 14, 16, 6, "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 27 blood
def blood():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 64 18 Q 74 34 74 42 A 10 10 0 1 1 54 42 Q 54 34 64 18 Z", v))
    p.append(path("M 64 18 Q 74 34 74 42 A 10 10 0 1 1 54 42 Q 54 34 64 18 Z", "none", sw=4))
    p.append(circ_fill(48, 60, 10, v))
    p.append(circ(48, 60, 10, "none", sw=4))
    p.append(circ_fill(80, 48, 12, v))
    p.append(circ(80, 48, 12, "none", sw=4))
    p.append(path_fill("M 24 96 Q 64 84 104 96 Q 104 108 64 110 Q 24 108 24 96 Z", v))
    p.append(path("M 24 96 Q 64 84 104 96 Q 104 108 64 110 Q 24 108 24 96 Z", "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 28 blood-drop
def blood_drop():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 64 12 Q 92 52 92 74 A 28 28 0 1 1 36 74 Q 36 52 64 12 Z", v))
    p.append(path_fill("M 44 82 Q 58 98 76 92 Q 84 86 86 76 Q 80 94 64 98 Q 48 98 44 82 Z", vs))
    p.append(light_line(48, 44, 56, 60, vl, sw=8))
    p.append(path("M 64 12 Q 92 52 92 74 A 28 28 0 1 1 36 74 Q 36 52 64 12 Z", "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 blood-bag
def blood_bag():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(64, 12, 64, 20, OUTLINE, sw=5))
    p.append(rect_fill(40, 20, 48, 76, 12, FAM["rosa"][2]))
    p.append(rect_fill(40, 56, 48, 40, 12, v))
    p.append(light_line(48, 28, 48, 48, WHITE, sw=8))
    p.append(rect(40, 20, 48, 76, 12, "none"))
    p.append(line(40, 56, 88, 56, OUTLINE))
    p.append(line(64, 96, 64, 110, OUTLINE, sw=5))
    p.append(circ_fill(64, 114, 5, v))
    p.append(circ(64, 114, 5, "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 30 blood-pressure
def blood_pressure():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(16, 52, 60, 36, 12, b))
    p.append(rect_fill(16, 74, 60, 14, 12, bs))
    p.append(light_line(24, 60, 40, 60, bl, sw=8))
    p.append(rect(16, 52, 60, 36, 12, "none"))
    p.append(line(76, 70, 92, 52, OUTLINE, sw=5))
    p.append(circ_fill(98, 40, 18, WHITE))
    p.append(circ(98, 40, 18, "none"))
    p.append(line(98, 40, 108, 30, OUTLINE))
    p.append(circ_fill(98, 40, 3, OUTLINE))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 31 pulse
def pulse():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 64 104 Q 28 78 28 52 Q 28 30 48 30 Q 58 30 64 40 Q 70 30 80 30 Q 100 30 100 52 Q 100 78 64 104 Z", v))
    p.append(path_fill("M 34 78 Q 50 96 64 100 Q 78 96 94 78 Q 80 94 64 100 Q 48 94 34 78 Z", vs))
    p.append(light_line(38, 42, 48, 36, vl, sw=8))
    p.append(path("M 64 104 Q 28 78 28 52 Q 28 30 48 30 Q 58 30 64 40 Q 70 30 80 30 Q 100 30 100 52 Q 100 78 64 104 Z", "none"))
    p.append(polyline("20,66 44,66 52,50 60,80 68,56 76,66 108,66", OUTLINE, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 pulse-monitor
def pulse_monitor():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(16, 24, 96, 72, 10, NEUTRAL_LIGHT))
    p.append(rect_fill(16, 80, 96, 16, 10, NEUTRAL_MID))
    p.append(rect(16, 24, 96, 72, 10, "none"))
    p.append(rect_fill(24, 32, 80, 56, 6, OUTLINE))
    p.append(polyline("28,60 44,60 50,44 58,76 64,52 70,60 100,60", g, 4))
    p.append(circ_fill(96, 92, 3, FAM["vermelho"][0]))
    p.append(rect_fill(52, 96, 24, 10, 4, NEUTRAL_MID))
    p.append(rect(52, 96, 24, 10, 4, "none", sw=4))
    p.append(rect_fill(40, 106, 48, 8, 4, NEUTRAL_MID))
    p.append(rect(40, 106, 48, 8, 4, "none", sw=4))
    p.append(sp(112, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 ecg
def ecg():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(16, 40, 96, 48, 8, WHITE))
    p.append(rect_fill(16, 76, 96, 12, 8, NEUTRAL_MID))
    p.append(rect(16, 40, 96, 48, 8, "none"))
    p.append(line(40, 44, 40, 84, NEUTRAL_MID))
    p.append(line(64, 44, 64, 84, NEUTRAL_MID))
    p.append(line(88, 44, 88, 84, NEUTRAL_MID))
    p.append(line(20, 64, 108, 64, NEUTRAL_MID))
    p.append(polyline("20,64 42,64 50,44 58,84 66,52 72,64 108,64", v, 4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 34 ecg-line
def ecg_line():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_path("M 14 64 L 44 64 L 54 28 L 66 98 L 76 50 L 84 64 L 114 64", v, w=10, ow=18))
    p.append(circ_fill(14, 64, 4, v))
    p.append(circ_fill(114, 64, 4, v))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 35 x-ray
def x_ray():
    p = []
    p.append(rect_fill(28, 12, 72, 104, 10, NEUTRAL_DARK))
    p.append(rect_fill(28, 96, 72, 20, 10, NEUTRAL_MID))
    p.append(rect(28, 12, 72, 104, 10, "none"))
    # osso horizontal grande
    for (x, y) in [(42, 54), (42, 68), (86, 54), (86, 68)]:
        p.append(circ_fill(x, y, 10, WHITE))
    p.append(rect_fill(42, 54, 44, 14, 7, WHITE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 x-ray-chest
def x_ray_chest():
    p = []
    p.append(rect_fill(24, 12, 80, 104, 10, NEUTRAL_DARK))
    p.append(rect(24, 12, 80, 104, 10, "none"))
    p.append(line(64, 20, 64, 108, WHITE, sw=5))
    for y in (32, 48, 64, 80):
        p.append(path(f"M 64 {y} Q 48 {y} 38 {y+10}", "none", sw=4, stroke=WHITE))
        p.append(path(f"M 64 {y} Q 80 {y} 90 {y+10}", "none", sw=4, stroke=WHITE))
    p.append(path_fill("M 58 34 Q 42 38 40 58 Q 38 84 52 92 Q 58 94 58 80 L 58 34 Z", NEUTRAL_LIGHT))
    p.append(path_fill("M 70 34 Q 86 38 88 58 Q 90 84 76 92 Q 70 94 70 80 L 70 34 Z", NEUTRAL_LIGHT))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 37 mri
def mri():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(64, 58, 44, WHITE))
    p.append(circ_fill(64, 58, 24, NEUTRAL_DARK))
    p.append(circ(64, 58, 44, "none"))
    p.append(circ(64, 58, 24, "none", sw=4))
    p.append(rect_fill(16, 66, 96, 12, 6, b))
    p.append(rect(16, 66, 96, 12, 6, "none", sw=4))
    p.append(circ_fill(30, 60, 6, FAM["laranja"][0]))
    p.append(circ(30, 60, 6, "none", sw=4))
    p.append(rect_fill(44, 102, 40, 10, 5, NEUTRAL_MID))
    p.append(rect(44, 102, 40, 10, 5, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 ct-scan
def ct_scan():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(22, 14, 84, 82, 14, WHITE))
    p.append(rect_fill(22, 80, 84, 16, 10, NEUTRAL_MID))
    p.append(rect(22, 14, 84, 82, 14, "none"))
    p.append(circ_fill(64, 55, 26, NEUTRAL_DARK))
    p.append(circ(64, 55, 26, "none", sw=4))
    p.append(rect_fill(12, 62, 104, 12, 6, c))
    p.append(rect(12, 62, 104, 12, 6, "none", sw=4))
    p.append(circ_fill(32, 56, 5, FAM["laranja"][0]))
    p.append(circ(32, 56, 5, "none", sw=4))
    p.append(circ_fill(34, 26, 3, FAM["verde"][0]))
    p.append(circ_fill(94, 26, 3, FAM["verde"][0]))
    p.append(sp(114, 108, 6))
    return "".join(p)

# ---------------------------------------------------------------- 39 ultrasound
def ultrasound():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(16, 14, 84, 62, 10, NEUTRAL_DARK))
    p.append(rect(16, 14, 84, 62, 10, "none"))
    # feto enrolado: cabeça + corpo em C
    p.append(circ_fill(52, 38, 8, NEUTRAL_LIGHT))
    p.append(path("M 44 52 Q 38 66 52 68 Q 68 68 72 56 Q 74 48 66 46", "none", sw=4, stroke=NEUTRAL_LIGHT))
    p.append(polygon("88,84 104,84 100,104 92,104", c, stroke=None))
    p.append(polygon("88,84 104,84 100,104 92,104", "none", sw=4))
    p.append(line(96, 104, 96, 114, OUTLINE, sw=5))
    p.append(path("M 96 84 Q 108 70 100 62", "none", sw=4, stroke=OUTLINE))
    p.append(sp(114, 20, 6))
    return "".join(p)

# ---------------------------------------------------------------- 40 vaccine
def vaccine():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(line(86, 42, 108, 20, OUTLINE, sw=5))
    p.append(polygon("44,84 84,44 94,54 54,94", c, stroke=None))
    p.append(polygon("68,60 84,44 94,54 78,70", g, stroke=None))
    p.append(polygon("44,84 84,44 94,54 54,94", "none"))
    p.append(line(44, 84, 28, 100, OUTLINE, sw=5))
    p.append(line(22, 94, 34, 106, OUTLINE, sw=5))
    p.append(line(56, 72, 66, 82, OUTLINE))
    p.append(line(62, 66, 72, 76, OUTLINE))
    p.append(sp(20, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 vaccine-bottle
def vaccine_bottle():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(50, 16, 28, 14, 6, FAM["azul"][0]))
    p.append(rect(50, 16, 28, 14, 6, "none", sw=4))
    p.append(rect_fill(54, 30, 20, 12, 4, cl))
    p.append(rect(54, 30, 20, 12, 4, "none", sw=4))
    p.append(rect_fill(42, 42, 44, 66, 12, c))
    p.append(rect_fill(42, 88, 44, 20, 12, cs))
    p.append(rect(42, 42, 44, 66, 12, "none"))
    p.append(rect_fill(48, 58, 32, 30, 6, WHITE))
    p.append(rect(48, 58, 32, 30, 6, "none", sw=4))
    p.append(path(plus_path(64, 73, 10, 3), FAM["verde"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 medicine-bottle
def medicine_bottle():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(44, 16, 40, 20, 6, FAM["vermelho"][0]))
    p.append(rect(44, 16, 40, 20, 6, "none"))
    p.append(rect_fill(40, 36, 48, 72, 12, ol))
    p.append(rect_fill(40, 88, 48, 20, 12, o))
    p.append(rect(40, 36, 48, 72, 12, "none"))
    p.append(rect_fill(46, 54, 36, 30, 6, WHITE))
    p.append(rect(46, 54, 36, 30, 6, "none", sw=4))
    p.append(line(52, 64, 76, 64, OUTLINE))
    p.append(line(52, 74, 68, 74, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 medicine-box
def medicine_box():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(polygon("24,44 40,24 104,24 104,44", gs, stroke=None))
    p.append(polygon("24,44 40,24 104,24 104,44", "none", sw=4))
    p.append(rect_fill(24, 44, 80, 62, 8, g))
    p.append(rect_fill(24, 88, 80, 18, 8, gs))
    p.append(rect(24, 44, 80, 62, 8, "none"))
    p.append(path(plus_path(64, 72, 16, 5), WHITE, sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 44 capsule
def capsule():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(22, 50, 42, 28, 14, v))
    p.append(rect_fill(64, 50, 42, 28, 14, WHITE))
    p.append(rect_fill(22, 64, 42, 14, 14, vs))
    p.append(rect_fill(64, 64, 42, 14, 14, NEUTRAL_MID))
    p.append(rect(22, 50, 84, 28, 14, "none"))
    p.append(line(64, 52, 64, 76, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 pill-box
def pill_box():
    p = []
    p.append(rect_fill(18, 40, 92, 56, 10, WHITE))
    p.append(rect_fill(18, 80, 92, 16, 10, NEUTRAL_MID))
    p.append(rect(18, 40, 92, 56, 10, "none"))
    p.append(line(48, 42, 48, 94, OUTLINE))
    p.append(line(79, 42, 79, 94, OUTLINE))
    p.append(circ_fill(33, 62, 7, FAM["verde"][0]))
    p.append(circ(33, 62, 7, "none", sw=4))
    p.append(circ_fill(64, 62, 7, FAM["amarelo"][0]))
    p.append(circ(64, 62, 7, "none", sw=4))
    p.append(circ_fill(94, 62, 7, FAM["rosa"][0]))
    p.append(circ(94, 62, 7, "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 first-aid
def first_aid():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(64, 64, 48, WHITE))
    p.append(circ(64, 64, 48, "none"))
    p.append(path(plus_path(64, 64, 30, 9), v, sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 first-aid-kit
def first_aid_kit():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(48, 22, 32, 16, 8, NEUTRAL_MID))
    p.append(rect(48, 22, 32, 16, 8, "none", sw=4))
    p.append(rect_fill(20, 38, 88, 70, 10, v))
    p.append(rect_fill(20, 88, 88, 20, 10, vs))
    p.append(rect(20, 38, 88, 70, 10, "none"))
    p.append(line(20, 56, 108, 56, OUTLINE))
    p.append(path(plus_path(64, 82, 14, 4), WHITE, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 first-aid-cross
def first_aid_cross():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path(plus_path(64, 64, 52, 11), v))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 crutch
def crutch():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 52 14 L 52 110", c, w=10, ow=18))
    p.append(rect_fill(28, 34, 48, 12, 6, cs))
    p.append(rect(28, 34, 48, 12, 6, "none", sw=4))
    p.append(rect_fill(28, 58, 34, 10, 5, NEUTRAL_MID))
    p.append(rect(28, 58, 34, 10, 5, "none", sw=4))
    p.append(rect_fill(44, 106, 16, 8, 4, OUTLINE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 50 wheelchair
def wheelchair():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(50, 84, 28, WHITE))
    p.append(circ(50, 84, 28, "none"))
    p.append(circ(50, 84, 20, "none", sw=4))
    p.append(line(50, 60, 50, 108, OUTLINE))
    p.append(line(26, 84, 74, 84, OUTLINE))
    p.append(circ_fill(98, 98, 10, WHITE))
    p.append(circ(98, 98, 10, "none", sw=4))
    p.append(line(44, 56, 44, 24, OUTLINE, sw=5))
    p.append(line(44, 56, 88, 56, OUTLINE, sw=5))
    p.append(line(88, 56, 98, 92, OUTLINE, sw=5))
    p.append(circ_fill(48, 18, 7, FAM["laranja"][0]))
    p.append(circ(48, 18, 7, "none", sw=4))
    p.append(line(48, 26, 48, 56, OUTLINE, sw=5))
    p.append(sp(112, 16, 7))
    return "".join(p)

MEDICINE = [
    ("eye-chart", eye_chart), ("ear", ear), ("nose", nose), ("mouth-open", mouth_open),
    ("lips", lips), ("teeth", teeth), ("toothbrush", toothbrush), ("toothpaste", toothpaste),
    ("arm", arm), ("leg", leg), ("foot", foot), ("knee", knee), ("elbow", elbow),
    ("finger", finger), ("thumb", thumb), ("bone", bone), ("skeleton", skeleton),
    ("ribcage", ribcage), ("spine", spine), ("muscle", muscle), ("lungs", lungs),
    ("liver", liver), ("kidney", kidney), ("stomach", stomach), ("intestine", intestine),
    ("bladder", bladder), ("blood", blood), ("blood-drop", blood_drop),
    ("blood-bag", blood_bag), ("blood-pressure", blood_pressure), ("pulse", pulse),
    ("pulse-monitor", pulse_monitor), ("ecg", ecg), ("ecg-line", ecg_line),
    ("x-ray", x_ray), ("x-ray-chest", x_ray_chest), ("mri", mri), ("ct-scan", ct_scan),
    ("ultrasound", ultrasound), ("vaccine", vaccine), ("vaccine-bottle", vaccine_bottle),
    ("medicine-bottle", medicine_bottle), ("medicine-box", medicine_box),
    ("capsule", capsule), ("pill-box", pill_box), ("first-aid", first_aid),
    ("first-aid-kit", first_aid_kit), ("first-aid-cross", first_aid_cross),
    ("crutch", crutch), ("wheelchair", wheelchair),
]

if __name__ == "__main__":
    assert len(MEDICINE) == 50, len(MEDICINE)
    for name, fn in MEDICINE:
        save(name, fn())
