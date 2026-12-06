#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de RELIGIÃO E ESPIRITUALIDADE (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Símbolos desenhados com respeito e nas proporções corretas
(cruz latina, estrela de Davi, crescente, torii, lótus, yin-yang...).
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("PULAR (já existe):", name)
        return
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def flame(cx, cy, s, fill="#FFC53D", sw=4):
    """Chama de vela (lágrima). s = metade da altura."""
    d = (f"M {cx} {cy-s} "
         f"C {cx+s*0.75} {cy-s*0.1} {cx+s*0.55} {cy+s*0.55} {cx} {cy+s} "
         f"C {cx-s*0.55} {cy+s*0.55} {cx-s*0.75} {cy-s*0.1} {cx} {cy-s} Z")
    return path(d, fill, sw=sw)

def beads_ellipse(cx, cy, rx, ry, n, r, fill, sw=4):
    """n contas ao longo de uma elipse."""
    out = []
    for i in range(n):
        a = math.radians(i * 360.0 / n - 90)
        x = round(cx + rx * math.cos(a), 1)
        y = round(cy + ry * math.sin(a), 1)
        out.append(circ(x, y, r, fill, sw=sw))
    return out

def person_base(fam, skin=NEUTRAL_LIGHT):
    """Pessoa padrão: ombros em cúpula + cabeça círculo (sem cabelo/olhos)."""
    shirt, shirt_s, shirt_l = fam
    p = []
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", shirt))
    p.append(rect_fill(30, 100, 68, 12, 6, shirt_s))
    p.append(light_line(34, 82, 50, 82, shirt_l, sw=6))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    p.append(circ_fill(64, 46, 23, skin))
    p.append(shadow_cap_circle(64, 46, 23, 54, NEUTRAL_DARK))
    p.append(light_line(48, 32, 58, 26, WHITE, sw=6))
    p.append(circ(64, 46, 23, "none"))
    return p

def face():
    p = []
    p.append(circ_fill(56, 44, 3, OUTLINE))
    p.append(circ_fill(72, 44, 3, OUTLINE))
    p.append(path("M 57 55 Q 64 61 71 55", "none", sw=4, stroke=OUTLINE))
    return p

# ---------------------------------------------------------------- 1 cross
def cross():
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 53 12 H 75 V 38 H 106 V 60 H 75 V 116 H 53 V 60 "
         "H 22 V 38 H 53 Z")
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 53 92 H 75 V 116 H 53 Z", a_s))
    p.append(light_line(60, 20, 60, 32, a_l, sw=6))
    p.append(path(d, "none"))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 2 crucifix
def crucifix():
    o, o_s, o_l = FAM["laranja"]
    d = ("M 55 16 H 73 V 42 H 104 V 58 H 73 V 114 H 55 V 58 "
         "H 24 V 42 H 55 Z")
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 55 96 H 73 V 114 H 55 Z", o_s))
    p.append(light_line(61, 24, 61, 36, o_l, sw=5))
    p.append(path(d, "none"))
    # corpo: cabeça + braços sobre a travessa + tronco
    p.append(circ_fill(64, 34, 7, NEUTRAL_LIGHT))
    p.append(circ(64, 34, 7, "none", sw=4))
    p.append(line(58, 50, 70, 50, OUTLINE, sw=5))       # braços
    p.append(line(64, 42, 64, 78, OUTLINE, sw=5))       # tronco
    p.append(line(64, 78, 58, 96, OUTLINE, sw=5))       # pernas
    p.append(line(64, 78, 70, 96, OUTLINE, sw=5))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 3 church
def church():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(rect_fill(26, 58, 76, 58, 6, NEUTRAL_LIGHT))
    p.append(rect_fill(26, 100, 76, 16, 6, NEUTRAL_MID))
    p.append(light_line(34, 66, 48, 66, WHITE, sw=6))
    p.append(rect(26, 58, 76, 58, 6, "none"))
    d = "M 64 16 L 114 58 H 14 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 34 44 L 94 44 L 114 58 H 14 Z", v_s))
    p.append(light_line(48, 30, 58, 40, v_l, sw=6))
    p.append(path(d, "none"))
    # cruz no ápice
    p.append(line(64, 8, 64, 20, "#FFC53D", sw=5))
    p.append(line(58, 13, 70, 13, "#FFC53D", sw=5))
    # porta em arco + janela redonda
    p.append(path("M 56 116 V 94 A 8 8 0 0 1 72 94 V 116 Z", FAM["laranja"][0]))
    p.append(circ(64, 74, 8, "#5B7CFA"))
    p.append(spark(106, 84, 7))
    return "".join(p)

# ---------------------------------------------------------------- 4 cathedral
def cathedral():
    b, b_s, b_l = FAM["azul"]
    p = []
    # torres laterais + flechas
    for x0 in (20, 88):
        p.append(rect_fill(x0, 46, 20, 70, 4, NEUTRAL_LIGHT))
        p.append(rect(x0, 46, 20, 70, 4, "none"))
        d = f"M {x0+10} 10 L {x0+22} 46 H {x0-2} Z"
        p.append(path_fill(d, b))
        p.append(path(d, "none"))
        p.append(path(f"M {x0+6} 76 V 66 A 4 4 0 0 1 {x0+14} 66 V 76 Z",
                      "#5B7CFA", sw=4))
    # nave central + telhado
    p.append(rect_fill(40, 66, 48, 50, 4, NEUTRAL_LIGHT))
    p.append(rect(40, 66, 48, 50, 4, "none"))
    d = "M 64 34 L 90 66 H 38 Z"
    p.append(path_fill(d, FAM["vermelho"][0]))
    p.append(path(d, "none"))
    # rosácea + porta
    p.append(circ(64, 82, 10, FAM["roxo"][0]))
    p.append(circ_fill(64, 82, 4, FAM["roxo"][0]))
    p.append(path("M 58 116 V 98 A 6 6 0 0 1 70 98 V 116 Z", FAM["laranja"][0]))
    p.append(spark(112, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 chapel
def chapel():
    r, r_s, r_l = FAM["roxo"]
    p = []
    p.append(rect_fill(34, 62, 60, 54, 6, NEUTRAL_LIGHT))
    p.append(rect_fill(34, 102, 60, 14, 6, NEUTRAL_MID))
    p.append(light_line(42, 70, 54, 70, WHITE, sw=6))
    p.append(rect(34, 62, 60, 54, 6, "none"))
    d = "M 64 26 L 102 62 H 26 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 42 50 L 86 50 L 102 62 H 26 Z", r_s))
    p.append(light_line(50, 38, 58, 46, r_l, sw=5))
    p.append(path(d, "none"))
    p.append(line(64, 12, 64, 26, "#FFC53D", sw=5))
    p.append(line(58, 18, 70, 18, "#FFC53D", sw=5))
    p.append(path("M 58 116 V 96 A 6 6 0 0 1 70 96 V 116 Z", FAM["laranja"][0]))
    p.append(circ(64, 80, 7, "#FFC53D"))
    p.append(spark(108, 84, 7))
    return "".join(p)

