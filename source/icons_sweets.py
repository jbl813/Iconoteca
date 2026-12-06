#!/usr/bin/env python3
"""ICONOTECA - 50 icones-fonte de DOCES E SOBREMESAS (source).
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO 100-112, conteudo em 8-120,
centrado em (64,64).
Camadas: base sem traco -> sombra -> luz -> contorno (fill none) ->
detalhes -> 1 faisca amarela.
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
        print(f"JA EXISTE - NAO sobrescrito: {name}")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def disc(cx, cy, r, fam):
    """Circulo apertado: base + sombra (calota) + luz + contorno."""
    base, sh, li = FAM[fam]
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + 20, sh),
            light_line(cx - 28, cy - 20, cx - 12, cy - 34, li, sw=10),
            circ(cx, cy, r, "none")]


def stick(x1, y1, x2, y2, w=10):
    """Palito branco com contorno."""
    return line(x1, y1, x2, y2, WHITE, sw=w)


def stick_outline(x1, y1, x2, y2):
    return (line(x1, y1, x2, y2, OUTLINE, sw=16) +
            line(x1, y1, x2, y2, WHITE, sw=10))


def plate(cx, cy, rx, ry):
    """Prato eliptico branco."""
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{WHITE}" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>']


def swirl(cx, cy, r, c1, c2):
    """Espiral simples: arco interno na cor 2 sobre disco c1."""
    return (path(f"M {cx} {cy} A {r*0.55:.0f} {r*0.55:.0f} 0 1 1 {cx+r*0.4:.0f} {cy-r*0.5:.0f}",
                 "none", sw=6, stroke=c2) +
            path(f"M {cx} {cy} A {r*0.28:.0f} {r*0.28:.0f} 0 1 0 {cx+r*0.2:.0f} {cy+r*0.25:.0f}",
                 "none", sw=5, stroke=c2))


# ---------------------------------------------------------------- 1 lollipop
def lollipop():
    p = disc(64, 52, 38, "vermelho")
    p.append(path("M 64 52 A 22 22 0 0 1 86 52", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 52 A 22 22 0 0 1 42 52", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 30 A 22 22 0 0 1 64 74", "none", sw=8, stroke=WHITE))
    p.append(circ_fill(64, 52, 7, WHITE))
    p.append(stick_outline(64, 88, 64, 118))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 2 candy-apple
def candy_apple():
    p = disc(64, 68, 40, "vermelho")
    p.append(light_line(40, 52, 52, 40, FAM["vermelho"][2], sw=9))
    # brilho de calda
    p.append(path("M 44 78 Q 64 92 84 78", "none", sw=5, stroke=WHITE))
    p.append(stick_outline(64, 30, 64, 12))
    g, gs, gl = FAM["verde"]
    p.append(path("M 66 30 Q 78 12 96 18 Q 88 34 66 30 Z", g, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 3 cotton-candy
def cotton_candy():
    r, rs, rl = FAM["rosa"]
    p = []
    # cone / palito
    p.append(path("M 56 78 L 72 78 L 64 118 Z", NEUTRAL_MID, sw=6))
    # nuvem: um unico blob arredondado (sem contornos internos)
    d = ("M 28 72 A 18 18 0 0 1 30 46 A 24 24 0 0 1 64 26 "
         "A 24 24 0 0 1 98 46 A 18 18 0 0 1 100 72 "
         "Q 100 86 86 86 L 42 86 Q 28 86 28 72 Z")
    p.append(path_fill(d, r))
    p.append(path_fill("M 28 76 Q 64 88 100 76 Q 96 86 86 86 L 42 86 Q 32 86 28 76 Z", rs))
    p.append(light_line(44, 40, 56, 32, rl, sw=8))
    p.append(path(d, "none"))
    # fiapos de algodao
    p.append(path("M 44 56 Q 54 48 64 56", "none", sw=4, stroke=WHITE))
    p.append(path("M 64 66 Q 74 58 84 66", "none", sw=4, stroke=WHITE))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 4 caramel
def caramel():
    o, os_, ol = FAM["laranja"]
    p = []
    # bala embrulhada horizontal
    p.append(path_fill("M 20 52 L 38 44 L 38 84 L 20 76 Z", os_))
    p.append(path("M 20 52 L 38 44 L 38 84 L 20 76 Z", "none", sw=5))
    p.append(path_fill("M 108 52 L 90 44 L 90 84 L 108 76 Z", os_))
    p.append(path("M 108 52 L 90 44 L 90 84 L 108 76 Z", "none", sw=5))
    p.append(rect_fill(36, 44, 56, 40, 10, o))
    p.append(rect_fill(36, 68, 56, 16, 8, os_))
    p.append(light_line(44, 52, 58, 52, ol, sw=7))
    p.append(rect(36, 44, 56, 40, 10, "none"))
    p.append(line(48, 44, 48, 84, OUTLINE, sw=4))
    p.append(line(80, 44, 80, 84, OUTLINE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 5 toffee
def toffee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # quadrado de toffee com torcao nas pontas
    p.append(path_fill("M 18 48 L 36 56 L 36 72 L 18 80 Z", a_s))
    p.append(path("M 18 48 L 36 56 L 36 72 L 18 80 Z", "none", sw=5))
    p.append(path_fill("M 110 48 L 92 56 L 92 72 L 110 80 Z", a_s))
    p.append(path("M 110 48 L 92 56 L 92 72 L 110 80 Z", "none", sw=5))
    p.append(rect_fill(34, 46, 60, 36, 8, a))
    p.append(rect_fill(34, 68, 60, 14, 7, a_s))
    p.append(light_line(42, 54, 56, 54, a_l, sw=7))
    p.append(rect(34, 46, 60, 36, 8, "none"))
    p.append(line(64, 46, 64, 82, OUTLINE, sw=4))
    p.append(spark(106, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 6 fudge
def fudge():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # dois quadrados de fudge empilhados (chocolate escuro = laranja escuro)
    p.append(rect_fill(28, 72, 72, 34, 8, o_s))
    p.append(rect(28, 72, 72, 34, 8, "none"))
    p.append(rect_fill(32, 34, 64, 40, 8, o))
    p.append(rect_fill(32, 58, 64, 16, 7, o_s))
    p.append(light_line(40, 42, 54, 42, o_l, sw=7))
    p.append(rect(32, 34, 64, 40, 8, "none"))
    # nozes claras no quadrado de cima
    p.append(circ_fill(48, 52, 5, WHITE))
    p.append(circ_fill(80, 52, 5, WHITE))
    p.append(circ_fill(64, 90, 5, WHITE))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 7 nougat
def nougat():
    p = []
    # barra branca com amendoas
    p.append(rect_fill(20, 46, 88, 36, 10, WHITE))
    p.append(rect_fill(20, 68, 88, 14, 7, NEUTRAL_MID))
    p.append(light_line(28, 54, 44, 54, WHITE, sw=6))
    p.append(rect(20, 46, 88, 36, 10, "none"))
    a, a_s, a_l = FAM["amarelo"]
    p.append(circ_fill(40, 64, 6, a))
    p.append(circ_fill(64, 64, 6, a_s))
    p.append(circ_fill(88, 64, 6, a))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 8 marzipan
def marzipan():
    # fruta de marzipa: maca verde-rosa com folha
    g, gs, gl = FAM["verde"]
    p = disc(64, 72, 38, "verde")
    p.append(line(64, 36, 64, 20, OUTLINE, sw=6))
    p.append(path("M 66 24 Q 80 8 96 16 Q 88 32 66 24 Z", FAM["rosa"][0], sw=4))
    r, rs, rl = FAM["rosa"]
    p.append(circ_fill(84, 88, 10, r))
    p.append(circ(84, 88, 10, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 9 praline
def praline():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # tres metades de noz / praline agrupados
    p.append(circ_fill(42, 76, 24, o))
    p.append(circ_fill(86, 76, 24, o))
    p.append(circ_fill(64, 48, 26, o))
    p.append(path_fill("M 20 84 A 24 24 0 0 0 64 84 A 24 24 0 0 0 108 84 L 108 76 L 20 76 Z", o_s))
    p.append(light_line(48, 32, 60, 24, o_l, sw=8))
    p.append(circ(42, 76, 24, "none"))
    p.append(circ(86, 76, 24, "none"))
    p.append(circ(64, 48, 26, "none"))
    p.append(circ_fill(64, 48, 6, WHITE))
    p.append(line(42, 76, 42, 88, OUTLINE, sw=4))
    p.append(line(86, 76, 86, 88, OUTLINE, sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 10 truffle
def truffle():
    o, o_s, o_l = FAM["laranja"]
    p = disc(64, 66, 40, "laranja")
    # cobertura: zig-zag branco de chocolate
    p.append(polyline("30,58 42,70 54,58 66,70 78,58 90,70 100,58", WHITE, 6))
    p.append(polyline("34,44 46,56 58,44 70,56 82,44 94,56", WHITE, 5))
    p.append(circ_fill(64, 40, 6, WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 11 bonbon
def bonbon():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(path_fill("M 22 50 L 40 58 L 40 74 L 22 82 Z", rs))
    p.append(path("M 22 50 L 40 58 L 40 74 L 22 82 Z", "none", sw=5))
    p.append(path_fill("M 106 50 L 88 58 L 88 74 L 106 82 Z", rs))
    p.append(path("M 106 50 L 88 58 L 88 74 L 106 82 Z", "none", sw=5))
    p.append(circ_fill(64, 66, 28, r))
    p.append(shadow_cap_circle(64, 66, 28, 78, rs))
    p.append(light_line(48, 50, 58, 42, rl, sw=8))
    p.append(circ(64, 66, 28, "none"))
    p.append(path("M 48 66 Q 64 56 80 66", "none", sw=4, stroke=WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 12 jellybean
def jellybean():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 30 84 A 26 26 0 0 1 30 44 Q 30 22 56 22 Q 96 22 96 52 Q 96 84 64 84 L 56 84 Q 30 84 30 84 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 30 70 A 26 26 0 0 0 64 84 L 56 84 Q 30 84 30 84 Z", vs))
    p.append(light_line(42, 32, 58, 28, vl, sw=8))
    p.append(path(d, "none"))
    p.append(path("M 44 58 Q 64 48 84 56", "none", sw=4, stroke=WHITE))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 13 gummy-bear
def gummy_bear():
    r, rs, rl = FAM["rosa"]
    p = []
    # corpo
    p.append(circ_fill(64, 84, 28, r))
    p.append(circ_fill(64, 52, 22, r))
    # orelhas
    p.append(circ_fill(46, 34, 10, r))
    p.append(circ(46, 34, 10, "none", sw=4))
    p.append(circ_fill(82, 34, 10, r))
    p.append(circ(82, 34, 10, "none", sw=4))
    # bracos e pernas
    p.append(circ_fill(36, 82, 10, r))
    p.append(circ(36, 82, 10, "none", sw=4))
    p.append(circ_fill(92, 82, 10, r))
    p.append(circ(92, 82, 10, "none", sw=4))
    p.append(circ_fill(48, 106, 11, r))
    p.append(circ(48, 106, 11, "none", sw=4))
    p.append(circ_fill(80, 106, 11, r))
    p.append(circ(80, 106, 11, "none", sw=4))
    p.append(path_fill("M 40 96 A 28 28 0 0 0 88 96 L 88 84 L 40 84 Z", rs))
    p.append(light_line(50, 40, 60, 32, rl, sw=7))
    p.append(circ(64, 84, 28, "none"))
    p.append(circ(64, 52, 22, "none"))
    # barriga clara, olhos e focinho
    p.append(circ_fill(64, 88, 12, rl))
    p.append(circ_fill(56, 48, 4, OUTLINE))
    p.append(circ_fill(72, 48, 4, OUTLINE))
    p.append(circ_fill(64, 58, 5, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 gummy-worm
def gummy_worm():
    g, gs, gl = FAM["verde"]
    p = []
    # corpo ondulado em S
    p.append(path("M 20 92 Q 44 62 64 84 Q 84 106 108 76", "none", sw=6, stroke=OUTLINE))
    p.append(double_path("M 20 92 Q 44 62 64 84 Q 84 106 108 76", g, w=16, ow=26))
    # segmentos
    p.append(line(38, 74, 48, 86, OUTLINE, sw=4))
    p.append(line(62, 78, 70, 90, OUTLINE, sw=4))
    p.append(line(88, 82, 96, 94, OUTLINE, sw=4))
    # cabeca
    p.append(circ_fill(108, 76, 12, g))
    p.append(circ(108, 76, 12, "none", sw=4))
    p.append(circ_fill(110, 72, 4, OUTLINE))
    p.append(line(100, 64, 96, 54, OUTLINE, sw=4))
    p.append(line(108, 62, 108, 52, OUTLINE, sw=4))
    p.append(spark(18, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 15 sour-candy
def sour_candy():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # gota acida amarela com torcoes
    p.append(path_fill("M 20 56 L 38 60 L 38 76 L 20 80 Z", a_s))
    p.append(path("M 20 56 L 38 60 L 38 76 L 20 80 Z", "none", sw=5))
    p.append(path_fill("M 108 56 L 90 60 L 90 76 L 108 80 Z", a_s))
    p.append(path("M 108 56 L 90 60 L 90 76 L 108 80 Z", "none", sw=5))
    d = "M 38 48 Q 64 30 90 48 Q 98 68 64 88 Q 30 68 38 48 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 40 70 Q 64 88 88 70 Q 80 82 64 88 Q 48 82 40 70 Z", a_s))
    p.append(light_line(48, 44, 60, 38, a_l, sw=7))
    p.append(path(d, "none"))
    # carinha azeda: olhos fechados e boca torta
    p.append(line(52, 58, 60, 58, OUTLINE, sw=4))
    p.append(line(68, 58, 76, 58, OUTLINE, sw=4))
    p.append(path("M 54 72 Q 64 66 74 72", "none", sw=4, stroke=OUTLINE))
    p.append(spark(106, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 16 rock-candy
def rock_candy():
    c, cs, cl = FAM["ciano"]
    p = []
    # palito
    p.append(stick_outline(64, 78, 64, 118))
    # cristais: losangos empilhados
    p.append(polygon("64,12 84,34 64,56 44,34", c))
    p.append(polygon("44,44 62,60 44,78 28,60", c))
    p.append(polygon("84,44 100,60 84,78 66,60", cs))
    p.append(polygon("64,56 80,72 64,90 48,72", cs))
    p.append(line(56, 26, 64, 34, WHITE, sw=4))
    p.append(line(52, 52, 58, 60, WHITE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 17 peppermint
def peppermint():
    p = disc(64, 64, 46, "vermelho")
    # redemoinho branco: arcos
    p.append(path("M 64 64 A 30 30 0 0 1 94 64", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 64 A 30 30 0 0 1 34 64", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 34 A 30 30 0 0 1 64 94", "none", sw=8, stroke=WHITE))
    p.append(circ_fill(64, 64, 8, WHITE))
    p.append(circ(64, 64, 8, "none", sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 18 spearmint
def spearmint():
    p = disc(64, 68, 42, "verde")
    p.append(path("M 64 68 A 26 26 0 0 1 90 68", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 68 A 26 26 0 0 1 38 68", "none", sw=8, stroke=WHITE))
    p.append(path("M 64 42 A 26 26 0 0 1 64 94", "none", sw=8, stroke=WHITE))
    p.append(circ_fill(64, 68, 7, WHITE))
    p.append(circ(64, 68, 7, "none", sw=4))
    # folhinha de hortela
    g, gs, gl = FAM["verde"]
    p.append(path("M 66 28 Q 78 10 96 16 Q 88 34 66 28 Z", gl, sw=4))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 19 licorice
def licorice():
    p = []
    # rolo de alcacuz: espiral escura
    p.append(double_path("M 64 64 A 10 10 0 0 1 74 64 A 20 20 0 0 1 44 64 "
                         "A 30 30 0 0 1 94 64 A 40 40 0 0 1 24 64",
                         NEUTRAL_DARK, w=12, ow=22))
    p.append(circ_fill(64, 64, 6, NEUTRAL_DARK))
    p.append(circ(64, 64, 6, "none", sw=4))
    # pedaco reto ao lado
    p.append(rect_fill(16, 96, 96, 16, 8, NEUTRAL_DARK))
    p.append(rect_fill(16, 104, 96, 8, 4, NEUTRAL_MID))
    p.append(rect(16, 96, 96, 16, 8, "none"))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 20 taffy
def taffy():
    r, rs, rl = FAM["rosa"]
    p = []
    # bala puxada: corpo esticado com torcoes
    p.append(path_fill("M 16 52 L 34 58 L 34 74 L 16 80 Z", rs))
    p.append(path("M 16 52 L 34 58 L 34 74 L 16 80 Z", "none", sw=5))
    p.append(path_fill("M 112 52 L 94 58 L 94 74 L 112 80 Z", rs))
    p.append(path("M 112 52 L 94 58 L 94 74 L 112 80 Z", "none", sw=5))
    d = "M 34 52 Q 64 40 94 52 Q 102 66 94 80 Q 64 92 34 80 Q 26 66 34 52 Z"
    p.append(path_fill(d, r))
    p.append(path_fill("M 34 74 Q 64 92 94 74 Q 94 80 64 92 Q 34 80 34 74 Z", rs))
    p.append(light_line(44, 54, 60, 50, rl, sw=7))
    p.append(path(d, "none"))
    p.append(line(54, 52, 54, 80, OUTLINE, sw=4))
    p.append(line(74, 52, 74, 80, OUTLINE, sw=4))
    p.append(spark(106, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 21 bubblegum
def bubblegum():
    r, rs, rl = FAM["rosa"]
    p = disc(64, 60, 40, "rosa")
    # chiclete: faixa de mascara branca + bolha
    p.append(path("M 28 52 Q 64 40 100 52", "none", sw=5, stroke=WHITE))
    p.append(circ_fill(92, 84, 14, rl))
    p.append(circ(92, 84, 14, "none", sw=4))
    p.append(circ_fill(36, 84, 10, rl))
    p.append(circ(36, 84, 10, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 22 bubble-gum-ball
def bubble_gum_ball():
    p = disc(64, 64, 46, "rosa")
    # listras onduladas brancas e roxas
    p.append(path("M 24 48 Q 64 38 104 48", "none", sw=7, stroke=WHITE))
    p.append(path("M 22 64 Q 64 54 106 64", "none", sw=7, stroke=FAM["roxo"][0]))
    p.append(path("M 24 80 Q 64 70 104 80", "none", sw=7, stroke=WHITE))
    p.append(circ_fill(64, 64, 6, WHITE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 23 jawbreaker
def jawbreaker():
    p = disc(64, 64, 46, "roxo")
    # camadas concentricas coloridas
    p.append(circ(64, 64, 34, FAM["ciano"][0], sw=6))
    p.append(circ(64, 64, 22, FAM["amarelo"][0], sw=6))
    p.append(circ(64, 64, 11, FAM["vermelho"][0], sw=6))
    p.append(circ_fill(64, 64, 5, WHITE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 24 pop-rocks
def pop_rocks():
    r, rs, rl = FAM["vermelho"]
    p = []
    # saquinho aberto com doces explodindo
    p.append(path_fill("M 34 52 L 94 52 L 100 112 L 28 112 Z", r))
    p.append(path_fill("M 28 96 L 100 96 L 100 112 L 28 112 Z", rs))
    p.append(light_line(40, 62, 52, 62, rl, sw=7))
    p.append(path("M 34 52 L 94 52 L 100 112 L 28 112 Z", "none"))
    p.append(line(34, 52, 64, 38, OUTLINE, sw=5))
    p.append(line(94, 52, 64, 38, OUTLINE, sw=5))
    # pedacinhos voando
    for (x, y, c) in [(44, 28, FAM["amarelo"][0]), (64, 20, FAM["ciano"][0]),
                      (84, 28, FAM["verde"][0]), (54, 40, FAM["roxo"][0]),
                      (76, 40, FAM["laranja"][0])]:
        p.append(circ_fill(x, y, 6, c))
        p.append(circ(x, y, 6, "none", sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 25 candy-bar
def candy_bar():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # barra embrulhada: papel aberto nas pontas
    p.append(path_fill("M 18 48 L 34 56 L 34 76 L 18 84 Z", FAM["vermelho"][0]))
    p.append(path("M 18 48 L 34 56 L 34 76 L 18 84 Z", "none", sw=5))
    p.append(path_fill("M 110 48 L 94 56 L 94 76 L 110 84 Z", FAM["vermelho"][0]))
    p.append(path("M 110 48 L 94 56 L 94 76 L 110 84 Z", "none", sw=5))
    p.append(rect_fill(32, 44, 64, 44, 8, o))
    p.append(rect_fill(32, 72, 64, 16, 7, o_s))
    p.append(light_line(40, 52, 56, 52, o_l, sw=7))
    p.append(rect(32, 44, 64, 44, 8, "none"))
    p.append(line(52, 44, 52, 88, WHITE, sw=5))
    p.append(line(76, 44, 76, 88, WHITE, sw=5))
    p.append(spark(106, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 26 chocolate-bar
def chocolate_bar():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # tablete sem embalagem, 3x2 quadrados
    p.append(rect_fill(30, 28, 68, 72, 8, o))
    p.append(rect_fill(30, 84, 68, 16, 7, o_s))
    p.append(light_line(38, 36, 52, 36, o_l, sw=7))
    p.append(rect(30, 28, 68, 72, 8, "none"))
    p.append(line(30, 60, 98, 60, OUTLINE, sw=4))
    p.append(line(53, 28, 53, 100, OUTLINE, sw=4))
    p.append(line(75, 28, 75, 100, OUTLINE, sw=4))
    # um quadrado mordido / mais claro
    p.append(rect_fill(53, 28, 22, 32, 6, o_l))
    p.append(rect(53, 28, 22, 32, 6, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 27 chocolate-cake
def chocolate_cake():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # fatia de bolo de chocolate com cobertura escorrendo e cereja
    p.append(path_fill("M 24 56 L 104 56 L 96 112 L 32 112 Z", o))
    p.append(path_fill("M 32 96 L 96 96 L 96 112 L 32 112 Z", o_s))
    p.append(path_fill("M 24 56 L 104 56 L 102 72 Q 92 62 86 74 Q 78 62 70 74 "
                       "Q 62 62 54 74 Q 46 62 38 74 Q 30 62 26 72 Z", o_s))
    p.append(light_line(34, 64, 48, 64, o_l, sw=6))
    p.append(path("M 24 56 L 104 56 L 96 112 L 32 112 Z", "none"))
    p.append(line(40, 84, 88, 84, WHITE, sw=5))
    p.append(circ_fill(64, 44, 10, FAM["vermelho"][0]))
    p.append(circ(64, 44, 10, "none", sw=4))
    p.append(line(64, 34, 64, 26, OUTLINE, sw=5))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 28 red-velvet
def red_velvet():
    v, vs, vl = FAM["vermelho"]
    p = []
    # fatia vermelha com creme branco entre camadas
    p.append(path_fill("M 24 52 L 104 52 L 96 112 L 32 112 Z", v))
    p.append(path_fill("M 32 98 L 96 98 L 96 112 L 32 112 Z", vs))
    p.append(rect_fill(26, 72, 76, 10, 5, WHITE))
    p.append(path_fill("M 24 52 L 104 52 L 102 64 Q 64 58 26 64 Z", WHITE))
    p.append(light_line(34, 60, 48, 60, vl, sw=6))
    p.append(path("M 24 52 L 104 52 L 96 112 L 32 112 Z", "none"))
    p.append(circ_fill(64, 42, 9, FAM["vermelho"][0]))
    p.append(circ(64, 42, 9, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 29 cheesecake
def cheesecake():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # fatia triangular creme com base e calda de frutas vermelhas
    p.append(path_fill("M 20 72 L 108 72 L 108 96 L 20 96 Z", FAM["laranja"][0]))
    p.append(path("M 20 72 L 108 72 L 108 96 L 20 96 Z", "none", sw=5))
    d = "M 20 72 L 108 72 L 64 40 Z"
    p.append(path_fill(d, a_l))
    p.append(path_fill("M 20 72 L 108 72 L 88 58 L 40 58 Z", a_s))
    p.append(path(d, "none"))
    # calda vermelha no topo
    p.append(path_fill("M 52 48 L 76 48 L 70 56 Q 64 50 58 56 Z", FAM["vermelho"][0]))
    p.append(circ_fill(64, 42, 7, FAM["vermelho"][0]))
    p.append(circ(64, 42, 7, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 30 pavlova
def pavlova():
    p = []
    # ninho de merengue branco com frutas
    p.append(path_fill("M 26 66 Q 64 52 102 66 L 96 104 L 32 104 Z", WHITE))
    p.append(path_fill("M 32 88 L 96 88 L 96 104 L 32 104 Z", NEUTRAL_MID))
    p.append(light_line(36, 72, 50, 70, WHITE, sw=6))
    p.append(path("M 26 66 Q 64 52 102 66 L 96 104 L 32 104 Z", "none"))
    p.append(circ_fill(48, 58, 9, FAM["vermelho"][0]))
    p.append(circ(48, 58, 9, "none", sw=4))
    p.append(circ_fill(64, 52, 9, FAM["roxo"][0]))
    p.append(circ(64, 52, 9, "none", sw=4))
    p.append(circ_fill(80, 58, 9, FAM["verde"][0]))
    p.append(circ(80, 58, 9, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 31 meringue
def meringue():
    p = []
    # suspiro: gota torcida branca com listras rosas
    d = "M 64 14 Q 78 34 86 52 Q 96 76 88 96 Q 78 114 64 114 Q 50 114 40 96 Q 32 76 42 52 Q 50 34 64 14 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 40 96 Q 50 114 64 114 Q 78 114 88 96 Q 80 106 64 106 Q 48 106 40 96 Z",
                       NEUTRAL_MID))
    p.append(light_line(52, 30, 58, 44, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 52 52 Q 64 60 76 52", "none", sw=4, stroke=FAM["rosa"][0]))
    p.append(path("M 50 74 Q 64 82 78 74", "none", sw=4, stroke=FAM["rosa"][0]))
    p.append(path("M 52 94 Q 64 100 76 94", "none", sw=4, stroke=FAM["rosa"][0]))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 32 souffle
def souffle():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # ramequim com suflê crescido
    p.append(path_fill("M 30 62 Q 64 34 98 62 Q 98 76 92 82 L 36 82 Q 30 76 30 62 Z", o))
    p.append(path_fill("M 30 62 Q 64 34 98 62 L 98 66 Q 64 46 30 66 Z", o_l))
    p.append(path("M 30 62 Q 64 34 98 62 Q 98 76 92 82 L 36 82 Q 30 76 30 62 Z", "none", sw=5))
    p.append(path_fill("M 28 80 L 100 80 L 94 112 L 34 112 Z", WHITE))
    p.append(path_fill("M 34 100 L 94 100 L 94 112 L 34 112 Z", NEUTRAL_MID))
    p.append(path("M 28 80 L 100 80 L 94 112 L 34 112 Z", "none"))
    p.append(line(44, 88, 84, 88, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 33 flan
def flan():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += plate(64, 104, 52, 12)
    # pudim: trapezio com topo de caramelo
    p.append(path_fill("M 36 52 L 92 52 L 98 96 L 30 96 Z", a))
    p.append(path_fill("M 30 82 L 98 82 L 98 96 L 30 96 Z", a_s))
    p.append(path_fill("M 36 52 L 92 52 L 90 64 Q 64 58 38 64 Z", FAM["laranja"][0]))
    p.append(light_line(44, 62, 54, 62, a_l, sw=6))
    p.append(path("M 36 52 L 92 52 L 98 96 L 30 96 Z", "none"))
    # fio de caramelo escorrendo
    p.append(path("M 56 64 Q 56 74 62 74", "none", sw=4, stroke=FAM["laranja"][1]))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 34 creme-brulee
def creme_brulee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # ramequim baixo com crosta caramelizada rachada
    p.append(path_fill("M 26 66 L 102 66 L 96 112 L 32 112 Z", WHITE))
    p.append(path_fill("M 32 98 L 96 98 L 96 112 L 32 112 Z", NEUTRAL_MID))
    p.append(path("M 26 66 L 102 66 L 96 112 L 32 112 Z", "none"))
    p.append(path_fill("M 26 66 L 102 66 L 100 78 Q 64 72 28 78 Z", FAM["laranja"][0]))
    p.append(path("M 26 66 L 102 66 L 100 78 Q 64 72 28 78 Z", "none", sw=4))
    # rachaduras na crosta
    p.append(line(48, 68, 56, 76, OUTLINE, sw=4))
    p.append(line(72, 68, 66, 76, OUTLINE, sw=4))
    p.append(line(84, 68, 90, 75, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 35 rice-pudding
def rice_pudding():
    c, cs, cl = FAM["ciano"]
    p = []
    # tigela com arroz-doce cremoso e canela
    p.append(path_fill("M 24 62 L 104 62 Q 100 104 64 104 Q 28 104 24 62 Z", c))
    p.append(path_fill("M 28 88 Q 64 104 100 88 Q 92 104 64 104 Q 36 104 28 88 Z", cs))
    p.append(path("M 24 62 L 104 62 Q 100 104 64 104 Q 28 104 24 62 Z", "none"))
    p.append(path_fill("M 30 62 Q 64 44 98 62 Q 64 54 30 62 Z", WHITE))
    p.append(path("M 30 62 Q 64 44 98 62 Q 64 54 30 62 Z", "none", sw=4))
    # graos de arroz e canela
    p.append(circ_fill(48, 56, 4, NEUTRAL_MID))
    p.append(circ_fill(64, 52, 4, NEUTRAL_MID))
    p.append(circ_fill(80, 56, 4, NEUTRAL_MID))
    p.append(line(44, 60, 84, 60, FAM["laranja"][1], sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 36 bread-pudding
def bread_pudding():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # quadrado de pudim de pao com passas, no prato
    p += plate(64, 108, 50, 10)
    p.append(rect_fill(34, 44, 60, 56, 8, o))
    p.append(rect_fill(34, 84, 60, 16, 7, o_s))
    p.append(light_line(42, 52, 56, 52, o_l, sw=7))
    p.append(rect(34, 44, 60, 56, 8, "none"))
    # passas escuras
    p.append(circ_fill(48, 62, 5, OUTLINE))
    p.append(circ_fill(76, 62, 5, OUTLINE))
    p.append(circ_fill(62, 78, 5, OUTLINE))
    # calda
    p.append(path("M 40 50 Q 64 44 88 50", "none", sw=5, stroke=WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 37 apple-pie
def apple_pie():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # torta inteira redonda com grade (lattice)
    p.append(circ_fill(64, 68, 44, o))
    p.append(shadow_cap_circle(64, 68, 44, 88, o_s))
    p.append(light_line(38, 48, 50, 38, o_l, sw=8))
    p.append(circ(64, 68, 44, "none"))
    # grade: so as duas diagonais (lattice) + fendinhas
    p.append(line(36, 48, 92, 88, WHITE, sw=6))
    p.append(line(36, 88, 92, 48, WHITE, sw=6))
    p.append(line(64, 30, 64, 44, WHITE, sw=6))
    p.append(circ_fill(64, 68, 7, FAM["vermelho"][0]))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 38 cherry-pie
def cherry_pie():
    v, vs, vl = FAM["vermelho"]
    p = []
    # fatia de torta de cereja com cerejas no topo
    p.append(path_fill("M 22 68 L 106 68 L 96 110 L 32 110 Z", FAM["laranja"][0]))
    p.append(path_fill("M 32 96 L 96 96 L 96 110 L 32 110 Z", FAM["laranja"][1]))
    p.append(path("M 22 68 L 106 68 L 96 110 L 32 110 Z", "none"))
    p.append(path_fill("M 22 68 L 106 68 L 102 80 Q 64 72 26 80 Z", v))
    p.append(path("M 22 68 L 106 68 L 102 80 Q 64 72 26 80 Z", "none", sw=4))
    p.append(circ_fill(48, 56, 10, v))
    p.append(circ(48, 56, 10, "none", sw=4))
    p.append(circ_fill(80, 56, 10, v))
    p.append(circ(80, 56, 10, "none", sw=4))
    p.append(circ_fill(64, 44, 10, v))
    p.append(circ(64, 44, 10, "none", sw=4))
    p.append(line(64, 34, 64, 26, OUTLINE, sw=5))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 39 pumpkin-pie
def pumpkin_pie():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # fatia de torta de abobora com chantilly
    p.append(path_fill("M 20 72 L 108 72 L 64 40 Z", o))
    p.append(path_fill("M 20 72 L 108 72 L 88 58 L 40 58 Z", o_s))
    p.append(path("M 20 72 L 108 72 L 64 40 Z", "none"))
    p.append(path_fill("M 20 72 L 108 72 L 108 92 L 20 92 Z", FAM["amarelo"][0]))
    p.append(path("M 20 72 L 108 72 L 108 92 L 20 92 Z", "none", sw=5))
    # chantilly
    p.append(circ_fill(64, 40, 12, WHITE))
    p.append(circ(64, 40, 12, "none", sw=4))
    p.append(circ_fill(64, 28, 7, WHITE))
    p.append(circ(64, 28, 7, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 40 lemon-tart
def lemon_tart():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # tartelete de limao: base + creme + fatia de limao
    p.append(path_fill("M 28 62 L 100 62 L 92 104 L 36 104 Z", FAM["laranja"][0]))
    p.append(path_fill("M 36 90 L 92 90 L 92 104 L 36 104 Z", FAM["laranja"][1]))
    p.append(path("M 28 62 L 100 62 L 92 104 L 36 104 Z", "none"))
    p.append(path_fill("M 28 62 L 100 62 L 98 74 Q 64 68 30 74 Z", a))
    p.append(path("M 28 62 L 100 62 L 98 74 Q 64 68 30 74 Z", "none", sw=4))
    # fatia de limao (sem cruz interna)
    p.append(circ_fill(64, 44, 14, a))
    p.append(circ(64, 44, 14, "none", sw=4))
    p.append(circ_fill(64, 44, 9, a_l))
    p.append(path("M 58 40 Q 64 36 70 40", "none", sw=4, stroke=OUTLINE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 41 fruit-tart
def fruit_tart():
    p = []
    # tartelete com frutas coloridas
    p.append(path_fill("M 26 64 L 102 64 L 94 106 L 34 106 Z", FAM["laranja"][0]))
    p.append(path_fill("M 34 92 L 94 92 L 94 106 L 34 106 Z", FAM["laranja"][1]))
    p.append(path("M 26 64 L 102 64 L 94 106 L 34 106 Z", "none"))
    p.append(path_fill("M 26 64 L 102 64 L 100 76 Q 64 70 28 76 Z", WHITE))
    p.append(path("M 26 64 L 102 64 L 100 76 Q 64 70 28 76 Z", "none", sw=4))
    # frutas: morango, kiwi, mirtilo
    p.append(circ_fill(46, 56, 10, FAM["vermelho"][0]))
    p.append(circ(46, 56, 10, "none", sw=4))
    p.append(circ_fill(64, 50, 10, FAM["verde"][0]))
    p.append(circ(64, 50, 10, "none", sw=4))
    p.append(circ_fill(64, 50, 4, WHITE))
    p.append(circ_fill(82, 56, 10, FAM["roxo"][0]))
    p.append(circ(82, 56, 10, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 42 danish
def danish():
    o, o_s, o_l = FAM["laranja"]
    p = disc(64, 66, 42, "laranja")
    # cobertura branca em zigue-zague (glace) + cereja central
    p.append(path("M 30 52 Q 42 42 52 52 Q 62 62 72 52 Q 82 42 94 52",
                  "none", sw=6, stroke=WHITE))
    p.append(path("M 34 78 Q 46 70 56 78 Q 66 86 78 78 Q 86 72 94 78",
                  "none", sw=6, stroke=WHITE))
    p.append(circ_fill(64, 66, 9, FAM["vermelho"][0]))
    p.append(circ(64, 66, 9, "none", sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 43 cinnamon-roll
def cinnamon_roll():
    o, o_s, o_l = FAM["laranja"]
    p = disc(64, 66, 42, "laranja")
    # espiral de canela
    p.append(path("M 64 66 A 12 12 0 0 1 76 66 A 22 22 0 0 1 42 66 "
                 "A 32 32 0 0 1 96 66", "none", sw=6, stroke=o_s))
    p.append(path("M 64 66 A 5 5 0 0 1 69 66", "none", sw=5, stroke=o_s))
    # cobertura branca escorrendo -> so um fio de glace no topo
    p.append(path("M 36 40 Q 64 30 92 40", "none", sw=5, stroke=WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 44 sticky-bun
def sticky_bun():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # paozinho grudento com calda escorrendo e nozes
    d = "M 28 66 Q 28 36 64 36 Q 100 36 100 66 Q 100 96 64 96 Q 28 96 28 66 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 28 80 Q 64 96 100 80 Q 96 96 64 96 Q 32 96 28 80 Z", o_s))
    p.append(light_line(40, 46, 54, 40, o_l, sw=8))
    p.append(path(d, "none"))
    # calda
    p.append(path("M 40 44 Q 48 62 44 78", "none", sw=5, stroke=WHITE))
    p.append(path("M 64 40 Q 72 58 68 76", "none", sw=5, stroke=WHITE))
    p.append(path("M 86 44 Q 92 60 88 74", "none", sw=5, stroke=WHITE))
    p.append(circ_fill(64, 66, 6, WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 45 funnel-cake
def funnel_cake():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # bolo de funil: disco rendilhado com acucar
    p.append(circ_fill(64, 70, 44, a))
    p.append(shadow_cap_circle(64, 70, 44, 90, a_s))
    p.append(light_line(40, 50, 52, 40, a_l, sw=8))
    p.append(circ(64, 70, 44, "none"))
    # renda: linhas onduladas entrelacadas (sem aneis concentricos)
    p.append(path("M 30 58 Q 40 48 50 58 Q 60 68 70 58 Q 80 48 90 58 Q 96 62 98 58",
                  "none", sw=5, stroke=WHITE))
    p.append(path("M 30 74 Q 40 64 50 74 Q 60 84 70 74 Q 80 64 90 74 Q 96 78 98 74",
                  "none", sw=5, stroke=WHITE))
    p.append(path("M 34 70 Q 64 58 94 70", "none", sw=4, stroke=WHITE))
    # acucar em po
    p.append(circ_fill(50, 56, 4, WHITE))
    p.append(circ_fill(78, 56, 4, WHITE))
    p.append(circ_fill(64, 84, 4, WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 46 elephant-ear
def elephant_ear():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # orelha de elefante: massa achatada oval com acucar e canela
    d = "M 16 70 Q 16 38 64 38 Q 112 38 112 70 Q 112 102 64 102 Q 16 102 16 70 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 16 84 Q 64 102 112 84 Q 104 102 64 102 Q 24 102 16 84 Z", o_s))
    p.append(light_line(34, 50, 50, 44, o_l, sw=8))
    p.append(path(d, "none"))
    # bolhas da fritura e acucar
    p.append(circ_fill(48, 62, 6, o_l))
    p.append(circ(48, 62, 6, "none", sw=4))
    p.append(circ_fill(80, 62, 6, o_l))
    p.append(circ(80, 62, 6, "none", sw=4))
    p.append(circ_fill(64, 80, 6, WHITE))
    p.append(circ(64, 80, 6, "none", sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 47 ice-cream-sandwich
def ice_cream_sandwich():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # sanduiche de sorvete: biscoito - sorvete - biscoito
    p.append(rect_fill(22, 28, 84, 24, 8, o))
    p.append(rect(22, 28, 84, 24, 8, "none"))
    p.append(rect_fill(22, 76, 84, 24, 8, o))
    p.append(rect_fill(22, 88, 84, 12, 7, o_s))
    p.append(rect(22, 76, 84, 24, 8, "none"))
    p.append(rect_fill(26, 52, 76, 24, 8, WHITE))
    p.append(rect(26, 52, 76, 24, 8, "none", sw=4))
    # gotas de chocolate no biscoito
    p.append(circ_fill(38, 40, 5, OUTLINE))
    p.append(circ_fill(64, 40, 5, OUTLINE))
    p.append(circ_fill(90, 40, 5, OUTLINE))
    p.append(circ_fill(38, 88, 5, OUTLINE))
    p.append(circ_fill(90, 88, 5, OUTLINE))
    # sorvete escorrendo
    p.append(path("M 40 76 Q 40 84 46 84 Q 52 84 52 76", "none", sw=4, stroke=FAM["rosa"][0]))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 48 ice-cream-cone
def ice_cream_cone():
    r, rs, rl = FAM["rosa"]
    p = []
    # casquinha
    p.append(path_fill("M 40 66 L 88 66 L 64 116 Z", FAM["laranja"][0]))
    p.append(path_fill("M 52 92 L 76 92 L 64 116 Z", FAM["laranja"][1]))
    p.append(light_line(48, 74, 56, 84, FAM["laranja"][2], sw=5))
    p.append(path("M 40 66 L 88 66 L 64 116 Z", "none"))
    p.append(line(48, 66, 60, 96, OUTLINE, sw=4))
    p.append(line(80, 66, 68, 96, OUTLINE, sw=4))
    # bolas
    p.append(circ_fill(44, 52, 18, r))
    p.append(circ_fill(84, 52, 18, r))
    p.append(circ_fill(64, 38, 22, rl))
    p.append(light_line(50, 26, 60, 20, WHITE, sw=7))
    p.append(circ(44, 52, 18, "none", sw=4))
    p.append(circ(84, 52, 18, "none", sw=4))
    p.append(circ(64, 38, 22, "none"))
    # cereja
    p.append(circ_fill(64, 16, 8, FAM["vermelho"][0]))
    p.append(circ(64, 16, 8, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 49 sundae
def sundae():
    r, rs, rl = FAM["rosa"]
    p = []
    # taca com bolas, calda e cereja
    p.append(path_fill("M 34 62 L 94 62 L 88 100 L 40 100 Z", WHITE))
    p.append(path_fill("M 40 88 L 88 88 L 88 100 L 40 100 Z", NEUTRAL_MID))
    p.append(path("M 34 62 L 94 62 L 88 100 L 40 100 Z", "none"))
    p.append(line(64, 100, 64, 112, OUTLINE, sw=6))
    p.append(line(48, 112, 80, 112, OUTLINE, sw=6))
    # bolas
    p.append(circ_fill(46, 50, 17, r))
    p.append(circ_fill(82, 50, 17, FAM["verde"][0]))
    p.append(circ_fill(64, 36, 20, rl))
    p.append(circ(46, 50, 17, "none", sw=4))
    p.append(circ(82, 50, 17, "none", sw=4))
    p.append(circ(64, 36, 20, "none"))
    # calda de chocolate escorrendo
    p.append(path("M 50 34 Q 52 44 58 44", "none", sw=4, stroke=FAM["laranja"][1]))
    # cereja
    p.append(circ_fill(64, 16, 8, FAM["vermelho"][0]))
    p.append(circ(64, 16, 8, "none", sw=4))
    p.append(line(64, 8, 70, 12, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 50 banana-split
def banana_split():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # barco com 3 bolas e bananas nas laterais
    p.append(path_fill("M 18 76 L 110 76 L 100 108 L 28 108 Z", WHITE))
    p.append(path_fill("M 28 96 L 100 96 L 100 108 L 28 108 Z", NEUTRAL_MID))
    p.append(path("M 18 76 L 110 76 L 100 108 L 28 108 Z", "none"))
    # bananas
    p.append(path("M 22 76 Q 14 52 34 44", "none", sw=6, stroke=OUTLINE))
    p.append(double_path("M 22 76 Q 14 52 34 44", a, w=10, ow=20))
    p.append(path("M 106 76 Q 114 52 94 44", "none", sw=6, stroke=OUTLINE))
    p.append(double_path("M 106 76 Q 114 52 94 44", a, w=10, ow=20))
    # 3 bolas
    p.append(circ_fill(40, 62, 16, FAM["rosa"][0]))
    p.append(circ(40, 62, 16, "none", sw=4))
    p.append(circ_fill(64, 56, 18, WHITE))
    p.append(circ(64, 56, 18, "none", sw=4))
    p.append(circ_fill(88, 62, 16, FAM["verde"][0]))
    p.append(circ(88, 62, 16, "none", sw=4))
    # cerejas
    p.append(circ_fill(40, 44, 7, FAM["vermelho"][0]))
    p.append(circ(40, 44, 7, "none", sw=4))
    p.append(circ_fill(88, 44, 7, FAM["vermelho"][0]))
    p.append(circ(88, 44, 7, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)


ICONS = [
    ("lollipop", lollipop), ("candy-apple", candy_apple),
    ("cotton-candy", cotton_candy), ("caramel", caramel),
    ("toffee", toffee), ("fudge", fudge), ("nougat", nougat),
    ("marzipan", marzipan), ("praline", praline), ("truffle", truffle),
    ("bonbon", bonbon), ("jellybean", jellybean),
    ("gummy-bear", gummy_bear), ("gummy-worm", gummy_worm),
    ("sour-candy", sour_candy), ("rock-candy", rock_candy),
    ("peppermint", peppermint), ("spearmint", spearmint),
    ("licorice", licorice), ("taffy", taffy), ("bubblegum", bubblegum),
    ("bubble-gum-ball", bubble_gum_ball), ("jawbreaker", jawbreaker),
    ("pop-rocks", pop_rocks), ("candy-bar", candy_bar),
    ("chocolate-bar", chocolate_bar), ("chocolate-cake", chocolate_cake),
    ("red-velvet", red_velvet), ("cheesecake", cheesecake),
    ("pavlova", pavlova), ("meringue", meringue), ("souffle", souffle),
    ("flan", flan), ("creme-brulee", creme_brulee),
    ("rice-pudding", rice_pudding), ("bread-pudding", bread_pudding),
    ("apple-pie", apple_pie), ("cherry-pie", cherry_pie),
    ("pumpkin-pie", pumpkin_pie), ("lemon-tart", lemon_tart),
    ("fruit-tart", fruit_tart), ("danish", danish),
    ("cinnamon-roll", cinnamon_roll), ("sticky-bun", sticky_bun),
    ("funnel-cake", funnel_cake), ("elephant-ear", elephant_ear),
    ("ice-cream-sandwich", ice_cream_sandwich),
    ("ice-cream-cone", ice_cream_cone), ("sundae", sundae),
    ("banana-split", banana_split),
]

if __name__ == "__main__":
    done = sum(1 for name, fn in ICONS if save(name, fn()))
    print(f"{done}/{len(ICONS)} gravados")
