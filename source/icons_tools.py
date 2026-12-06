#!/usr/bin/env python3
"""Ferramentas e oficina — 50 icones Lineal Color para a ICONOTECA.
Importa kit.py de ~/workspace/emojis-p1 (paleta fechada, helpers).
Uma funcao por icone, retornando o inner SVG; save() grava
source/svg/<nome>.svg (nunca sobrescreve um arquivo existente).
Uso: python3 icons_tools.py"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(BASE, "svg")
os.makedirs(SVG_DIR, exist_ok=True)

A, A_S, A_L = FAM["amarelo"]
B, B_S, B_L = FAM["azul"]
C, C_S, C_L = FAM["ciano"]
G, G_S, G_L = FAM["verde"]
O, O_S, O_L = FAM["laranja"]
R, R_S, R_L = FAM["vermelho"]
X, X_S, X_L = FAM["roxo"]
P, P_S, P_L = FAM["rosa"]

def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def hex_pts(cx, cy, r):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k)
        pts.append(f"{round(cx + r * math.cos(ang), 1)},{round(cy + r * math.sin(ang), 1)}")
    return " ".join(pts)

# ---------------------------------------------------------------- 1 wrench
def wrench():
    d = ("M 28 47 A 17 17 0 1 0 28 81 L 92 71 L 102 82 L 116 76 "
         "L 103 64 L 116 52 L 102 46 L 92 57 Z")
    p = [path_fill(d, NEUTRAL_MID),
         shadow_cap_circle(28, 64, 17, 76, NEUTRAL_DARK),
         path_fill("M 34 75 L 90 66 L 90 71 L 34 80 Z", NEUTRAL_DARK),
         light_line(36, 61, 86, 61, NEUTRAL_LIGHT, sw=5),
         path(d, "none"),
         circ_fill(28, 64, 6, OUTLINE),
         spark(108, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 2 screwdriver
def screwdriver():
    p = [rect_fill(42, 12, 44, 44, 12, R),
         rect_fill(42, 44, 44, 12, 6, R_S),
         light_line(50, 20, 78, 20, R_L, sw=6),
         rect(42, 12, 44, 44, 12, "none"),
         line(54, 18, 54, 50, OUTLINE), line(64, 18, 64, 50, OUTLINE),
         line(74, 18, 74, 50, OUTLINE),
         rect_fill(54, 56, 20, 10, 4, NEUTRAL_MID),
         rect(54, 56, 20, 10, 4, "none"),
         rect_fill(58, 66, 12, 34, 4, NEUTRAL_MID),
         rect(58, 66, 12, 34, 4, "none"),
         polygon("58,100 70,100 64,116", NEUTRAL_MID),
         spark(104, 20, 8)]
    return "".join(p)

# ---------------------------------------------------------------- 3 drill
def drill():
    p = [rect_fill(16, 36, 68, 36, 10, B),
         rect_fill(16, 62, 68, 10, 5, B_S),
         light_line(24, 44, 72, 44, B_L, sw=6),
         rect(16, 36, 68, 36, 10, "none"),
         rect_fill(84, 44, 16, 20, 6, NEUTRAL_MID),
         rect(84, 44, 16, 20, 6, "none"),
         polygon("100,50 118,52 118,56 100,58", NEUTRAL_DARK),
         rect_fill(32, 72, 22, 34, 8, NEUTRAL_DARK),
         rect(32, 72, 22, 34, 8, "none"),
         rect_fill(56, 72, 10, 14, 4, R),
         rect(56, 72, 10, 14, 4, "none"),
         rect_fill(24, 104, 40, 12, 6, NEUTRAL_MID),
         rect(24, 104, 40, 12, 6, "none"),
         spark(110, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 4 saw
def saw():
    # lamina com dentes na borda inferior
    pts = ["M 36 40 L 114 34 L 114 58"]
    x = 114
    tip = False
    while x > 36:
        x = max(36, x - 9)
        y_edge = 78 - (x - 36) * (20 / 78)
        if tip:
            pts.append(f"L {x} {round(y_edge + 8, 1)}")
        else:
            pts.append(f"L {x} {round(y_edge, 1)}")
        tip = not tip
    pts.append("L 36 40 Z")
    d = " ".join(pts)
    p = [rect_fill(14, 34, 22, 36, 8, O),
         rect(14, 34, 22, 36, 8, "none"),
         circ_fill(25, 52, 5, OUTLINE),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 36 70 L 114 54 L 114 58 L 36 78 Z", NEUTRAL_DARK),
         light_line(44, 44, 106, 40, NEUTRAL_LIGHT, sw=5),
         path(d, "none"),
         spark(108, 16, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 5 axe
def axe():
    d = "M 40 10 H 94 Q 120 29 94 48 H 40 Z"
    p = [path_fill(d, NEUTRAL_MID),
         rect_fill(40, 40, 54, 8, 4, NEUTRAL_DARK),
         light_line(48, 16, 86, 16, NEUTRAL_LIGHT, sw=5),
         path(d, "none"),
         rect_fill(52, 40, 14, 76, 7, O),
         rect_fill(52, 100, 14, 16, 7, O_S),
         light_line(56, 48, 56, 92, O_L, sw=4),
         rect(52, 40, 14, 76, 7, "none"),
         spark(18, 18, 8)]
    return "".join(p)

# ---------------------------------------------------------------- 6 pliers
def pliers():
    p = [double_path("M 52 16 L 62 50", NEUTRAL_MID, w=14, ow=24),
         double_path("M 76 16 L 66 50", NEUTRAL_MID, w=14, ow=24),
         double_path("M 58 58 L 40 112", NEUTRAL_MID, w=14, ow=24),
         double_path("M 70 58 L 88 112", NEUTRAL_MID, w=14, ow=24),
         double_line(52, 82, 40, 112, R, w=12, ow=22),
         double_line(76, 82, 88, 112, R, w=12, ow=22),
         circ(64, 54, 11, NEUTRAL_MID),
         circ_fill(64, 54, 4, OUTLINE),
         spark(104, 20, 8)]
    return "".join(p)

# ---------------------------------------------------------------- 7 tape-measure
def tape_measure():
    p = [rect_fill(22, 40, 76, 68, 18, A),
         rect_fill(22, 88, 76, 20, 10, A_S),
         light_line(32, 50, 88, 50, A_L, sw=6),
         rect(22, 40, 76, 68, 18, "none"),
         rect_fill(56, 14, 18, 28, 4, NEUTRAL_MID),
         rect(56, 14, 18, 28, 4, "none"),
         line(60, 20, 70, 20, OUTLINE), line(60, 28, 70, 28, OUTLINE),
         circ(60, 74, 20, WHITE),
         line(60, 60, 60, 66, OUTLINE), line(52, 74, 58, 74, OUTLINE),
         line(62, 74, 68, 74, OUTLINE), line(60, 82, 60, 88, OUTLINE),
         circ_fill(60, 74, 4, OUTLINE),
         spark(110, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 8 level-tool
def level_tool():
    p = [rect_fill(12, 48, 104, 32, 10, A),
         rect_fill(12, 68, 104, 12, 6, A_S),
         light_line(20, 54, 108, 54, A_L, sw=5),
         rect(12, 48, 104, 32, 10, "none"),
         circ(36, 64, 9, WHITE), circ_fill(36, 64, 3, OUTLINE),
         rect(54, 54, 20, 20, 6, WHITE), circ_fill(64, 64, 4, OUTLINE),
         circ(92, 64, 9, WHITE), circ_fill(92, 64, 3, OUTLINE),
         spark(64, 22, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 9 toolbox
def toolbox():
    p = [double_path("M 48 38 V 28 Q 64 16 80 28 V 38", NEUTRAL_DARK, w=10, ow=20),
         rect_fill(16, 38, 96, 22, 10, R),
         light_line(24, 44, 104, 44, R_L, sw=5),
         rect(16, 38, 96, 22, 10, "none"),
         rect_fill(16, 60, 96, 48, 10, R_S),
         light_line(24, 66, 104, 66, R_L, sw=4),
         rect(16, 60, 96, 48, 10, "none"),
         rect_fill(34, 54, 12, 16, 4, NEUTRAL_MID),
         rect(34, 54, 12, 16, 4, "none"),
         rect_fill(82, 54, 12, 16, 4, NEUTRAL_MID),
         rect(82, 54, 12, 16, 4, "none"),
         rect_fill(24, 106, 14, 8, 4, NEUTRAL_DARK),
         rect(24, 106, 14, 8, 4, "none"),
         rect_fill(90, 106, 14, 8, 4, NEUTRAL_DARK),
         rect(90, 106, 14, 8, 4, "none"),
         spark(112, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 10 nail
def nail():
    p = [double_path("M 40 38 L 94 92", NEUTRAL_MID, w=10, ow=20),
         polygon("92,90 104,102 90,100", NEUTRAL_DARK),
         light_line(46, 42, 88, 84, NEUTRAL_LIGHT, sw=4),
         circ(34, 30, 11, NEUTRAL_MID),
         circ_fill(34, 30, 4, OUTLINE),
         spark(108, 20, 8)]
    return "".join(p)

# ---------------------------------------------------------------- 11 screw
def screw():
    d = "M 40 38 L 48 46 L 96 94 L 88 102 Z"
    p = [path_fill(d, NEUTRAL_MID),
         light_line(44, 44, 88, 88, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         line(52, 50, 60, 42, OUTLINE), line(62, 60, 70, 52, OUTLINE),
         line(72, 70, 80, 62, OUTLINE), line(82, 80, 90, 72, OUTLINE),
         circ(34, 30, 13, NEUTRAL_MID),
         line(26, 30, 42, 30, OUTLINE, sw=5),
         spark(108, 18, 8)]
    return "".join(p)

# ---------------------------------------------------------------- 12 bolt
def bolt():
    p = [polygon(hex_pts(64, 26, 20), NEUTRAL_MID),
         circ_fill(64, 26, 5, OUTLINE),
         rect_fill(52, 42, 24, 62, 4, NEUTRAL_MID),
         rect_fill(52, 88, 24, 16, 4, NEUTRAL_DARK),
         light_line(56, 46, 72, 46, NEUTRAL_LIGHT, sw=4),
         rect(52, 42, 24, 62, 4, "none"),
         line(52, 54, 76, 54, OUTLINE), line(52, 66, 76, 66, OUTLINE),
         line(52, 78, 76, 78, OUTLINE),
         spark(106, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 13 nut
def nut():
    p = [polygon(hex_pts(64, 64, 42), NEUTRAL_MID),
         path_fill("M 43 88 L 85 88 L 85 100 L 43 100 Z", NEUTRAL_DARK),
         light_line(36, 40, 60, 40, NEUTRAL_LIGHT, sw=5),
         polygon(hex_pts(64, 64, 42), "none"),
         circ_fill(64, 64, 17, OUTLINE),
         circ(64, 64, 17, "none"),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 14 washer
def washer():
    p = [circ_fill(64, 64, 46, NEUTRAL_MID),
         shadow_cap_circle(64, 64, 46, 86, NEUTRAL_DARK),
         light_line(34, 40, 52, 28, NEUTRAL_LIGHT, sw=8),
         circ(64, 64, 46, "none"),
         circ_fill(64, 64, 20, OUTLINE),
         circ(64, 64, 20, "none"),
         spark(106, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 15 chainsaw
def chainsaw():
    p = [double_path("M 30 46 V 36 Q 44 26 58 36 V 46", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(14, 46, 66, 42, 10, O),
         rect_fill(14, 74, 66, 14, 7, O_S),
         light_line(22, 52, 72, 52, O_L, sw=5),
         rect(14, 46, 66, 42, 10, "none"),
         rect_fill(74, 42, 10, 36, 5, NEUTRAL_DARK),
         rect(74, 42, 10, 36, 5, "none"),
         rect_fill(84, 54, 32, 22, 10, NEUTRAL_MID),
         rect(84, 54, 32, 22, 10, "none"),
         line(92, 52, 92, 58, OUTLINE), line(102, 52, 102, 58, OUTLINE),
         line(92, 72, 92, 78, OUTLINE), line(102, 72, 102, 78, OUTLINE),
         spark(110, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 16 grinder
def grinder():
    p = [rect_fill(14, 40, 58, 30, 12, B),
         rect_fill(14, 60, 58, 10, 6, B_S),
         light_line(22, 46, 64, 46, B_L, sw=5),
         rect(14, 40, 58, 30, 12, "none"),
         rect_fill(20, 70, 12, 34, 6, NEUTRAL_DARK),
         rect(20, 70, 12, 34, 6, "none"),
         circ_fill(88, 78, 28, NEUTRAL_MID),
         shadow_cap_circle(88, 78, 28, 94, NEUTRAL_DARK),
         circ(88, 78, 28, "none"),
         circ_fill(88, 78, 7, OUTLINE),
         path("M 64 66 A 28 28 0 0 1 112 66", "none", sw=6, stroke=OUTLINE),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 17 welder
def welder():
    p = [double_path("M 28 100 L 66 62", NEUTRAL_DARK, w=16, ow=26),
         double_line(28, 100, 48, 80, R, w=12, ow=22),
         polygon("64,64 84,44 90,50 70,70", O),
         spark(94, 38, 12)]
    return "".join(p)

# ---------------------------------------------------------------- 18 workbench
def workbench():
    p = [rect_fill(12, 42, 104, 14, 6, O),
         rect_fill(12, 50, 104, 6, 3, O_S),
         light_line(20, 46, 108, 46, O_L, sw=4),
         rect(12, 42, 104, 14, 6, "none"),
         rect_fill(20, 56, 12, 56, 4, NEUTRAL_DARK),
         rect(20, 56, 12, 56, 4, "none"),
         rect_fill(96, 56, 12, 56, 4, NEUTRAL_DARK),
         rect(96, 56, 12, 56, 4, "none"),
         rect_fill(32, 84, 64, 10, 4, NEUTRAL_MID),
         rect(32, 84, 64, 10, 4, "none"),
         rect_fill(76, 22, 28, 20, 4, B),
         rect(76, 22, 28, 20, 4, "none"),
         line(80, 26, 80, 38, OUTLINE),
         spark(20, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 19 clamp
def clamp():
    p = [double_path("M 92 22 A 36 36 0 1 0 92 106", NEUTRAL_MID, w=14, ow=24),
         rect_fill(84, 20, 16, 10, 4, NEUTRAL_MID),
         rect(84, 20, 16, 10, 4, "none"),
         double_line(92, 108, 92, 80, NEUTRAL_DARK, w=8, ow=18),
         rect_fill(84, 70, 16, 10, 4, NEUTRAL_MID),
         rect(84, 70, 16, 10, 4, "none"),
         line(76, 108, 108, 108, OUTLINE, sw=8),
         circ_fill(76, 108, 5, OUTLINE), circ_fill(108, 108, 5, OUTLINE),
         spark(20, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 20 vise
def vise():
    p = [rect_fill(16, 94, 96, 16, 6, NEUTRAL_DARK),
         rect(16, 94, 96, 16, 6, "none"),
         rect_fill(22, 46, 20, 48, 4, B),
         rect(22, 46, 20, 48, 4, "none"),
         rect_fill(86, 46, 20, 48, 4, B),
         rect(86, 46, 20, 48, 4, "none"),
         rect_fill(22, 40, 20, 8, 4, NEUTRAL_MID),
         rect(22, 40, 20, 8, 4, "none"),
         double_line(42, 70, 86, 70, NEUTRAL_MID, w=10, ow=20),
         line(58, 60, 70, 80, OUTLINE, sw=6),
         circ_fill(58, 60, 4, OUTLINE), circ_fill(70, 80, 4, OUTLINE),
         spark(110, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 21 chisel
def chisel():
    d = "M 54 52 L 74 52 L 70 112 L 58 112 Z"
    p = [rect_fill(46, 12, 36, 30, 10, O),
         rect_fill(46, 34, 36, 8, 4, O_S),
         light_line(52, 18, 78, 18, O_L, sw=5),
         rect(46, 12, 36, 30, 10, "none"),
         rect_fill(50, 42, 28, 10, 4, NEUTRAL_MID),
         rect(50, 42, 28, 10, 4, "none"),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 58 100 L 70 100 L 70 112 L 58 112 Z", NEUTRAL_DARK),
         light_line(58, 58, 58, 92, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         line(58, 104, 70, 104, OUTLINE),
         spark(106, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 22 file-tool
def file_tool():
    d = "M 44 38 L 102 96 L 112 112 L 96 110 L 38 52 Z"
    p = [polygon("14,30 30,14 46,30 30,46", NEUTRAL_DARK),
         path_fill(d, NEUTRAL_MID),
         light_line(50, 46, 96, 92, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         line(57, 53, 49, 61, OUTLINE), line(68, 64, 60, 72, OUTLINE),
         line(80, 76, 72, 84, OUTLINE), line(91, 87, 83, 95, OUTLINE),
         spark(108, 16, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 23 sandpaper
def sandpaper():
    p = [rect_fill(30, 18, 68, 92, 6, O),
         rect_fill(30, 92, 68, 18, 6, O_S),
         light_line(38, 26, 72, 26, O_L, sw=5),
         rect(30, 18, 68, 92, 6, "none"),
         polygon("80,18 98,18 98,36", O_L),
         circ_fill(44, 48, 3, OUTLINE), circ_fill(60, 60, 3, OUTLINE),
         circ_fill(76, 48, 3, OUTLINE), circ_fill(52, 76, 3, OUTLINE),
         circ_fill(84, 72, 3, OUTLINE), circ_fill(68, 88, 3, OUTLINE),
         spark(16, 16, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 24 paint-roller
def paint_roller():
    p = [rect_fill(16, 28, 66, 30, 12, WHITE),
         rect_fill(16, 48, 66, 10, 6, NEUTRAL_MID),
         light_line(24, 34, 74, 34, NEUTRAL_LIGHT, sw=5),
         rect(16, 28, 66, 30, 12, "none"),
         double_path("M 82 43 H 96 V 76 H 88", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(80, 76, 16, 36, 8, R),
         rect(80, 76, 16, 36, 8, "none"),
         line(84, 84, 92, 84, OUTLINE), line(84, 94, 92, 94, OUTLINE),
         spark(112, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 25 ladder
def ladder():
    p = [rect_fill(34, 12, 12, 104, 6, O),
         rect_fill(34, 100, 12, 16, 6, O_S),
         rect(34, 12, 12, 104, 6, "none"),
         rect_fill(82, 12, 12, 104, 6, O),
         rect_fill(82, 100, 12, 16, 6, O_S),
         rect(82, 12, 12, 104, 6, "none")]
    for y in (26, 50, 74, 98):
        p.append(rect_fill(46, y, 36, 10, 5, NEUTRAL_MID))
        p.append(rect(46, y, 36, 10, 5, "none"))
    p.append(spark(64, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- 26 wheelbarrow
def wheelbarrow():
    d = "M 24 48 L 100 48 L 88 80 L 36 80 Z"
    p = [double_line(28, 48, 12, 32, O, w=8, ow=18),
         double_line(28, 60, 12, 52, O, w=8, ow=18),
         path_fill(d, G),
         path_fill("M 36 72 L 88 72 L 88 80 L 36 80 Z", G_S),
         light_line(32, 54, 92, 54, G_L, sw=5),
         path(d, "none"),
         double_line(40, 80, 34, 108, NEUTRAL_DARK, w=6, ow=16),
         circ(86, 92, 16, NEUTRAL_DARK),
         circ_fill(86, 92, 5, NEUTRAL_LIGHT),
         spark(16, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 27 shovel
def shovel():
    d = "M 46 78 L 82 78 L 76 112 L 64 118 L 52 112 Z"
    p = [circ(64, 20, 12, O),
         circ_fill(64, 20, 5, NEUTRAL_LIGHT),
         rect_fill(58, 28, 12, 50, 6, O),
         rect(58, 28, 12, 50, 6, "none"),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 52 100 L 76 100 L 76 112 L 64 118 L 52 112 Z", NEUTRAL_DARK),
         light_line(52, 84, 76, 84, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         spark(104, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 28 rake
def rake():
    p = [rect_fill(58, 12, 12, 54, 6, O),
         rect(58, 12, 12, 54, 6, "none"),
         rect_fill(54, 60, 20, 10, 4, NEUTRAL_DARK),
         rect(54, 60, 20, 10, 4, "none"),
         rect_fill(14, 66, 100, 12, 6, NEUTRAL_MID),
         rect_fill(14, 72, 100, 6, 3, NEUTRAL_DARK),
         rect(14, 66, 100, 12, 6, "none")]
    for x in (22, 38, 54, 70, 86, 102):
        p.append(line(x, 78, x, 96, OUTLINE, sw=5))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 29 hoe
def hoe():
    d = "M 74 62 L 112 62 L 112 92 L 88 92 L 74 78 Z"
    p = [double_path("M 30 18 L 74 62", O, w=12, ow=22),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 88 84 L 112 84 L 112 92 L 88 92 Z", NEUTRAL_DARK),
         light_line(80, 68, 106, 68, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         spark(104, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 30 trowel
def trowel():
    d = "M 54 54 L 114 74 L 66 112 L 54 100 Z"
    p = [double_path("M 26 26 L 54 54", NEUTRAL_DARK, w=12, ow=22),
         double_line(26, 26, 40, 40, R, w=10, ow=20),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 60 104 L 66 112 L 54 100 Z", NEUTRAL_DARK),
         light_line(64, 66, 100, 80, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 31 jackhammer
def jackhammer():
    p = [double_path("M 42 30 H 26 V 44", NEUTRAL_DARK, w=8, ow=18),
         double_path("M 86 30 H 102 V 44", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(42, 18, 44, 54, 10, B),
         rect_fill(42, 58, 44, 14, 7, B_S),
         light_line(50, 24, 78, 24, B_L, sw=5),
         rect(42, 18, 44, 54, 10, "none"),
         rect_fill(50, 72, 28, 10, 4, NEUTRAL_DARK),
         rect(50, 72, 28, 10, 4, "none"),
         polygon("56,82 72,82 68,116 60,116", NEUTRAL_MID),
         spark(112, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 32 crane
def crane():
    p = [rect_fill(14, 28, 100, 14, 6, A),
         light_line(20, 32, 108, 32, A_L, sw=4),
         rect(14, 28, 100, 14, 6, "none"),
         rect_fill(16, 42, 14, 16, 4, NEUTRAL_DARK),
         rect(16, 42, 14, 16, 4, "none"),
         rect_fill(30, 44, 16, 72, 4, A),
         rect(30, 44, 16, 72, 4, "none"),
         line(30, 60, 46, 60, OUTLINE), line(30, 76, 46, 76, OUTLINE),
         line(30, 92, 46, 92, OUTLINE), line(30, 60, 46, 76, OUTLINE, sw=3),
         rect_fill(48, 44, 18, 16, 4, B),
         rect(48, 44, 18, 16, 4, "none"),
         line(100, 42, 100, 76, OUTLINE, sw=5),
         path("M 100 76 V 88 A 8 8 0 0 0 112 84", "none", sw=5, stroke=OUTLINE),
         spark(110, 16, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 33 forklift
def forklift():
    p = [rect_fill(84, 18, 10, 92, 4, NEUTRAL_MID),
         rect(84, 18, 10, 92, 4, "none"),
         rect_fill(98, 18, 8, 92, 4, NEUTRAL_DARK),
         rect(98, 18, 8, 92, 4, "none"),
         double_line(94, 104, 116, 104, NEUTRAL_MID, w=8, ow=18),
         rect_fill(80, 60, 16, 20, 4, B),
         rect(80, 60, 16, 20, 4, "none"),
         double_path("M 22 64 V 36 H 62 V 64", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(18, 30, 48, 10, 5, O),
         rect(18, 30, 48, 10, 5, "none"),
         rect_fill(14, 64, 70, 36, 8, O),
         rect_fill(14, 88, 70, 12, 6, O_S),
         light_line(22, 70, 76, 70, O_L, sw=5),
         rect(14, 64, 70, 36, 8, "none"),
         circ(34, 104, 11, NEUTRAL_DARK),
         circ_fill(34, 104, 4, NEUTRAL_LIGHT),
         circ(66, 104, 11, NEUTRAL_DARK),
         circ_fill(66, 104, 4, NEUTRAL_LIGHT),
         spark(16, 16, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 34 gear
def gear():
    pts = []
    for k in range(8):
        for da in (-10, 10):
            ang = math.radians(45 * k + da)
            pts.append(f"{round(64 + 48 * math.cos(ang), 1)},{round(64 + 48 * math.sin(ang), 1)}")
        ang = math.radians(45 * k + 22.5)
        pts.append(f"{round(64 + 38 * math.cos(ang), 1)},{round(64 + 38 * math.sin(ang), 1)}")
    p = [polygon(" ".join(pts), NEUTRAL_MID),
         light_line(34, 44, 48, 32, NEUTRAL_LIGHT, sw=6),
         circ_fill(64, 64, 13, OUTLINE),
         circ(64, 64, 13, "none"),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 35 spring
def spring():
    p = [line(36, 16, 92, 16, OUTLINE, sw=8),
         double_path("M 40 24 L 88 36 L 40 48 L 88 60 L 40 72 L 88 84 L 40 96 L 88 108",
                     NEUTRAL_MID, w=10, ow=20),
         line(36, 112, 92, 112, OUTLINE, sw=8),
         spark(112, 16, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 36 magnet
def magnet():
    p = [double_path("M 42 22 V 62 A 22 22 0 0 0 86 62 V 22", R, w=18, ow=28),
         rect_fill(34, 14, 16, 16, 4, NEUTRAL_MID),
         rect(34, 14, 16, 16, 4, "none"),
         rect_fill(78, 14, 16, 16, 4, NEUTRAL_MID),
         rect(78, 14, 16, 16, 4, "none"),
         spark(110, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 37 flashlight
def flashlight():
    p = [rect_fill(14, 52, 62, 26, 12, B),
         rect_fill(14, 66, 62, 12, 6, B_S),
         light_line(22, 58, 68, 58, B_L, sw=5),
         rect(14, 52, 62, 26, 12, "none"),
         rect_fill(34, 44, 16, 8, 4, NEUTRAL_DARK),
         rect(34, 44, 16, 8, 4, "none"),
         rect_fill(76, 44, 26, 42, 8, NEUTRAL_MID),
         rect(76, 44, 26, 42, 8, "none"),
         rect_fill(102, 48, 14, 34, 6, A_L),
         rect(102, 48, 14, 34, 6, "none"),
         spark(110, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 38 lantern
def lantern():
    p = [double_path("M 50 34 V 24 Q 64 12 78 24 V 34", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(48, 34, 32, 10, 4, NEUTRAL_DARK),
         rect(48, 34, 32, 10, 4, "none"),
         rect_fill(40, 44, 48, 62, 10, R),
         rect_fill(40, 92, 48, 14, 8, R_S),
         light_line(46, 50, 80, 50, R_L, sw=4),
         rect(40, 44, 48, 62, 10, "none"),
         rect_fill(48, 52, 32, 46, 6, A_L),
         rect(48, 52, 32, 46, 6, "none"),
         spark(64, 74, 7, fill=A),
         rect_fill(36, 106, 56, 10, 5, NEUTRAL_DARK),
         rect(36, 106, 56, 10, 5, "none")]
    return "".join(p)

# ---------------------------------------------------------------- 39 candle
def candle():
    p = [spark(64, 20, 10, fill=A),
         rect_fill(48, 36, 32, 70, 8, WHITE),
         rect_fill(48, 92, 32, 14, 6, NEUTRAL_MID),
         line(54, 42, 54, 88, NEUTRAL_MID, sw=4),
         rect(48, 36, 32, 70, 8, "none"),
         ell(64, 112, 34, 7, NEUTRAL_MID)]
    return "".join(p)

# ---------------------------------------------------------------- 40 match
def match():
    p = [double_path("M 34 98 L 82 50", O, w=10, ow=20),
         circ(90, 38, 13, R),
         circ_fill(90, 38, 4, OUTLINE),
         spark(96, 20, 9, fill=A)]
    return "".join(p)

# ---------------------------------------------------------------- 41 lighter
def lighter():
    d = "M 72 8 Q 80 18 72 26 Q 64 18 72 8 Z"
    p = [rect_fill(40, 30, 48, 78, 10, R),
         rect_fill(40, 92, 48, 16, 8, R_S),
         light_line(48, 36, 80, 36, R_L, sw=5),
         rect(40, 30, 48, 78, 10, "none"),
         rect_fill(48, 16, 32, 16, 4, NEUTRAL_MID),
         rect(48, 16, 32, 16, 4, "none"),
         circ_fill(56, 24, 4, NEUTRAL_DARK),
         path(d, A, sw=4),
         spark(108, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 42 rope
def rope():
    p = [ell(64, 46, 36, 12, O),
         ell(64, 64, 36, 12, O),
         ell(64, 82, 36, 12, O),
         ell(64, 46, 24, 7, "none", sw=4),
         ell(64, 64, 24, 7, "none", sw=4),
         ell(64, 82, 24, 7, "none", sw=4),
         double_path("M 88 82 L 104 96 L 96 112", O, w=8, ow=18),
         spark(110, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 43 chain
def chain():
    p = [ell(40, 36, 22, 12, NEUTRAL_MID),
         ell(40, 36, 14, 6, "none", sw=4),
         ell(64, 64, 12, 22, NEUTRAL_MID),
         ell(64, 64, 6, 14, "none", sw=4),
         ell(88, 92, 22, 12, NEUTRAL_MID),
         ell(88, 92, 14, 6, "none", sw=4),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 44 oil-can
def oil_can():
    p = [double_path("M 28 66 Q 12 66 12 82 Q 12 98 28 98", NEUTRAL_DARK, w=8, ow=18),
         rect_fill(28, 58, 58, 50, 12, R),
         rect_fill(28, 92, 58, 16, 8, R_S),
         light_line(36, 64, 78, 64, R_L, sw=5),
         rect(28, 58, 58, 50, 12, "none"),
         double_path("M 86 66 L 110 40", NEUTRAL_MID, w=10, ow=20),
         rect_fill(52, 48, 16, 10, 4, NEUTRAL_MID),
         rect(52, 48, 16, 10, 4, "none"),
         path("M 112 24 Q 118 32 112 38 Q 106 32 112 24 Z", A, sw=4),
         spark(64, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 45 funnel
def funnel():
    d = "M 22 28 L 106 28 L 72 74 L 56 74 Z"
    p = [rect_fill(18, 20, 92, 12, 6, NEUTRAL_MID),
         rect(18, 20, 92, 12, 6, "none"),
         path_fill(d, O),
         path_fill("M 56 62 L 72 62 L 72 74 L 56 74 Z", O_S),
         light_line(32, 36, 96, 36, O_L, sw=5),
         path(d, "none"),
         rect_fill(56, 74, 16, 34, 4, NEUTRAL_MID),
         rect_fill(56, 96, 16, 12, 4, NEUTRAL_DARK),
         rect(56, 74, 16, 34, 4, "none"),
         spark(16, 16, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 46 bucket
def bucket():
    d = "M 28 38 L 100 38 L 92 108 L 36 108 Z"
    p = [double_path("M 30 40 Q 64 10 98 40", NEUTRAL_DARK, w=8, ow=18),
         path_fill(d, B),
         path_fill("M 36 92 L 92 92 L 92 108 L 36 108 Z", B_S),
         path_fill("M 32 52 L 96 52 L 94 62 L 34 62 Z", C_L),
         light_line(36, 46, 92, 46, B_L, sw=5),
         path(d, "none"),
         rect_fill(24, 32, 80, 12, 6, NEUTRAL_MID),
         rect(24, 32, 80, 12, 6, "none"),
         spark(112, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 47 dustpan
def dustpan():
    d = "M 34 66 L 94 66 L 104 108 L 24 108 Z"
    p = [rect_fill(56, 12, 16, 54, 8, B),
         rect(56, 12, 16, 54, 8, "none"),
         line(64, 20, 64, 58, OUTLINE),
         path_fill(d, NEUTRAL_MID),
         path_fill("M 24 96 L 104 96 L 104 108 L 24 108 Z", NEUTRAL_DARK),
         light_line(42, 72, 86, 72, NEUTRAL_LIGHT, sw=4),
         path(d, "none"),
         spark(108, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 48 mop
def mop():
    d = "M 36 78 L 92 78 L 84 112 L 44 112 Z"
    p = [rect_fill(58, 12, 12, 58, 6, O),
         rect(58, 12, 12, 58, 6, "none"),
         rect_fill(50, 66, 28, 12, 4, NEUTRAL_DARK),
         rect(50, 66, 28, 12, 4, "none"),
         path_fill(d, NEUTRAL_LIGHT),
         path_fill("M 44 102 L 84 102 L 84 112 L 44 112 Z", NEUTRAL_MID),
         path(d, "none"),
         line(48, 80, 44, 100, OUTLINE), line(60, 80, 58, 100, OUTLINE),
         line(70, 80, 72, 100, OUTLINE), line(82, 80, 84, 100, OUTLINE),
         spark(108, 20, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 49 sponge
def sponge():
    p = [rect_fill(20, 44, 88, 44, 14, A),
         rect_fill(20, 74, 88, 14, 7, A_S),
         light_line(28, 50, 100, 50, A_L, sw=5),
         rect(20, 44, 88, 44, 14, "none"),
         circ_fill(38, 62, 4, A_S), circ_fill(58, 70, 4, A_S),
         circ_fill(78, 60, 4, A_S), circ_fill(92, 72, 4, A_S),
         circ_fill(48, 76, 3, A_S),
         spark(108, 18, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 50 vacuum-cleaner
def vacuum_cleaner():
    p = [double_path("M 78 66 Q 104 66 104 88 V 100", NEUTRAL_DARK, w=10, ow=20),
         rect_fill(20, 52, 58, 52, 18, B),
         rect_fill(20, 86, 58, 18, 9, B_S),
         light_line(28, 58, 70, 58, B_L, sw=5),
         rect(20, 52, 58, 52, 18, "none"),
         rect_fill(88, 100, 24, 14, 6, NEUTRAL_MID),
         rect(88, 100, 24, 14, 6, "none"),
         circ(36, 106, 9, NEUTRAL_DARK),
         circ_fill(36, 106, 3, NEUTRAL_LIGHT),
         circ(64, 106, 9, NEUTRAL_DARK),
         circ_fill(64, 106, 3, NEUTRAL_LIGHT),
         spark(110, 18, 7)]
    return "".join(p)

TOOLS = [
    ("wrench", wrench), ("screwdriver", screwdriver), ("drill", drill),
    ("saw", saw), ("axe", axe), ("pliers", pliers),
    ("tape-measure", tape_measure), ("level-tool", level_tool),
    ("toolbox", toolbox), ("nail", nail), ("screw", screw), ("bolt", bolt),
    ("nut", nut), ("washer", washer), ("chainsaw", chainsaw),
    ("grinder", grinder), ("welder", welder), ("workbench", workbench),
    ("clamp", clamp), ("vise", vise), ("chisel", chisel),
    ("file-tool", file_tool), ("sandpaper", sandpaper),
    ("paint-roller", paint_roller), ("ladder", ladder),
    ("wheelbarrow", wheelbarrow), ("shovel", shovel), ("rake", rake),
    ("hoe", hoe), ("trowel", trowel), ("jackhammer", jackhammer),
    ("crane", crane), ("forklift", forklift), ("gear", gear),
    ("spring", spring), ("magnet", magnet), ("flashlight", flashlight),
    ("lantern", lantern), ("candle", candle), ("match", match),
    ("lighter", lighter), ("rope", rope), ("chain", chain),
    ("oil-can", oil_can), ("funnel", funnel), ("bucket", bucket),
    ("dustpan", dustpan), ("mop", mop), ("sponge", sponge),
    ("vacuum-cleaner", vacuum_cleaner),
]

def save(name, inner):
    p = os.path.join(SVG_DIR, name + ".svg")
    if os.path.exists(p):
        print(f"SKIP {name}: ja existe, nao sobrescrito")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

if __name__ == "__main__":
    n = 0
    for name, fn in TOOLS:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(TOOLS)} SVGs gravados em {SVG_DIR}")