# ---------------------------------------------------------------- 6 steeple
def steeple():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    d = "M 64 10 L 88 54 H 40 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 52 40 L 76 40 L 88 54 H 40 Z", v_s))
    p.append(light_line(54, 24, 60, 34, v_l, sw=5))
    p.append(path(d, "none"))
    p.append(rect_fill(46, 54, 36, 62, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(46, 102, 36, 14, 4, NEUTRAL_MID))
    p.append(rect(46, 54, 36, 62, 4, "none"))
    # relógio + janela em arco
    p.append(circ(64, 76, 12, WHITE))
    p.append(line(64, 76, 64, 67, OUTLINE, sw=4))
    p.append(line(64, 76, 71, 76, OUTLINE, sw=4))
    p.append(path("M 58 116 V 100 A 6 6 0 0 1 70 100 V 116 Z", "#5B7CFA", sw=4))
    p.append(spark(106, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 7 bell-tower
def bell_tower():
    v, v_s, v_l = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(42, 26, 44, 90, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(42, 102, 44, 14, 4, NEUTRAL_MID))
    p.append(rect(42, 26, 44, 90, 4, "none"))
    d = "M 64 8 L 90 26 H 38 Z"
    p.append(path_fill(d, v))
    p.append(path(d, "none"))
    # abertura em arco escura + sino dourado dentro
    p.append(path("M 56 66 V 48 A 8 8 0 0 1 72 48 V 66 Z", "#1B2433", sw=4))
    p.append(path("M 58 60 A 6 6 0 0 1 70 60 L 72 66 H 56 Z", a, sw=4))
    p.append(circ_fill(64, 69, 3, a_s))
    p.append(path("M 58 92 V 84 A 6 6 0 0 1 70 84 V 92 Z", "#5B7CFA", sw=4))
    p.append(spark(106, 40, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 altar-candle
def altar_candle():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    # mesa do altar
    p.append(rect_fill(18, 94, 92, 22, 6, v))
    p.append(rect_fill(18, 106, 92, 10, 6, v_s))
    p.append(light_line(26, 100, 44, 100, v_l, sw=6))
    p.append(rect(18, 94, 92, 22, 6, "none"))
    # vela + pavio + chama
    p.append(rect_fill(54, 36, 20, 58, 6, WHITE))
    p.append(light_line(60, 44, 60, 84, NEUTRAL_LIGHT, sw=5))
    p.append(rect(54, 36, 20, 58, 6, "none"))
    p.append(line(64, 36, 64, 30, OUTLINE, sw=4))
    p.append(flame(64, 20, 10))
    p.append(spark(106, 30, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 rosary
def rosary():
    r, r_s, r_l = FAM["roxo"]
    p = []
    p.append(circ(64, 50, 34, NEUTRAL_DARK, sw=4))
    p.extend(beads_ellipse(64, 50, 34, 34, 12, 5, r))
    p.append(circ(64, 88, 7, "#FFC53D"))
    p.append(line(64, 95, 64, 116, "#FFC53D", sw=6))
    p.append(line(55, 104, 73, 104, "#FFC53D", sw=6))
    p.append(spark(106, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 prayer-beads
def prayer_beads():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(ell(64, 56, 30, 38, "none", sw=4, stroke=NEUTRAL_DARK))
    p.extend(beads_ellipse(64, 56, 30, 38, 14, 5, o))
    p.append(circ(64, 96, 7, FAM["vermelho"][0]))
    # borla
    p.append(line(64, 103, 64, 116, "#FFC53D", sw=4))
    p.append(line(58, 104, 56, 116, "#FFC53D", sw=4))
    p.append(line(70, 104, 72, 116, "#FFC53D", sw=4))
    p.append(spark(106, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 bible
def bible():
    r, r_s, r_l = FAM["roxo"]
    p = []
    p.append(rect_fill(22, 26, 84, 70, 8, r))
    p.append(rect_fill(22, 84, 84, 12, 6, r_s))
    p.append(light_line(30, 34, 46, 34, r_l, sw=6))
    p.append(rect(22, 26, 84, 70, 8, "none"))
    p.append(rect(30, 34, 68, 54, 6, "none", sw=4, stroke="#FFC53D"))
    # cruz dourada na capa
    p.append(line(64, 46, 64, 76, "#FFC53D", sw=6))
    p.append(line(52, 58, 76, 58, "#FFC53D", sw=6))
    # páginas + fita marcadora
    p.append(rect_fill(26, 96, 76, 10, 4, WHITE))
    p.append(rect(26, 96, 76, 10, 4, "none", sw=4))
    p.append(rect_fill(74, 104, 8, 12, 3, FAM["vermelho"][0]))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 hymn-book
def hymn_book():
    g, g_s, g_l = FAM["verde"]
    p = []
    d_cover = ("M 14 40 Q 40 26 64 38 Q 88 26 114 40 V 100 "
               "Q 88 86 64 98 Q 40 86 14 100 Z")
    p.append(path_fill(d_cover, g))
    p.append(path(d_cover, "none"))
    d = ("M 16 44 Q 40 30 64 42 Q 88 30 112 44 V 96 "
         "Q 88 82 64 94 Q 40 82 16 96 Z")
    p.append(path_fill(d, WHITE))
    p.append(path(d, "none"))
    p.append(line(64, 42, 64, 94, OUTLINE, sw=4))
    # pautas + notas
    for y in (56, 66, 76):
        p.append(line(24, y, 56, y, "#BBCBFF", sw=4))
        p.append(line(72, y, 104, y, "#BBCBFF", sw=4))
    p.append(circ_fill(34, 56, 4, "#5B7CFA"))
    p.append(circ_fill(48, 66, 4, "#5B7CFA"))
    p.append(circ_fill(84, 56, 4, "#5B7CFA"))
    p.append(circ_fill(98, 66, 4, "#5B7CFA"))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 chalice
def chalice():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # hóstia flutuando sobre o cálice
    p.append(circ_fill(64, 18, 10, WHITE))
    p.append(circ(64, 18, 10, "none", sw=4))
    p.append(line(64, 12, 64, 24, a, sw=4))
    p.append(line(58, 18, 70, 18, a, sw=4))
    # taça
    d = "M 32 32 H 96 C 96 58 82 72 64 72 C 46 72 32 58 32 32 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 40 56 Q 64 70 88 56 L 88 62 Q 64 74 40 62 Z", a_s))
    p.append(light_line(40, 40, 52, 40, a_l, sw=6))
    p.append(path(d, "none"))
    # haste + base
    p.append(rect_fill(58, 72, 12, 24, 4, a))
    p.append(rect(58, 72, 12, 24, 4, "none", sw=4))
    p.append(path_fill("M 40 96 H 88 L 96 112 H 32 Z", a))
    p.append(path("M 40 96 H 88 L 96 112 H 32 Z", "none"))
    p.append(spark(110, 40, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 communion
def communion():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # hóstia grande com cruz
    p.append(circ_fill(64, 36, 18, WHITE))
    p.append(shadow_cap_circle(64, 36, 18, 44, NEUTRAL_MID))
    p.append(light_line(52, 26, 60, 20, WHITE, sw=5))
    p.append(circ(64, 36, 18, "none"))
    p.append(line(64, 26, 64, 46, a, sw=5))
    p.append(line(54, 36, 74, 36, a, sw=5))
    # cálice menor
    d = "M 40 62 H 88 C 88 82 78 92 64 92 C 50 92 40 82 40 62 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 46 80 Q 64 90 82 80 L 82 84 Q 64 92 46 84 Z", a_s))
    p.append(path(d, "none"))
    p.append(rect_fill(58, 92, 12, 12, 4, a))
    p.append(rect(58, 92, 12, 12, 4, "none", sw=4))
    p.append(path_fill("M 46 104 H 82 L 88 114 H 40 Z", a))
    p.append(path("M 46 104 H 82 L 88 114 H 40 Z", "none"))
    p.append(spark(106, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 host
def host():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 46, WHITE))
    p.append(shadow_cap_circle(64, 64, 46, 84, NEUTRAL_MID))
    p.append(light_line(36, 38, 52, 26, WHITE, sw=7))
    p.append(circ(64, 64, 46, "none"))
    p.append(circ(64, 64, 34, "none", sw=4, stroke=a))
    p.append(double_line(64, 44, 64, 84, a, w=8, ow=8))
    p.append(double_line(44, 64, 84, 64, a, w=8, ow=8))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 16 incense
def incense():
    b, b_s, b_l = FAM["azul"]
    p = []
    # suporte
    p.append(path_fill("M 44 100 H 84 L 78 114 H 50 Z", b))
    p.append(path("M 44 100 H 84 L 78 114 H 50 Z", "none"))
    # vareta diagonal
    p.append(double_line(58, 98, 84, 44, FAM["laranja"][0], w=6, ow=6))
    p.append(circ_fill(84, 44, 4, FAM["vermelho"][0]))
    # fumaça em espirais
    p.append(path("M 88 40 C 78 30 94 26 86 16", "none", sw=5, stroke=NEUTRAL_MID))
    p.append(path("M 92 34 C 86 26 96 22 92 14", "none", sw=4, stroke=NEUTRAL_MID))
    p.append(spark(110, 84, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 censer
def censer():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # argola + correntes
    p.append(circ(64, 14, 6, "none", sw=4))
    p.append(line(60, 20, 46, 56, OUTLINE, sw=4))
    p.append(line(64, 20, 64, 54, OUTLINE, sw=4))
    p.append(line(68, 20, 82, 56, OUTLINE, sw=4))
    # tampa em cúpula + botão
    p.append(path_fill("M 44 58 A 20 20 0 0 1 84 58 Z", FAM["laranja"][0]))
    p.append(path("M 44 58 A 20 20 0 0 1 84 58 Z", "none"))
    p.append(circ_fill(64, 34, 5, a))
    p.append(circ(64, 34, 5, "none", sw=4))
    # tigela
    d = "M 40 58 H 88 C 88 82 78 94 64 94 C 50 94 40 82 40 58 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 46 80 Q 64 90 82 80 L 82 84 Q 64 92 46 84 Z", a_s))
    p.append(light_line(48, 64, 58, 64, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(circ_fill(64, 99, 5, a))
    p.append(circ(64, 99, 5, "none", sw=4))
    # fumaça
    p.append(path("M 92 52 C 100 44 92 38 98 30", "none", sw=4, stroke=NEUTRAL_MID))
    p.append(spark(22, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 dove
def dove():
    g, g_s, g_l = FAM["verde"]
    p = []
    # cauda
    p.append(polygon("34,72 12,86 34,84", WHITE))
    # corpo
    p.append(ell_fill(60, 72, 34, 22, WHITE))
    p.append(ell_fill(60, 84, 32, 10, NEUTRAL_MID))
    p.append(ell(60, 72, 34, 22, "none"))
    # cabeça + bico + olho
    p.append(circ_fill(88, 48, 14, WHITE))
    p.append(light_line(80, 40, 88, 34, WHITE, sw=5))
    p.append(circ(88, 48, 14, "none"))
    p.append(polygon("100,46 112,50 100,54", FAM["laranja"][0]))
    p.append(circ_fill(90, 44, 3, OUTLINE))
    # asa
    p.append(path_fill("M 38 68 Q 62 50 82 66 Q 62 80 38 68 Z", "#BBCBFF"))
    p.append(path("M 38 68 Q 62 50 82 66 Q 62 80 38 68 Z", "none", sw=4))
    # ramo de oliveira no bico
    p.append(line(108, 50, 118, 36, g, sw=4))
    p.append(ell_fill(111, 41, 7, 4, g))
    p.append(ell_fill(110, 48, 7, 4, g_s))
    p.append(circ_fill(116, 32, 4, g_s))
    p.append(spark(24, 22, 8))
    return "".join(p)

# ---------------------------------------------------------------- 19 olive-branch
def olive_branch():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(double_path("M 24 108 Q 64 70 104 28", g, w=6, ow=6))
    # folhas (elipses ao longo do caule)
    for (x, y) in [(38, 94), (54, 80), (70, 64), (86, 48)]:
        p.append(ell_fill(x, y - 8, 11, 5, g))
        p.append(ell(x, y - 8, 11, 5, "none", sw=4))
    for (x, y) in [(50, 88), (66, 72), (82, 56)]:
        p.append(ell_fill(x, y + 8, 11, 5, g_s))
        p.append(ell(x, y + 8, 11, 5, "none", sw=4))
    # azeitonas
    p.append(circ_fill(46, 92, 6, g_s))
    p.append(circ(46, 92, 6, "none", sw=4))
    p.append(circ_fill(74, 62, 6, g_s))
    p.append(circ(74, 62, 6, "none", sw=4))
    p.append(circ_fill(96, 42, 6, g_s))
    p.append(circ(96, 42, 6, "none", sw=4))
    p.append(spark(112, 82, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 star-of-david
def star_of_david():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(polygon("64,12 110,92 18,92", b))
    p.append(polygon("64,116 18,36 110,36", b))
    p.append(light_line(44, 30, 56, 44, b_l, sw=6))
    p.append(spark(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 menorah
def menorah():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # braços curvos (3 de cada lado)
    for (x, y0) in [(22, 104), (36, 92), (50, 80)]:
        p.append(double_path(f"M 64 {y0} C {x+8} {y0} {x} 76 {x} 54", a, w=7, ow=7))
    for (x, y0) in [(106, 104), (92, 92), (78, 80)]:
        p.append(double_path(f"M 64 {y0} C {x-8} {y0} {x} 76 {x} 54", a, w=7, ow=7))
    # haste central + base
    p.append(rect_fill(58, 40, 12, 64, 5, a))
    p.append(rect(58, 40, 12, 64, 5, "none", sw=4))
    p.append(path_fill("M 44 104 H 84 L 94 116 H 34 Z", a))
    p.append(path("M 44 104 H 84 L 94 116 H 34 Z", "none"))
    # copos + chamas
    for x in (22, 36, 50, 64, 78, 92, 106):
        p.append(rect_fill(x - 6, 46, 12, 8, 3, a))
        p.append(rect(x - 6, 46, 12, 8, 3, "none", sw=4))
        p.append(flame(x, 36, 8))
    p.append(spark(114, 84, 6))
    return "".join(p)

# ---------------------------------------------------------------- 22 dreidel
def dreidel():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(rect_fill(59, 12, 10, 12, 4, "#FFC53D"))
    p.append(rect(59, 12, 10, 12, 4, "none", sw=4))
    d = "M 40 26 H 88 L 78 78 L 64 112 L 50 78 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 50 78 L 64 112 L 78 78 Z", b_s))
    p.append(light_line(48, 34, 60, 34, b_l, sw=5))
    p.append(path(d, "none"))
    p.append(circ_fill(64, 52, 8, "#FFC53D"))
    p.append(circ(64, 52, 8, "none", sw=4))
    # tracinhos de giro
    p.append(line(16, 58, 28, 58, OUTLINE, sw=4))
    p.append(line(16, 74, 28, 74, OUTLINE, sw=4))
    p.append(line(100, 58, 112, 58, OUTLINE, sw=4))
    p.append(line(100, 74, 112, 74, OUTLINE, sw=4))
    p.append(spark(112, 100, 6))
    return "".join(p)

# ---------------------------------------------------------------- 23 torah
def torah():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pergaminho
    p.append(rect_fill(40, 32, 48, 64, 4, NEUTRAL_LIGHT))
    p.append(rect(40, 32, 48, 64, 4, "none"))
    for y in (48, 60, 72, 84):
        p.append(line(48, y, 80, y, "#BBCBFF", sw=4))
    # rolos laterais + remates
    for x0 in (30, 86):
        p.append(rect_fill(x0, 26, 12, 76, 6, o))
        p.append(rect(x0, 26, 12, 76, 6, "none", sw=4))
        p.append(circ_fill(x0 + 6, 20, 7, "#FFC53D"))
        p.append(circ(x0 + 6, 20, 7, "none", sw=4))
        p.append(circ_fill(x0 + 6, 108, 7, "#FFC53D"))
        p.append(circ(x0 + 6, 108, 7, "none", sw=4))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 synagogue
def synagogue():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(rect_fill(28, 58, 72, 58, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(28, 102, 72, 14, 4, NEUTRAL_MID))
    p.append(rect(28, 58, 72, 58, 4, "none"))
    d = "M 64 28 L 104 58 H 24 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 40 46 L 88 46 L 104 58 H 24 Z", b_s))
    p.append(light_line(46, 38, 56, 46, b_l, sw=5))
    p.append(path(d, "none"))
    # estrela de Davi pequena no frontão
    p.append(polygon("64,32 72,46 56,46", "#FFC53D", sw=4))
    p.append(polygon("64,50 56,38 72,38", "#FFC53D", sw=4))
    # porta + janelas em arco
    p.append(path("M 56 116 V 96 A 8 8 0 0 1 72 96 V 116 Z", FAM["laranja"][0]))
    p.append(path("M 36 84 V 74 A 5 5 0 0 1 46 74 V 84 Z", b, sw=4))
    p.append(path("M 82 84 V 74 A 5 5 0 0 1 92 74 V 84 Z", b, sw=4))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 kippah
def kippah():
    b, b_s, b_l = FAM["azul"]
    p = []
    d = "M 20 84 A 44 44 0 0 1 108 84 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 28 74 A 44 44 0 0 0 100 74 L 100 84 H 28 Z", b_s))
    p.append(light_line(34, 54, 48, 42, b_l, sw=6))
    p.append(path(d, "none"))
    # costuras
    p.append(path("M 64 40 Q 50 58 48 84", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 40 Q 78 58 80 84", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 40, 64, 84, OUTLINE, sw=4))
    p.append(circ_fill(64, 40, 5, "#FFC53D"))
    p.append(circ(64, 40, 5, "none", sw=4))
    p.append(spark(108, 30, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 mosque
def mosque():
    g, g_s, g_l = FAM["verde"]
    p = []
    # minaretes
    for x0 in (16, 100):
        p.append(rect_fill(x0, 52, 12, 64, 4, g))
        p.append(rect(x0, 52, 12, 64, 4, "none", sw=4))
        p.append(path_fill(f"M {x0} 52 A 6 6 0 0 1 {x0+12} 52 Z", g))
        p.append(path(f"M {x0} 52 A 6 6 0 0 1 {x0+12} 52 Z", "none", sw=4))
        p.append(line(x0 + 6, 46, x0 + 6, 38, OUTLINE, sw=4))
        p.append(circ_fill(x0 + 6, 35, 3, "#FFC53D"))
    # corpo
    p.append(rect_fill(30, 68, 68, 48, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(30, 102, 68, 14, 4, NEUTRAL_MID))
    p.append(rect(30, 68, 68, 48, 4, "none"))
    # cúpula
    d = "M 42 68 C 42 44 52 34 64 34 C 76 34 86 44 86 68 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 42 68 C 42 58 46 50 52 44 L 76 44 C 82 50 86 58 86 68 Z", g_s))
    p.append(light_line(50, 46, 58, 40, g_l, sw=5))
    p.append(path(d, "none"))
    p.append(line(64, 34, 64, 24, OUTLINE, sw=4))
    p.append(circ_fill(64, 21, 4, "#FFC53D"))
    # porta + janelas
    p.append(path("M 56 116 V 92 A 8 8 0 0 1 72 92 V 116 Z", FAM["laranja"][0]))
    p.append(path("M 38 88 V 78 A 5 5 0 0 1 48 78 V 88 Z", "#5B7CFA", sw=4))
    p.append(path("M 80 88 V 78 A 5 5 0 0 1 90 78 V 88 Z", "#5B7CFA", sw=4))
    p.append(spark(112, 78, 6))
    return "".join(p)

# ---------------------------------------------------------------- 27 minaret
def minaret():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(50, 40, 28, 76, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(50, 102, 28, 14, 4, NEUTRAL_MID))
    p.append(rect(50, 40, 28, 76, 4, "none"))
    # balcão
    p.append(rect_fill(44, 44, 40, 10, 5, g))
    p.append(rect(44, 44, 40, 10, 5, "none", sw=4))
    # cúpula + remate
    p.append(path_fill("M 52 40 A 12 12 0 0 1 76 40 Z", g))
    p.append(path("M 52 40 A 12 12 0 0 1 76 40 Z", "none", sw=4))
    p.append(line(64, 28, 64, 16, OUTLINE, sw=4))
    p.append(circ_fill(64, 13, 4, "#FFC53D"))
    # janelas em arco
    p.append(path("M 59 74 V 64 A 5 5 0 0 1 69 64 V 74 Z", "#5B7CFA", sw=4))
    p.append(path("M 59 96 V 86 A 5 5 0 0 1 69 86 V 96 Z", "#5B7CFA", sw=4))
    p.append(spark(104, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 28 dome
def dome():
    r, r_s, r_l = FAM["roxo"]
    p = []
    # tambor
    p.append(rect_fill(40, 78, 48, 38, 4, NEUTRAL_LIGHT))
    p.append(rect_fill(40, 104, 48, 12, 4, NEUTRAL_MID))
    p.append(rect(40, 78, 48, 38, 4, "none"))
    p.append(rect_fill(36, 76, 56, 8, 4, "#FFC53D"))
    p.append(rect(36, 76, 56, 8, 4, "none", sw=4))
    # cúpula em cebola + nervuras
    d = "M 36 78 C 36 48 48 30 64 30 C 80 30 92 48 92 78 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 36 78 C 36 66 40 56 46 48 L 82 48 C 88 56 92 66 92 78 Z", r_s))
    p.append(light_line(48, 44, 56, 36, r_l, sw=5))
    p.append(path(d, "none"))
    p.append(path("M 64 30 Q 52 52 52 76", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 30 Q 76 52 76 76", "none", sw=4, stroke=OUTLINE))
    # remate
    p.append(line(64, 30, 64, 18, OUTLINE, sw=4))
    p.append(circ_fill(64, 15, 5, "#FFC53D"))
    p.append(circ(64, 15, 5, "none", sw=4))
    p.append(spark(108, 48, 7))
    return "".join(p)

# ---------------------------------------------------------------- 29 crescent
def crescent():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # crescente: círculo externo menos círculo interno (evenodd)
    d = ("M 58 14 A 50 50 0 1 0 58 114 A 50 50 0 1 0 58 14 Z "
         "M 76 26 A 38 38 0 1 0 76 102 A 38 38 0 1 0 76 26 Z")
    p.append(path(d, a, fill_rule="evenodd"))
    p.append(light_line(26, 30, 36, 22, a_l, sw=6))
    # estrela ao lado
    p.append(spark(100, 42, 10))
    return "".join(p)

# ---------------------------------------------------------------- 30 quran
def quran():
    g, g_s, g_l = FAM["verde"]
    p = []
    p.append(rect_fill(24, 28, 80, 72, 8, g))
    p.append(rect_fill(24, 88, 80, 12, 6, g_s))
    p.append(light_line(32, 36, 48, 36, g_l, sw=6))
    p.append(rect(24, 28, 80, 72, 8, "none"))
    p.append(rect(32, 36, 64, 56, 6, "none", sw=4, stroke="#FFC53D"))
    # medalhão central (losango + centro)
    p.append(polygon("64,50 78,64 64,78 50,64", "#FFC53D", sw=4))
    p.append(circ_fill(64, 64, 6, g))
    p.append(circ(64, 64, 6, "none", sw=4))
    # páginas + fita
    p.append(rect_fill(28, 100, 72, 10, 4, WHITE))
    p.append(rect(28, 100, 72, 10, 4, "none", sw=4))
    p.append(rect_fill(74, 108, 8, 10, 3, FAM["vermelho"][0]))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 31 prayer-mat
def prayer_mat():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(rect_fill(32, 16, 64, 88, 6, v))
    p.append(rect_fill(32, 88, 64, 16, 6, v_s))
    p.append(light_line(40, 24, 56, 24, v_l, sw=6))
    p.append(rect(32, 16, 64, 88, 6, "none"))
    p.append(rect(40, 24, 48, 72, 4, "none", sw=4, stroke="#FFC53D"))
    # arco do mihrab
    p.append(path("M 52 88 V 52 A 12 12 0 0 1 76 52 V 88 Z", "#FFC53D"))
    p.append(path("M 58 88 V 58 A 6 6 0 0 1 70 58 V 88 Z", v, sw=4))
    # franjas
    for x in (40, 52, 64, 76, 88):
        p.append(line(x, 104, x, 114, OUTLINE, sw=4))
    p.append(spark(108, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 32 tasbih
def tasbih():
    r, r_s, r_l = FAM["roxo"]
    p = []
    p.append(ell(64, 56, 28, 36, "none", sw=4, stroke=NEUTRAL_DARK))
    p.extend(beads_ellipse(64, 56, 28, 36, 12, 5, r))
    p.append(circ(64, 94, 7, "#FFC53D"))
    # borla
    p.append(line(64, 101, 64, 116, "#FFC53D", sw=4))
    p.append(line(58, 102, 56, 116, "#FFC53D", sw=4))
    p.append(line(70, 102, 72, 116, "#FFC53D", sw=4))
    p.append(spark(106, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 kaaba
def kaaba():
    p = []
    # face superior + lateral (perspectiva)
    p.append(polygon("30,52 44,38 108,38 98,52", NEUTRAL_MID))
    p.append(polygon("98,52 108,38 108,98 98,112", NEUTRAL_DARK))
    # face frontal preta
    p.append(rect_fill(30, 52, 68, 60, 2, "#1B2433"))
    p.append(rect(30, 52, 68, 60, 2, "none"))
    # faixa dourada + porta
    p.append(rect_fill(30, 66, 68, 10, 2, "#FFC53D"))
    p.append(rect(30, 66, 68, 10, 2, "none", sw=4))
    p.append(rect_fill(56, 84, 16, 28, 2, "#FFC53D"))
    p.append(rect(56, 84, 16, 28, 2, "none", sw=4))
    p.append(spark(110, 20, 6))
    return "".join(p)

# ---------------------------------------------------------------- 34 hajj
def hajj():
    b, b_s, b_l = FAM["azul"]
    p = []
    # seta circular (tawaf) ao redor
    p.append(double_path("M 100 44 A 40 40 0 1 0 100 106", b, w=8, ow=8))
    p.append(polygon("90,100 110,100 100,116", b))
    # mini-caaba no centro
    p.append(polygon("52,64 58,56 78,56 72,64", NEUTRAL_MID))
    p.append(rect_fill(52, 64, 24, 28, 2, "#1B2433"))
    p.append(rect(52, 64, 24, 28, 2, "none", sw=4))
    p.append(rect_fill(52, 70, 24, 5, 1, "#FFC53D"))
    p.append(rect_fill(60, 80, 8, 12, 1, "#FFC53D"))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 35 temple
def temple():
    b, b_s, b_l = FAM["azul"]
    p = []
    d = "M 64 18 L 108 48 H 20 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 36 38 L 92 38 L 108 48 H 20 Z", b_s))
    p.append(light_line(46, 28, 56, 36, b_l, sw=5))
    p.append(path(d, "none"))
    p.append(rect_fill(24, 48, 80, 10, 3, NEUTRAL_LIGHT))
    p.append(rect(24, 48, 80, 10, 3, "none", sw=4))
    for x0 in (28, 50, 68, 90):
        p.append(rect_fill(x0, 58, 10, 44, 3, NEUTRAL_LIGHT))
        p.append(rect(x0, 58, 10, 44, 3, "none", sw=4))
    p.append(rect_fill(20, 102, 88, 7, 3, NEUTRAL_MID))
    p.append(rect(20, 102, 88, 7, 3, "none", sw=4))
    p.append(rect_fill(16, 109, 96, 7, 3, NEUTRAL_DARK))
    p.append(rect(16, 109, 96, 7, 3, "none", sw=4))
    p.append(spark(110, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 pagoda
def pagoda():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    # pináculo
    p.append(line(64, 34, 64, 14, OUTLINE, sw=4))
    p.append(circ_fill(64, 12, 4, "#FFC53D"))
    # telhado superior + corpo
    p.append(path_fill("M 44 34 H 84 L 92 44 H 36 Z", v))
    p.append(path("M 44 34 H 84 L 92 44 H 36 Z", "none"))
    p.append(rect_fill(50, 44, 28, 12, 3, NEUTRAL_LIGHT))
    p.append(rect(50, 44, 28, 12, 3, "none", sw=4))
    # telhado do meio + corpo
    p.append(path_fill("M 36 56 H 92 L 102 68 H 26 Z", v))
    p.append(path("M 36 56 H 92 L 102 68 H 26 Z", "none"))
    p.append(rect_fill(44, 68, 40, 12, 3, NEUTRAL_LIGHT))
    p.append(rect(44, 68, 40, 12, 3, "none", sw=4))
    # telhado inferior + base
    p.append(path_fill("M 28 80 H 100 L 110 92 H 18 Z", v))
    p.append(path("M 28 80 H 100 L 110 92 H 18 Z", "none"))
    p.append(rect_fill(38, 92, 52, 24, 3, NEUTRAL_LIGHT))
    p.append(rect_fill(38, 104, 52, 12, 3, NEUTRAL_MID))
    p.append(rect(38, 92, 52, 24, 3, "none"))
    p.append(path("M 58 116 V 100 A 6 6 0 0 1 70 100 V 116 Z", FAM["laranja"][0], sw=4))
    p.append(spark(112, 40, 6))
    return "".join(p)

# ---------------------------------------------------------------- 37 shrine
def shrine():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(rect_fill(24, 104, 80, 12, 4, NEUTRAL_MID))
    p.append(rect(24, 104, 80, 12, 4, "none", sw=4))
    p.append(rect_fill(36, 60, 56, 44, 4, FAM["vermelho"][0]))
    p.append(rect_fill(36, 92, 56, 12, 4, FAM["vermelho"][1]))
    p.append(rect(36, 60, 56, 44, 4, "none"))
    # telhado curvo
    d = "M 26 62 Q 64 38 102 62 L 96 68 H 32 Z"
    p.append(path_fill(d, b))
    p.append(light_line(44, 52, 56, 48, b_l, sw=5))
    p.append(path(d, "none"))
    # porta + lanternas
    p.append(path("M 56 104 V 82 A 8 8 0 0 1 72 82 V 104 Z", FAM["laranja"][0]))
    p.append(circ_fill(28, 80, 5, "#FFC53D"))
    p.append(circ(28, 80, 5, "none", sw=4))
    p.append(circ_fill(100, 80, 5, "#FFC53D"))
    p.append(circ(100, 80, 5, "none", sw=4))
    p.append(spark(112, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 torii
def torii():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    # viga superior curva (kasagi)
    d = "M 12 18 Q 64 8 116 18 L 116 30 Q 64 20 12 30 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 12 24 Q 64 16 116 24 L 116 30 Q 64 20 12 30 Z", v_s))
    p.append(light_line(28, 16, 48, 13, v_l, sw=5))
    p.append(path(d, "none"))
    # pilares
    for x0 in (30, 86):
        p.append(rect_fill(x0, 30, 12, 86, 4, v))
        p.append(rect_fill(x0, 102, 12, 14, 4, v_s))
        p.append(rect(x0, 30, 12, 86, 4, "none"))
    # segunda viga + placa central
    p.append(rect_fill(20, 46, 88, 10, 4, v))
    p.append(rect(20, 46, 88, 10, 4, "none", sw=4))
    p.append(rect_fill(58, 30, 12, 16, 2, "#FFC53D"))
    p.append(rect(58, 30, 12, 16, 2, "none", sw=4))
    p.append(spark(110, 66, 7))
    return "".join(p)

# ---------------------------------------------------------------- 39 buddha
def buddha():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # auréola
    p.append(circ_fill(64, 38, 24, "#FFE59A"))
    p.append(circ(64, 38, 24, "none", sw=4))
    # cabeça + ushnisha + orelhas
    p.append(circ_fill(64, 44, 15, NEUTRAL_LIGHT))
    p.append(circ_fill(64, 26, 6, NEUTRAL_LIGHT))
    p.append(circ(64, 26, 6, "none", sw=4))
    p.append(circ(64, 44, 15, "none", sw=4))
    p.append(circ_fill(57, 44, 2, OUTLINE))
    p.append(circ_fill(71, 44, 2, OUTLINE))
    p.append(path("M 58 53 Q 64 56 70 53", "none", sw=4, stroke=OUTLINE))
    # corpo em lótus (manto) — ombros encostados na cabeça
    d = "M 30 116 L 40 70 Q 64 54 88 70 L 98 116 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 36 104 L 92 104 L 98 116 H 30 Z", a_s))
    p.append(light_line(46, 74, 58, 68, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(path("M 52 80 Q 64 88 76 80", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 46 98 Q 64 106 82 98", "none", sw=4, stroke=OUTLINE))
    p.append(spark(108, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 40 lotus
def lotus():
    r, r_s, r_l = FAM["rosa"]
    g, g_s, g_l = FAM["verde"]
    p = []
    # pétalas externas
    p.append(path_fill("M 26 58 C 16 72 22 86 38 90 C 44 76 40 64 26 58 Z", r_s))
    p.append(path("M 26 58 C 16 72 22 86 38 90 C 44 76 40 64 26 58 Z", "none", sw=4))
    p.append(path_fill("M 102 58 C 112 72 106 86 90 90 C 84 76 88 64 102 58 Z", r_s))
    p.append(path("M 102 58 C 112 72 106 86 90 90 C 84 76 88 64 102 58 Z", "none", sw=4))
    # pétalas laterais
    p.append(path_fill("M 44 40 C 32 54 32 70 44 80 C 52 68 52 52 44 40 Z", r))
    p.append(path("M 44 40 C 32 54 32 70 44 80 C 52 68 52 52 44 40 Z", "none", sw=4))
    p.append(path_fill("M 84 40 C 96 54 96 70 84 80 C 76 68 76 52 84 40 Z", r))
    p.append(path("M 84 40 C 96 54 96 70 84 80 C 76 68 76 52 84 40 Z", "none", sw=4))
    # pétala central
    p.append(path_fill("M 64 28 C 56 46 56 64 64 78 C 72 64 72 46 64 28 Z", r_l))
    p.append(path("M 64 28 C 56 46 56 64 64 78 C 72 64 72 46 64 28 Z", "none", sw=4))
    # base verde (folha d'água)
    p.append(path_fill("M 20 86 Q 64 108 108 86 L 100 98 Q 64 114 28 98 Z", g))
    p.append(path("M 20 86 Q 64 108 108 86 L 100 98 Q 64 114 28 98 Z", "none", sw=4))
    p.append(spark(110, 26, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 prayer-wheel
def prayer_wheel():
    r, r_s, r_l = FAM["roxo"]
    p = []
    # botão superior
    p.append(circ_fill(64, 20, 6, "#FFC53D"))
    p.append(circ(64, 20, 6, "none", sw=4))
    # cilindro
    p.append(rect_fill(44, 28, 40, 56, 8, r))
    p.append(rect_fill(44, 70, 40, 14, 6, r_s))
    p.append(light_line(50, 36, 62, 36, r_l, sw=5))
    p.append(rect(44, 28, 40, 56, 8, "none"))
    # faixas douradas
    p.append(rect_fill(44, 42, 40, 7, 3, "#FFC53D"))
    p.append(rect_fill(44, 60, 40, 7, 3, "#FFC53D"))
    # cabo + botão inferior
    p.append(rect_fill(58, 84, 12, 24, 5, FAM["laranja"][0]))
    p.append(rect(58, 84, 12, 24, 5, "none", sw=4))
    p.append(circ_fill(64, 113, 5, "#FFC53D"))
    p.append(circ(64, 113, 5, "none", sw=4))
    # setas de giro nas laterais
    p.append(path("M 38 44 Q 28 56 38 68", "none", sw=4, stroke="#2BC4E0"))
    p.append(polygon("38,74 31,63 45,63", "#2BC4E0", sw=4))
    p.append(path("M 90 44 Q 100 56 90 68", "none", sw=4, stroke="#2BC4E0"))
    p.append(polygon("90,74 83,63 97,63", "#2BC4E0", sw=4))
    p.append(spark(108, 24, 7))
    return "".join(p)

# ---------------------------------------------------------------- 42 mandala
def mandala():
    r, r_s, r_l = FAM["roxo"]
    p = []
    p.append(circ_fill(64, 64, 50, "#D6C2FF"))
    p.append(shadow_cap_circle(64, 64, 50, 84, r_s))
    p.append(light_line(34, 40, 48, 28, WHITE, sw=6))
    p.append(circ(64, 64, 50, "none"))
    # pétalas em anel
    for i in range(8):
        a = math.radians(i * 45)
        x = round(64 + 34 * math.cos(a), 1)
        y = round(64 + 34 * math.sin(a), 1)
        p.append(circ(x, y, 8, FAM["rosa"][0], sw=4))
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(circ(64, 64, 22, "#FFC53D"))
    p.append(circ(64, 64, 22, "none", sw=4))
    # estrela central
    d, _ = star5_path(64, 64, 15, 7)
    p.append(path_fill(d, FAM["vermelho"][0]))
    p.append(path(d, "none", sw=4))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 43 om
def om():
    b, b_s, b_l = FAM["azul"]
    p = []
    # corpo principal do Om (traços grossos azuis)
    p.append(double_path("M 88 66 C 88 86 66 98 46 90 C 28 83 26 60 44 52 "
                         "C 58 46 74 52 76 64 C 77 72 70 76 64 74", b, w=12, ow=12))
    p.append(double_path("M 76 64 C 84 52 82 36 70 32 C 60 29 52 36 56 44", b, w=12, ow=12))
    # chandrabindu: crescente + ponto
    p.append(path("M 50 26 Q 64 18 78 26", "none", sw=5, stroke=b))
    p.append(circ_fill(64, 12, 4, b))
    p.append(spark(108, 84, 7))
    return "".join(p)

# ---------------------------------------------------------------- 44 chakra
def chakra():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(circ_fill(64, 64, 48, c_l))
    p.append(shadow_cap_circle(64, 64, 48, 84, c_s))
    p.append(light_line(36, 38, 50, 28, WHITE, sw=6))
    p.append(circ(64, 64, 48, "none"))
    # raios
    for i in range(8):
        a = math.radians(i * 45)
        x = round(64 + 36 * math.cos(a), 1)
        y = round(64 + 36 * math.sin(a), 1)
        p.append(line(64, 64, x, y, "#3F5BD6", sw=6))
    p.append(circ(64, 64, 36, "none", sw=4))
    p.append(circ_fill(64, 64, 12, "#5B7CFA"))
    p.append(circ(64, 64, 12, "none", sw=4))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 45 yin-yang
def yin_yang():
    p = []
    p.append(circ_fill(64, 64, 50, WHITE))
    p.append(shadow_cap_circle(64, 64, 50, 84, NEUTRAL_MID))
    # metade escura (curva em S)
    d = ("M 64 14 A 50 50 0 0 1 64 114 "
         "A 25 25 0 0 1 64 64 A 25 25 0 0 0 64 14 Z")
    p.append(path_fill(d, "#1B2433"))
    p.append(circ(64, 64, 50, "none"))
    # pontos opostos
    p.append(circ_fill(64, 39, 8, "#1B2433"))
    p.append(circ_fill(64, 89, 8, WHITE))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 meditation
def meditation():
    c, c_s, c_l = FAM["ciano"]
    p = []
    # cabeça + cabelo
    p.append(circ_fill(64, 38, 16, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 38, 16, 44, NEUTRAL_DARK))
    p.append(path("M 48 38 A 16 16 0 0 1 80 38 Q 64 30 48 38 Z", "#8A97B1", sw=4))
    p.append(circ(64, 38, 16, "none"))
    # olhos fechados + sorriso
    p.append(line(52, 38, 58, 38, OUTLINE, sw=4))
    p.append(line(70, 38, 76, 38, OUTLINE, sw=4))
    p.append(path("M 60 47 Q 64 50 68 47", "none", sw=4, stroke=OUTLINE))
    # tronco + pernas cruzadas
    p.append(path_fill("M 42 116 L 48 68 Q 64 56 80 68 L 86 116 Z", c))
    p.append(path_fill("M 46 102 L 82 102 L 86 116 H 42 Z", c_s))
    p.append(light_line(52, 68, 60, 68, c_l, sw=5))
    p.append(path("M 42 116 L 48 68 Q 64 56 80 68 L 86 116 Z", "none"))
    p.append(path("M 24 116 Q 64 98 104 116 Z", c, sw=4))
    # mãos juntas no colo
    p.append(circ_fill(64, 100, 6, NEUTRAL_LIGHT))
    p.append(circ(64, 100, 6, "none", sw=4))
    p.append(spark(108, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 monk
def monk():
    o, o_s, o_l = FAM["laranja"]
    p = person_base((o, o_s, o_l))
    p.extend(face())
    # mãos em prece sobre o peito
    p.append(polygon("58,80 70,80 66,98 62,98", NEUTRAL_LIGHT))
    p.append(line(64, 80, 64, 98, OUTLINE, sw=4))
    # contas no peito
    p.append(circ_fill(48, 104, 4, FAM["roxo"][0]))
    p.append(circ_fill(64, 108, 4, FAM["roxo"][0]))
    p.append(circ_fill(80, 104, 4, FAM["roxo"][0]))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 nun
def nun():
    p = []
    # véu + ombros escuros
    p.append(path_fill("M 34 116 V 62 A 30 30 0 0 1 94 62 V 116 Z", NEUTRAL_DARK))
    p.append(path_fill("M 34 100 H 94 V 116 H 34 Z", "#1B2433"))
    p.append(path("M 34 116 V 62 A 30 30 0 0 1 94 62 V 116 Z", "none"))
    # rosto + coifa branca
    p.append(circ_fill(64, 52, 17, NEUTRAL_LIGHT))
    p.append(path("M 47 52 A 17 17 0 0 1 81 52", "none", sw=6, stroke=WHITE))
    p.append(circ(64, 52, 17, "none", sw=4))
    p.append(circ_fill(57, 50, 3, OUTLINE))
    p.append(circ_fill(71, 50, 3, OUTLINE))
    p.append(path("M 58 60 Q 64 65 70 60", "none", sw=4, stroke=OUTLINE))
    # cruz pequena no peito
    p.append(line(64, 84, 64, 98, "#FFC53D", sw=5))
    p.append(line(57, 90, 71, 90, "#FFC53D", sw=5))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 priest
def priest():
    p = person_base((NEUTRAL_DARK, "#1B2433", NEUTRAL_MID))
    # cabelo curto
    p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", "#8A97B1", sw=4))
    p.extend(face())
    # colarinho branco + estola dourada (duas faixas verticais)
    p.append(rect_fill(56, 66, 16, 9, 4, WHITE))
    p.append(rect(56, 66, 16, 9, 4, "none", sw=4))
    p.append(line(52, 78, 52, 112, "#FFC53D", sw=6))
    p.append(line(76, 78, 76, 112, "#FFC53D", sw=6))
    # cruz pendurada
    p.append(line(64, 84, 64, 98, "#FFC53D", sw=5))
    p.append(line(57, 90, 71, 90, "#FFC53D", sw=5))
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 50 halo
def halo():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # anel dourado inclinado (dupla elipse: contorno + cor)
    p.append(ell(64, 56, 42, 17, "none", sw=18, stroke=OUTLINE))
    p.append(ell(64, 56, 42, 17, "none", sw=10, stroke=a))
    p.append(ell(64, 56, 42, 17, "none", sw=4, stroke=a_l))
    # raios ao redor
    for (x1, y1, x2, y2) in [(64, 26, 64, 16), (30, 40, 22, 34), (98, 40, 106, 34),
                             (20, 56, 12, 56), (108, 56, 116, 56),
                             (30, 72, 22, 78), (98, 72, 106, 78)]:
        p.append(line(x1, y1, x2, y2, a, sw=4))
    p.append(spark(108, 90, 7))
    return "".join(p)

RELIGION = [
    ("cross", cross), ("crucifix", crucifix), ("church", church),
    ("cathedral", cathedral), ("chapel", chapel), ("steeple", steeple),
    ("bell-tower", bell_tower), ("altar-candle", altar_candle),
    ("rosary", rosary), ("prayer-beads", prayer_beads),
    ("bible", bible), ("hymn-book", hymn_book), ("chalice", chalice),
    ("communion", communion), ("host", host), ("incense", incense),
    ("censer", censer), ("dove", dove), ("olive-branch", olive_branch),
    ("star-of-david", star_of_david), ("menorah", menorah),
    ("dreidel", dreidel), ("torah", torah), ("synagogue", synagogue),
    ("kippah", kippah), ("mosque", mosque), ("minaret", minaret),
    ("dome", dome), ("crescent", crescent), ("quran", quran),
    ("prayer-mat", prayer_mat), ("tasbih", tasbih), ("kaaba", kaaba),
    ("hajj", hajj), ("temple", temple), ("pagoda", pagoda),
    ("shrine", shrine), ("torii", torii), ("buddha", buddha),
    ("lotus", lotus), ("prayer-wheel", prayer_wheel), ("mandala", mandala),
    ("om", om), ("chakra", chakra), ("yin-yang", yin_yang),
    ("meditation", meditation), ("monk", monk), ("nun", nun),
    ("priest", priest), ("halo", halo),
]

if __name__ == "__main__":
    assert len(RELIGION) == 50, len(RELIGION)
    for name, fn in RELIGION:
        save(name, fn())
