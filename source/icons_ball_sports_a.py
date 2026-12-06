#!/usr/bin/env python3
"""ICONOTECA — 25 ícones-fonte de ESPORTES DE BOLA, parte A (Expansão 2).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
beach-ball já existia (trabalhador anterior) e foi validado: não é
redesenhado nem sobrescrito — só lido para a folha de contato.
"""
import math, os, re, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        alt = os.path.join(OUT, name + "-ballsports.svg")
        with open(alt, "w", encoding="utf-8") as f:
            f.write(svg_wrap(inner, name))
        print(f"AVISO {name}: já existia — gravado como {name}-ballsports.svg")
        return alt
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return p

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def ball(cx, cy, r, base, shadow, light):
    """Bola: base, sombra (calota inferior), luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def ellipse_path(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    d = (f"M {cx - rx} {cy} A {rx} {ry} 0 1 0 {cx + rx} {cy} "
         f"A {rx} {ry} 0 1 0 {cx - rx} {cy} Z")
    return path(d, fill, sw=sw, stroke=stroke)

def ellipse_fill(cx, cy, rx, ry, fill):
    d = (f"M {cx - rx} {cy} A {rx} {ry} 0 1 0 {cx + rx} {cy} "
         f"A {rx} {ry} 0 1 0 {cx - rx} {cy} Z")
    return path_fill(d, fill)

# ------------------------------------------------------------- 1 beach-ball
def beach_ball():
    p = os.path.join(OUT, "beach-ball.svg")
    s = open(p, encoding="utf-8").read()
    return s.split("</title>", 1)[1].rsplit("</svg>", 1)[0]

# ---------------------------------------------------------- 2 medicine-ball
def medicine_ball():
    p = []
    p += ball(64, 64, 50, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(path("M 22 52 Q 64 74 106 52", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 22 80 Q 64 100 106 80", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 48 26 Q 64 14 80 26", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(64, 64, 6, WHITE))
    p.append(circ(64, 64, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------- 3 exercise-ball
def exercise_ball():
    o, os_, ol = FAM["roxo"]
    p = []
    p += ball(64, 64, 50, o, os_, ol)
    p.append(path("M 64 14 Q 44 64 64 114", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 14 Q 84 64 64 114", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(88, 40, 5, WHITE))
    p.append(circ(88, 40, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------------- 4 yoga-ball
def yoga_ball():
    o, os_, ol = FAM["verde"]
    p = []
    p += ball(64, 64, 50, o, os_, ol)
    p.append(path("M 14 64 Q 39 52 64 64 Q 89 76 114 64", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 14 Q 84 64 64 114", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(40, 44, 4, WHITE))
    p.append(circ(40, 44, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------------- 5 football
def football():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(ellipse_fill(64, 64, 52, 34, o))
    p.append(path_fill("M 12 64 A 52 34 0 0 0 116 64 Z", os_))
    p.append(light_line(30, 44, 46, 34, ol, sw=8))
    p.append(ellipse_path(64, 64, 52, 34, "none"))
    # faixas brancas perto das pontas
    p.append(line(30, 44, 30, 84, WHITE, sw=5))
    p.append(line(98, 44, 98, 84, WHITE, sw=5))
    # cadarço
    p.append(line(48, 64, 80, 64, WHITE, sw=5))
    for x in (54, 61, 68, 75):
        p.append(line(x, 57, x, 71, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------------- 6 handball
def handball():
    o, os_, ol = FAM["vermelho"]
    p = []
    p += ball(64, 64, 50, o, os_, ol)
    p.append(path("M 14 44 Q 64 64 114 44", "none", sw=4, stroke=WHITE))
    p.append(path("M 14 84 Q 64 64 114 84", "none", sw=4, stroke=WHITE))
    p.append(path("M 64 14 Q 44 64 64 114", "none", sw=4, stroke=WHITE))
    p.append(sp())
    return "".join(p)

# --------------------------------------------------------- 7 water-polo-ball
def water_polo_ball():
    o, os_, ol = FAM["amarelo"]
    g = FAM["azul"][1]
    p = []
    p += ball(64, 64, 50, o, os_, ol)
    for d in ("M 30 44 Q 44 36 58 44", "M 70 40 Q 84 32 98 40",
              "M 26 72 Q 40 64 54 72", "M 66 78 Q 80 70 94 78",
              "M 44 96 Q 58 88 72 96", "M 40 58 Q 54 50 68 58"):
        p.append(path(d, "none", sw=4, stroke=g))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------------------ 8 squash
def squash():
    p = []
    p.append(circ_fill(64, 64, 34, OUTLINE))
    p.append(light_line(44, 48, 54, 38, WHITE, sw=8))
    p.append(circ(64, 64, 34, "none"))
    p.append(circ_fill(82, 82, 6, FAM["amarelo"][0]))
    p.append(circ(82, 82, 6, "none", sw=4))
    p.append(double_path("M 16 44 Q 30 20 54 14", FAM["amarelo"][0], w=10))
    p.append(double_path("M 74 114 Q 100 110 114 86", FAM["amarelo"][0], w=10))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------- 9 football-field
def football_field():
    o, os_, ol = FAM["verde"]
    p = []
    p.append(rect_fill(10, 26, 108, 76, 8, o))
    p.append(rect_fill(10, 82, 108, 20, 8, os_))
    p.append(rect(10, 26, 108, 76, 8, "none"))
    # end zones
    p.append(rect_fill(14, 30, 12, 68, 4, FAM["laranja"][0]))
    p.append(rect_fill(102, 30, 12, 68, 4, FAM["laranja"][0]))
    # linhas de jarda
    for x in (32, 44, 58, 76, 88, 100):
        p.append(line(x, 32, x, 96, WHITE, sw=4))
    p.append(line(64, 32, 64, 96, WHITE, sw=4))
    p.append(circ(64, 64, 10, "none", sw=4, stroke=WHITE))
    p.append(rect(14, 30, 100, 68, 4, "none", sw=4, stroke=WHITE))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------- 10 football-goal
def football_goal():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(12, 102, 104, 14, 6, g))
    p.append(rect(12, 102, 104, 14, 6, "none", sw=4))
    # rede atrás do gol
    for x in (44, 64, 84):
        p.append(line(x, 68, x, 100, NEUTRAL_MID, sw=4))
    p.append(line(34, 80, 94, 80, NEUTRAL_MID, sw=4))
    p.append(line(34, 92, 94, 92, NEUTRAL_MID, sw=4))
    # poste, travessão e hastes
    p.append(double_line(64, 116, 64, 64, FAM["amarelo"][0], w=12))
    p.append(double_line(30, 64, 98, 64, FAM["amarelo"][0], w=12))
    p.append(double_line(30, 64, 30, 16, FAM["amarelo"][0], w=12))
    p.append(double_line(98, 64, 98, 16, FAM["amarelo"][0], w=12))
    p.append(sp(14, 14, 7))
    return "".join(p)

# -------------------------------------------------------- 11 basketball-hoop
def basketball_hoop():
    p = []
    p.append(rect(24, 12, 80, 56, 6, WHITE))
    p.append(rect(48, 34, 32, 22, 2, "none", sw=4, stroke=FAM["laranja"][0]))
    # aro
    p.append(path_fill("M 38 72 A 26 8 0 1 0 90 72 A 26 8 0 1 0 38 72 Z",
                       FAM["laranja"][0]))
    p.append(path("M 38 72 A 26 8 0 1 0 90 72 A 26 8 0 1 0 38 72 Z",
                  "none"))
    # rede
    for x1, x2 in ((44, 56), (52, 60), (64, 64), (76, 68), (84, 72)):
        p.append(line(x1, 74, x2, 102, OUTLINE, sw=4))
    p.append(line(50, 92, 78, 92, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------- 12 basketball-court
def basketball_court():
    p = []
    p.append(rect_fill(10, 22, 108, 84, 8, FAM["laranja"][2]))
    p.append(rect_fill(10, 82, 108, 24, 8, FAM["laranja"][0]))
    p.append(rect(10, 22, 108, 84, 8, "none"))
    p.append(rect(16, 28, 96, 72, 4, "none", sw=4, stroke=WHITE))
    p.append(line(64, 28, 64, 100, WHITE, sw=4))
    p.append(circ(64, 64, 10, "none", sw=4, stroke=WHITE))
    p.append(path("M 24 34 Q 52 64 24 94", "none", sw=4, stroke=WHITE))
    p.append(path("M 104 34 Q 76 64 104 94", "none", sw=4, stroke=WHITE))
    p.append(rect(16, 50, 14, 28, 2, "none", sw=4, stroke=WHITE))
    p.append(rect(98, 50, 14, 28, 2, "none", sw=4, stroke=WHITE))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ----------------------------------------------------------- 13 tennis-court
def tennis_court():
    g, gs, gl = FAM["verde"]
    b = FAM["azul"][0]
    p = []
    p.append(rect_fill(16, 10, 96, 108, 8, g))
    p.append(rect_fill(16, 92, 96, 26, 8, gs))
    p.append(rect(16, 10, 96, 108, 8, "none"))
    p.append(rect_fill(24, 18, 80, 92, 4, b))
    p.append(rect(24, 18, 80, 92, 4, "none", sw=4, stroke=WHITE))
    p.append(line(24, 48, 104, 48, WHITE, sw=4))
    p.append(line(24, 88, 104, 88, WHITE, sw=4))
    p.append(line(64, 48, 64, 88, WHITE, sw=4))
    # rede (faixa branca com contorno escuro)
    p.append(line(20, 64, 108, 64, OUTLINE, sw=10))
    p.append(line(20, 64, 108, 64, WHITE, sw=6))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------- 14 tennis-net
def tennis_net():
    g = FAM["verde"][0]
    p = []
    p.append(rect_fill(12, 100, 104, 12, 6, g))
    p.append(rect(12, 100, 104, 12, 6, "none", sw=4))
    # postes
    p.append(rect(14, 40, 8, 62, 3, OUTLINE))
    p.append(rect(106, 40, 8, 62, 3, OUTLINE))
    # malha
    p.append(rect(22, 46, 84, 38, 2, WHITE))
    for x in (34, 46, 58, 70, 82, 94):
        p.append(line(x, 48, x, 82, NEUTRAL_MID, sw=4))
    for y in (58, 70):
        p.append(line(24, y, 104, y, NEUTRAL_MID, sw=4))
    # fita superior
    p.append(rect(20, 42, 88, 10, 3, WHITE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# --------------------------------------------------------- 15 handball-court
def handball_court():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(10, 26, 108, 76, 8, b))
    p.append(rect_fill(10, 82, 108, 20, 8, bs))
    p.append(rect(10, 26, 108, 76, 8, "none"))
    p.append(rect(16, 32, 96, 64, 4, "none", sw=4, stroke=WHITE))
    p.append(line(64, 32, 64, 96, WHITE, sw=4))
    p.append(circ(64, 64, 9, "none", sw=4, stroke=WHITE))
    p.append(path("M 28 40 Q 48 64 28 88", "none", sw=4, stroke=WHITE))
    p.append(path("M 100 40 Q 80 64 100 88", "none", sw=4, stroke=WHITE))
    p.append(rect(12, 56, 6, 16, 2, FAM["laranja"][0], sw=4))
    p.append(rect(110, 56, 6, 16, 2, FAM["laranja"][0], sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------ 16 goalkeeper
def goalkeeper():
    g, gs, gl = FAM["verde"]
    p = []
    # braços levantados
    p.append(double_line(40, 58, 22, 32, g, w=12))
    p.append(double_line(88, 58, 106, 32, g, w=12))
    # luvas
    p.append(circ(20, 26, 10, WHITE))
    p.append(circ(108, 26, 10, WHITE))
    # cabeça
    p.append(circ_fill(64, 32, 14, NEUTRAL_LIGHT))
    p.append(light_line(56, 24, 60, 20, WHITE, sw=6))
    p.append(circ(64, 32, 14, "none"))
    p.append(circ_fill(58, 30, 3, OUTLINE))
    p.append(circ_fill(70, 30, 3, OUTLINE))
    # camisa
    p.append(path("M 36 54 Q 64 44 92 54 L 96 80 L 88 80 L 88 108 L 40 108 "
                  "L 40 80 L 32 80 Z", g))
    p.append(line(44, 86, 84, 86, WHITE, sw=4))
    p.append(line(44, 96, 84, 96, WHITE, sw=4))
    p.append(sp(110, 60, 7))
    return "".join(p)

# ----------------------------------------------------- 17 goalkeeper-gloves
def _glove(x0):
    """Luva vertical: corpo branco, punho azul, dedos e polegar."""
    p = []
    p.append(rect(x0, 26, 28, 56, 12, WHITE))
    p.append(rect(x0, 66, 28, 16, 4, FAM["azul"][0], sw=4))
    for x in (x0 + 9, x0 + 19):
        p.append(line(x, 32, x, 46, OUTLINE, sw=4))
    p.append(line(x0 + 4, 70, x0 + 24, 70, WHITE, sw=4))
    return p

def goalkeeper_gloves():
    p = []
    p += _glove(22)
    p += _glove(78)
    # polegares
    p.append(circ_fill(20, 52, 7, WHITE))
    p.append(circ(20, 52, 7, "none", sw=4))
    p.append(circ_fill(108, 52, 7, WHITE))
    p.append(circ(108, 52, 7, "none", sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------ 18 soccer-cleat
def soccer_cleat():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path("M 16 88 L 16 64 Q 16 54 26 54 L 54 54 Q 62 44 76 44 "
                  "L 98 44 Q 112 44 114 58 L 114 88 Z", b))
    p.append(path_fill("M 16 88 L 16 70 Q 40 78 70 76 L 114 70 L 114 88 Z", bs))
    p.append(light_line(26, 62, 40, 52, bl, sw=7))
    p.append(path("M 16 88 L 16 64 Q 16 54 26 54 L 54 54 Q 62 44 76 44 "
                  "L 98 44 Q 112 44 114 58 L 114 88 Z", "none"))
    # cadarços
    for x1, x2 in ((58, 66), (68, 76), (78, 86)):
        p.append(line(x1, 50, x2, 58, WHITE, sw=4))
    # solado + travas
    p.append(rect(14, 88, 102, 8, 4, WHITE, sw=4))
    for x in (24, 48, 72, 96):
        p.append(polygon(f"{x},96 {x + 8},96 {x + 4},106", OUTLINE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ----------------------------------------------------------- 19 soccer-jersey
def soccer_jersey():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path("M 34 34 L 16 50 L 30 66 L 38 58 L 38 110 L 90 110 "
                  "L 90 58 L 98 66 L 112 50 L 94 34 Q 82 26 64 26 "
                  "Q 46 26 34 34 Z", b))
    p.append(path_fill("M 38 96 L 90 96 L 90 110 L 38 110 Z", bs))
    p.append(light_line(28, 44, 40, 34, bl, sw=7))
    p.append(path("M 34 34 L 16 50 L 30 66 L 38 58 L 38 110 L 90 110 "
                  "L 90 58 L 98 66 L 112 50 L 94 34 Q 82 26 64 26 "
                  "Q 46 26 34 34 Z", "none"))
    p.append(path("M 52 28 Q 64 40 76 28", "none", sw=4, stroke=WHITE))
    p.append(line(40, 76, 88, 76, WHITE, sw=4))
    p.append(line(40, 86, 88, 86, WHITE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------- 20 basketball-jersey
def basketball_jersey():
    o, os_, ol = FAM["vermelho"]
    p = []
    p.append(path("M 46 16 L 82 16 L 88 30 L 106 36 L 106 110 L 22 110 "
                  "L 22 36 L 40 30 Z", o))
    p.append(path_fill("M 22 96 L 106 96 L 106 110 L 22 110 Z", os_))
    p.append(light_line(30, 46, 40, 36, ol, sw=7))
    p.append(path("M 46 16 L 82 16 L 88 30 L 106 36 L 106 110 L 22 110 "
                  "L 22 36 L 40 30 Z", "none"))
    p.append(path("M 52 18 Q 64 32 76 18", "none", sw=4, stroke=WHITE))
    p.append(line(26, 72, 102, 72, WHITE, sw=4))
    p.append(line(26, 84, 102, 84, WHITE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------- 21 tennis-shoes
def _shoe(x0, y0, accent):
    p = []
    p.append(path(f"M {x0} {y0 + 26} L {x0} {y0 + 12} Q {x0} {y0 + 2} "
                  f"{x0 + 10} {y0 + 2} L {x0 + 32} {y0 + 2} "
                  f"Q {x0 + 40} {y0 - 6} {x0 + 52} {y0 - 6} "
                  f"L {x0 + 70} {y0 - 6} Q {x0 + 82} {y0 - 6} "
                  f"{x0 + 84} {y0 + 6} L {x0 + 84} {y0 + 26} Z", WHITE))
    p.append(path_fill(f"M {x0} {y0 + 18} L {x0 + 84} {y0 + 18} "
                       f"L {x0 + 84} {y0 + 26} L {x0} {y0 + 26} Z", accent))
    p.append(path(f"M {x0} {y0 + 26} L {x0} {y0 + 12} Q {x0} {y0 + 2} "
                  f"{x0 + 10} {y0 + 2} L {x0 + 32} {y0 + 2} "
                  f"Q {x0 + 40} {y0 - 6} {x0 + 52} {y0 - 6} "
                  f"L {x0 + 70} {y0 - 6} Q {x0 + 82} {y0 - 6} "
                  f"{x0 + 84} {y0 + 6} L {x0 + 84} {y0 + 26} Z", "none"))
    for dx in (40, 50, 60):
        p.append(line(x0 + dx, y0, x0 + dx + 6, y0 + 8, OUTLINE, sw=4))
    p.append(rect(x0 - 2, y0 + 26, 88, 8, 4, accent, sw=4))
    return p

def tennis_shoes():
    p = []
    p += _shoe(10, 44, FAM["ciano"][0])
    p += _shoe(34, 74, FAM["azul"][0])
    p.append(sp(110, 14, 7))
    return "".join(p)

# -------------------------------------------------------------- 22 badminton
def badminton():
    p = []
    # saia de penas
    p.append(path("M 46 86 L 34 36 Q 64 24 94 36 L 82 86 Z", WHITE))
    p.append(path("M 36 44 Q 64 34 92 44", "none", sw=4, stroke=OUTLINE))
    for x1, y1, x2, y2 in ((48, 42, 52, 82), (64, 34, 64, 84),
                           (80, 42, 76, 82)):
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    p.append(path("M 46 86 L 34 36 Q 64 24 94 36 L 82 86 Z", "none"))
    # rolha
    p.append(path("M 46 86 L 82 86 L 78 104 Q 64 110 50 104 Z",
                  FAM["amarelo"][0]))
    p.append(line(48, 94, 80, 94, OUTLINE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------- 23 badminton-racket
def badminton_racket():
    cx, cy, rx, ry = 64, 42, 30, 32
    p = []
    p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#FFFFFF" '
             'stroke="#1B2433" stroke-width="6" stroke-linecap="round" '
             'stroke-linejoin="round"/>')
    for x in (44, 52, 60, 68, 76, 84):
        dx = x - cx
        h = ry * math.sqrt(max(0, 1 - (dx / rx) ** 2))
        p.append(line(x, round(cy - h + 2), x, round(cy + h - 2),
                      NEUTRAL_MID, sw=4))
    for y in (22, 30, 38, 46, 54, 62):
        dy = y - cy
        w = rx * math.sqrt(max(0, 1 - (dy / ry) ** 2))
        p.append(line(round(cx - w + 2), y, round(cx + w - 2), y,
                      NEUTRAL_MID, sw=4))
    # garganta + cabo
    p.append(line(52, 72, 64, 88, OUTLINE, sw=4))
    p.append(line(76, 72, 64, 88, OUTLINE, sw=4))
    p.append(double_line(64, 88, 64, 114, FAM["azul"][0], w=12))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ----------------------------------------------------------- 24 squash-racket
def squash_racket():
    p = []
    p.append(path("M 64 78 Q 34 66 34 42 Q 34 14 64 14 Q 94 14 94 42 "
                  "Q 94 66 64 78 Z", WHITE))
    for x, y1, y2 in ((44, 26, 62), (54, 18, 70), (64, 16, 74),
                      (74, 18, 70), (84, 26, 62)):
        p.append(line(x, y1, x, y2, NEUTRAL_MID, sw=4))
    for y, x1, x2 in ((26, 46, 82), (38, 38, 90), (50, 38, 90), (62, 46, 82)):
        p.append(line(x1, y, x2, y, NEUTRAL_MID, sw=4))
    p.append(double_line(64, 78, 64, 114, FAM["vermelho"][0], w=12))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------- 25 water-polo
def water_polo():
    b, bs, bl = FAM["azul"]
    p = []
    # touca
    p.append(path("M 28 92 Q 28 28 64 28 Q 100 28 100 92 Z", b))
    p.append(path_fill("M 30 74 Q 64 88 98 74 L 98 92 L 30 92 Z", bs))
    p.append(light_line(40, 46, 52, 36, bl, sw=7))
    p.append(path("M 28 92 Q 28 28 64 28 Q 100 28 100 92 Z", "none"))
    p.append(path("M 30 60 Q 64 46 98 60", "none", sw=4, stroke=WHITE))
    p.append(circ_fill(64, 34, 4, WHITE))
    # protetores de orelha
    p.append(circ(26, 90, 9, WHITE))
    p.append(circ(102, 90, 9, WHITE))
    # tira do queixo
    p.append(path("M 26 96 Q 64 114 102 96", "none", sw=4, stroke=OUTLINE))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ------------------------------------------------------------------ registro
ICONS = {
    "beach-ball": beach_ball,
    "medicine-ball": medicine_ball,
    "exercise-ball": exercise_ball,
    "yoga-ball": yoga_ball,
    "football": football,
    "football-field": football_field,
    "football-goal": football_goal,
    "goalkeeper": goalkeeper,
    "goalkeeper-gloves": goalkeeper_gloves,
    "soccer-cleat": soccer_cleat,
    "soccer-jersey": soccer_jersey,
    "basketball-hoop": basketball_hoop,
    "basketball-court": basketball_court,
    "basketball-jersey": basketball_jersey,
    "tennis-court": tennis_court,
    "tennis-net": tennis_net,
    "tennis-shoes": tennis_shoes,
    "badminton": badminton,
    "badminton-racket": badminton_racket,
    "squash": squash,
    "squash-racket": squash_racket,
    "handball": handball,
    "handball-court": handball_court,
    "water-polo": water_polo,
    "water-polo-ball": water_polo_ball,
}

if __name__ == "__main__":
    for name, fn in ICONS.items():
        if name == "beach-ball":
            print("beach-ball: já existia, validado e mantido (não sobrescrito)")
            continue
        save(name, fn())
