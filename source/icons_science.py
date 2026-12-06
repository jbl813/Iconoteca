#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de CIÊNCIA E LABORATÓRIO (source).
Estilo Pacote 1 Lineal Color, versão APERTADA (objeto 100-112).
Importa o kit de ~/workspace/emojis-p1/kit.py. Gera source/svg/<nome>.svg.
Camadas: base sem traço -> sombra -> luz -> contorno (fill none) ->
detalhes sw=4 -> 1 faísca amarela. Não sobrescreve SVGs existentes.
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print(f"PULADO (já existe): {name}")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

def circle_icon(fill, shadow, light):
    """Círculo apertado r=52 + sombra (calota) + luz + contorno."""
    return [circ_fill(64, 64, 52, fill),
            shadow_cap_circle(64, 64, 52, 84, shadow),
            light_line(34, 42, 50, 28, light, sw=10),
            circ(64, 64, 52, "none")]

def ellipse_path(cx, cy, rx, ry, deg, n=28):
    """Elipse rotacionada como path (fill none, p/ órbitas)."""
    pts = []
    a = math.radians(deg)
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        xr = x * math.cos(a) - y * math.sin(a)
        yr = x * math.sin(a) + y * math.cos(a)
        pts.append((round(cx + xr, 1), round(cy + yr, 1)))
    return "M " + " L ".join(f"{x} {y}" for x, y in pts) + " Z"

def ring_sector(cx, cy, ro, ri, a0, a1):
    """Setor de anel entre os ângulos a0..a1 (graus, sentido horário em SVG)."""
    r0, r1 = math.radians(a0), math.radians(a1)
    x0, y0 = round(cx + ro * math.cos(r0), 1), round(cy + ro * math.sin(r0), 1)
    x1, y1 = round(cx + ro * math.cos(r1), 1), round(cy + ro * math.sin(r1), 1)
    x2, y2 = round(cx + ri * math.cos(r1), 1), round(cy + ri * math.sin(r1), 1)
    x3, y3 = round(cx + ri * math.cos(r0), 1), round(cy + ri * math.sin(r0), 1)
    large = 1 if (a1 - a0) > 180 else 0
    return (f"M {x0} {y0} A {ro} {ro} 0 {large} 1 {x1} {y1} "
            f"L {x2} {y2} A {ri} {ri} 0 {large} 0 {x3} {y3} Z")

def sine_strand(cx, amp, y0, y1, phase):
    """Fita senoidal vertical (2 ondas) p/ hélice de DNA; devolve pontos."""
    pts = []
    for i in range(25):
        y = y0 + (y1 - y0) * i / 24
        x = cx + amp * math.sin(2 * math.pi * (y - y0) / (y1 - y0) * 2 + phase)
        pts.append(f"{round(x, 1)},{round(y, 1)}")
    return " ".join(pts)

# ---------------------------------------------------------------- 1 microscope
def microscope():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # base trapezoidal
    p.append(path_fill("M 16 106 H 112 L 102 92 H 26 Z", NEUTRAL_MID))
    p.append(path_fill("M 16 100 H 112 L 110 106 H 18 Z", NEUTRAL_DARK))
    p.append(path("M 16 106 H 112 L 102 92 H 26 Z", "none"))
    # coluna
    p.append(rect_fill(58, 44, 12, 52, 6, b))
    p.append(rect(58, 44, 12, 52, 6, "none"))
    # mesa (stage)
    p.append(rect(28, 80, 72, 10, 5, c))
    # tubo inclinado + ocular + objetiva
    p.append(polygon("70,28 82,20 106,54 96,64", b))
    p.append(polygon("64,32 72,24 80,30 74,38", NEUTRAL_DARK))
    p.append(polygon("96,62 106,56 112,66 104,72", c))
    p.append(light_line(76, 30, 88, 44, bl, sw=6))
    # botão de foco
    p.append(circ(52, 62, 6, NEUTRAL_LIGHT))
    p.append(spark(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 test-tube
def test_tube():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(46, 14, 36, 92, 16, c))
    p.append(rect_fill(46, 88, 36, 18, 12, cs))
    p.append(rect_fill(50, 62, 28, 40, 12, b))
    p.append(light_line(54, 22, 54, 44, cl, sw=6))
    p.append(rect(46, 14, 36, 92, 16, "none"))
    p.append(line(42, 14, 86, 14, OUTLINE, sw=6))
    p.append(circ_fill(60, 84, 4, WHITE))
    p.append(circ_fill(70, 72, 3, WHITE))
    p.append(spark(106, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 flask
def flask():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 52 42 L 20 96 Q 16 108 30 108 H 98 Q 112 108 108 96 L 76 42 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 36 76 L 92 76 L 100 96 Q 104 108 92 108 H 36 "
                       "Q 24 108 28 96 Z", b))
    p.append(path_fill("M 28 98 Q 26 108 36 108 H 92 Q 102 108 100 98 "
                       "L 98 94 H 30 Z", bs))
    p.append(path(d, "none"))
    p.append(rect_fill(52, 12, 24, 32, 6, c))
    p.append(rect(52, 12, 24, 32, 6, "none"))
    p.append(line(48, 12, 80, 12, OUTLINE, sw=6))
    p.append(light_line(58, 18, 58, 36, cl, sw=6))
    p.append(circ_fill(56, 90, 4, WHITE))
    p.append(circ_fill(70, 96, 3, WHITE))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 4 beaker
def beaker():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(30, 28, 68, 80, 8, c))
    p.append(rect_fill(30, 94, 68, 14, 7, cs))
    p.append(rect_fill(34, 62, 60, 42, 6, g))
    p.append(polygon("98,28 112,40 98,46", c))
    p.append(light_line(38, 36, 38, 54, cl, sw=6))
    p.append(rect(30, 28, 68, 80, 8, "none"))
    p.append(line(38, 42, 48, 42, OUTLINE, sw=4))
    p.append(line(38, 54, 48, 54, OUTLINE, sw=4))
    p.append(circ_fill(58, 84, 4, WHITE))
    p.append(circ_fill(76, 92, 3, WHITE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 petri-dish
def petri_dish():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(ellipse(64, 82, 50, 20, c))
    p.append(ellipse(64, 68, 50, 18, NEUTRAL_LIGHT))
    p.append(light_line(30, 60, 46, 56, WHITE, sw=6))
    p.append(circ_fill(48, 66, 6, g))
    p.append(circ_fill(70, 62, 5, r))
    p.append(circ_fill(84, 72, 4, g))
    p.append(circ_fill(58, 74, 3, r))
    p.append(spark(110, 20, 7))
    return "".join(p)

def ellipse(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

# ---------------------------------------------------------------- 6 pipette
def pipette():
    r, rs, rl = FAM["roxo"]
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    # bulbo
    p.append(circ_fill(44, 40, 16, r))
    p.append(circ(44, 40, 16, "none"))
    p.append(light_line(36, 32, 42, 26, rl, sw=5))
    # haste diagonal
    p.append(polygon("50,50 60,40 94,82 86,90", c))
    p.append(polygon("86,90 94,82 102,92 96,100", b))
    # gota maior na ponta
    p.append(path("M 100 96 Q 112 110 100 118 Q 88 110 100 96 Z", b))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 7 bunsen-burner
def bunsen_burner():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # chama
    p.append(path("M 64 10 Q 78 28 64 46 Q 50 28 64 10 Z", a))
    p.append(path("M 64 24 Q 72 34 64 44 Q 56 34 64 24 Z", o, sw=4))
    # tubo
    p.append(rect_fill(56, 46, 16, 58, 6, b))
    p.append(rect_fill(56, 90, 16, 14, 6, bs))
    p.append(rect_fill(52, 60, 24, 12, 4, c))
    p.append(light_line(62, 52, 62, 70, bl, sw=5))
    p.append(rect(56, 46, 16, 58, 6, "none"))
    p.append(rect(52, 60, 24, 12, 4, "none"))
    # base
    p.append(rect(36, 100, 56, 10, 5, NEUTRAL_DARK))
    p.append(line(92, 96, 108, 96, OUTLINE, sw=5))
    p.append(spark(106, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 atom
def atom():
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    # órbitas (3 elipses rotacionadas)
    p.append(path(ellipse_path(64, 64, 50, 20, 0), "none", sw=4))
    p.append(path(ellipse_path(64, 64, 50, 20, 60), "none", sw=4))
    p.append(path(ellipse_path(64, 64, 50, 20, 120), "none", sw=4))
    # núcleo
    p.append(circ_fill(64, 64, 13, v))
    p.append(circ(64, 64, 13, "none"))
    p.append(circ_fill(60, 60, 3, WHITE))
    # elétrons nas órbitas
    p.append(circ_fill(114, 64, 6, c))
    p.append(circ(114, 64, 6, "none", sw=4))
    p.append(circ_fill(39, 42, 6, c))
    p.append(circ(39, 42, 6, "none", sw=4))
    p.append(circ_fill(39, 86, 6, c))
    p.append(circ(39, 86, 6, "none", sw=4))
    p.append(spark(106, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 molecule
def molecule():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    c, cs, cl = FAM["ciano"]
    p = []
    # ligações
    p.append(line(64, 64, 32, 36, OUTLINE, sw=6))
    p.append(line(64, 64, 96, 36, OUTLINE, sw=6))
    p.append(line(64, 64, 64, 100, OUTLINE, sw=6))
    # átomos
    p.append(circ_fill(64, 64, 19, b))
    p.append(circ(64, 64, 19, "none"))
    p.append(circ_fill(30, 34, 13, g))
    p.append(circ(30, 34, 13, "none"))
    p.append(circ_fill(98, 34, 13, r))
    p.append(circ(98, 34, 13, "none"))
    p.append(circ_fill(64, 102, 13, c))
    p.append(circ(64, 102, 13, "none"))
    p.append(circ_fill(58, 58, 4, WHITE))
    p.append(circ_fill(26, 30, 3, WHITE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 gene
def gene():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    p = []
    # degraus da hélice (onde as fitas estão mais afastadas)
    for y in (26, 52, 76, 102):
        p.append(line(44, y, 84, y, OUTLINE, sw=4))
    # duas fitas senoidais
    p.append(polyline(sine_strand(64, 20, 14, 114, 0), b, 6))
    p.append(polyline(sine_strand(64, 20, 14, 114, math.pi), r, 6))
    p.append(spark(108, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 chromosome
def chromosome():
    r, rs, rl = FAM["roxo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("40,14 56,14 88,114 72,114", r))
    p.append(polygon("88,14 72,14 40,114 56,114", b))
    p.append(circ_fill(64, 64, 10, WHITE))
    p.append(circ(64, 64, 10, "none", sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 cell
def cell():
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    p = []
    d = ("M 30 46 Q 22 76 44 96 Q 66 114 92 100 Q 114 84 104 56 "
         "Q 94 26 64 24 Q 40 24 30 46 Z")
    p.append(path_fill(d, g))
    p.append(path_fill("M 44 96 Q 66 114 92 100 Q 104 92 106 80 L 40 80 "
                       "Q 36 88 44 96 Z", gs))
    p.append(light_line(40, 40, 54, 30, gl, sw=7))
    p.append(path(d, "none"))
    # núcleo + organelas
    p.append(circ(66, 64, 18, r))
    p.append(circ_fill(66, 64, 6, r))
    p.append(circ_fill(44, 72, 4, rl))
    p.append(circ_fill(88, 44, 4, rl))
    p.append(circ_fill(84, 82, 3, rl))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 bacteria
def bacteria():
    g, gs, gl = FAM["verde"]
    p = []
    # corpo em bastão diagonal
    d = ("M 34 84 L 76 42 Q 86 32 94 40 Q 102 48 92 58 L 50 100 "
         "Q 40 110 32 102 Q 24 94 34 84 Z")
    p.append(path_fill(d, g))
    p.append(path_fill("M 50 100 Q 40 110 32 102 Q 26 96 32 88 L 44 96 "
                       "Q 50 102 50 100 Z", gs))
    p.append(light_line(44, 76, 58, 62, gl, sw=6))
    p.append(path(d, "none"))
    # flagelos
    p.append(path("M 92 42 Q 106 32 112 18", "none", sw=4))
    p.append(path("M 96 50 Q 110 46 118 36", "none", sw=4))
    p.append(path("M 88 36 Q 98 22 100 12", "none", sw=4))
    # pontos internos
    p.append(circ_fill(58, 76, 4, OUTLINE))
    p.append(circ_fill(70, 64, 4, OUTLINE))
    p.append(circ_fill(46, 88, 3, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 virus
def virus():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["roxo"]
    p = []
    # espinhos
    for deg in range(0, 360, 45):
        a = math.radians(deg)
        x1, y1 = 64 + 32 * math.cos(a), 64 + 32 * math.sin(a)
        x2, y2 = 64 + 46 * math.cos(a), 64 + 46 * math.sin(a)
        p.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1),
                      OUTLINE, sw=5))
        p.append(circ_fill(round(x2, 1), round(y2, 1), 5, v))
        p.append(circ(round(x2, 1), round(y2, 1), 5, "none", sw=4))
    # corpo
    p.append(circ_fill(64, 64, 34, g))
    p.append(shadow_cap_circle(64, 64, 34, 80, gs))
    p.append(light_line(44, 44, 56, 34, gl, sw=7))
    p.append(circ(64, 64, 34, "none"))
    p.append(circ_fill(52, 56, 5, r))
    p.append(circ_fill(76, 70, 5, r))
    p.append(circ_fill(68, 48, 4, r))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 vaccine
def vaccine():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    p = []
    # frasco
    p.append(rect_fill(20, 76, 34, 32, 8, c))
    p.append(rect_fill(20, 96, 34, 12, 7, cs))
    p.append(rect_fill(24, 90, 26, 14, 5, b))
    p.append(rect(20, 76, 34, 32, 8, "none"))
    p.append(rect_fill(28, 64, 18, 14, 4, r))
    p.append(rect(28, 64, 18, 14, 4, "none"))
    # seringa diagonal
    p.append(polygon("62,68 94,36 104,46 72,78", b))
    p.append(light_line(70, 62, 84, 48, bl, sw=5))
    p.append(line(78, 58, 86, 66, OUTLINE, sw=4))
    # agulha
    p.append(line(64, 70, 50, 84, OUTLINE, sw=4))
    # êmbolo
    p.append(line(98, 42, 112, 28, OUTLINE, sw=6))
    p.append(line(104, 22, 116, 34, OUTLINE, sw=6))
    p.append(spark(108, 96, 7))
    return "".join(p)

# ---------------------------------------------------------------- 16 dropper
def dropper():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    p = []
    # frasco
    p.append(rect_fill(40, 62, 48, 46, 10, c))
    p.append(rect_fill(40, 94, 48, 14, 8, cs))
    p.append(rect_fill(44, 82, 40, 22, 7, b))
    p.append(rect(40, 62, 48, 46, 10, "none"))
    # gargalo + bulbo
    p.append(rect_fill(54, 48, 20, 16, 4, NEUTRAL_MID))
    p.append(rect(54, 48, 20, 16, 4, "none"))
    p.append(circ_fill(64, 34, 14, r))
    p.append(circ(64, 34, 14, "none"))
    p.append(light_line(56, 28, 62, 22, rl, sw=5))
    # pipeta interna
    p.append(line(64, 48, 64, 96, OUTLINE, sw=4))
    # gota ao lado
    p.append(path("M 106 88 Q 114 98 106 104 Q 98 98 106 88 Z", b))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 lab-coat
def lab_coat():
    p = []
    d = "M 44 14 L 84 14 L 108 32 L 112 108 L 16 108 L 20 32 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 16 96 L 112 96 L 112 108 L 16 108 Z", NEUTRAL_MID))
    p.append(light_line(30, 26, 40, 26, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # gola em V
    p.append(polygon("44,14 64,42 84,14 76,10 52,10", NEUTRAL_MID))
    p.append(line(44, 14, 64, 42, OUTLINE, sw=4))
    p.append(line(84, 14, 64, 42, OUTLINE, sw=4))
    # botões
    p.append(circ_fill(64, 62, 4, OUTLINE))
    p.append(circ_fill(64, 82, 4, OUTLINE))
    # bolsos
    p.append(rect(28, 82, 20, 16, 4, NEUTRAL_LIGHT))
    p.append(rect(80, 82, 20, 16, 4, NEUTRAL_LIGHT))
    # mangas
    p.append(line(22, 40, 34, 48, OUTLINE, sw=4))
    p.append(line(106, 40, 94, 48, OUTLINE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 safety-goggles
def safety_goggles():
    c, cs, cl = FAM["ciano"]
    p = []
    # lentes
    p.append(rect_fill(14, 48, 44, 34, 14, c))
    p.append(rect_fill(14, 70, 44, 12, 8, cs))
    p.append(rect_fill(70, 48, 44, 34, 14, c))
    p.append(rect_fill(70, 70, 44, 12, 8, cs))
    p.append(light_line(22, 56, 32, 56, cl, sw=6))
    p.append(light_line(78, 56, 88, 56, cl, sw=6))
    p.append(rect(14, 48, 44, 34, 14, "none"))
    p.append(rect(70, 48, 44, 34, 14, "none"))
    # ponte + tiras
    p.append(line(58, 62, 70, 62, OUTLINE, sw=6))
    p.append(line(14, 62, 8, 56, OUTLINE, sw=6))
    p.append(line(114, 62, 120, 56, OUTLINE, sw=6))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 gloves
def gloves():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    d = ("M 46 108 V 66 Q 46 56 52 52 V 40 Q 52 30 58 30 Q 64 30 64 40 "
         "V 34 Q 64 24 70 24 Q 76 24 76 34 V 32 Q 76 22 82 22 Q 88 22 88 32 "
         "V 52 Q 88 58 92 60 Q 100 66 96 80 Q 92 96 80 104 Q 70 110 60 108 Z")
    p.append(path_fill(d, a))
    p.append(path_fill("M 46 96 Q 50 106 60 108 Q 70 110 80 104 Q 88 100 92 92 "
                       "L 46 92 Z", a_s))
    p.append(light_line(52, 44, 52, 62, a_l, sw=5))
    p.append(path(d, "none"))
    # punho
    p.append(rect(42, 98, 52, 14, 6, b))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 telescope
def telescope():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # tubo cônico
    p.append(polygon("22,42 84,26 92,44 30,60", b))
    p.append(polygon("22,42 30,60 38,58 30,40", bs))
    p.append(light_line(32, 44, 52, 38, bl, sw=5))
    # objetiva + ocular
    p.append(line(22, 42, 30, 60, OUTLINE, sw=6))
    p.append(rect_fill(88, 30, 14, 12, 4, NEUTRAL_DARK))
    p.append(rect(88, 30, 14, 12, 4, "none"))
    # montagem + tripé
    p.append(line(58, 52, 58, 66, OUTLINE, sw=6))
    p.append(line(58, 66, 36, 108, OUTLINE, sw=6))
    p.append(line(58, 66, 80, 108, OUTLINE, sw=6))
    p.append(line(58, 66, 58, 108, OUTLINE, sw=6))
    p.append(spark(108, 16, 7))
    p.append(circ_fill(104, 66, 3, a))
    return "".join(p)

# ---------------------------------------------------------------- 21 compass
def compass():
    b, bs, bl = FAM["azul"]
    p = []
    # pernas
    p.append(double_line(64, 24, 36, 100, b, w=9, ow=19))
    p.append(double_line(64, 24, 92, 100, b, w=9, ow=19))
    # arco entre as pernas
    p.append(path("M 46 76 A 26 26 0 0 0 82 76", "none", sw=4))
    # dobradiça
    p.append(circ_fill(64, 20, 9, NEUTRAL_DARK))
    p.append(circ(64, 20, 9, "none"))
    # pontas: agulha e lápis
    p.append(polygon("36,100 30,114 42,112", NEUTRAL_DARK))
    p.append(polygon("92,100 86,112 98,114", bl))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 protractor
def protractor():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 14 84 A 50 50 0 0 1 114 84 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 14 84 L 114 84 L 114 76 L 14 76 Z", a_s))
    p.append(light_line(26, 56, 38, 44, a_l, sw=6))
    p.append(path(d, "none"))
    # marcações
    for (x1, y1, x2, y2) in [(64, 34, 64, 44), (99, 49, 93, 55),
                             (29, 49, 35, 55), (107, 59, 100, 63),
                             (21, 59, 28, 63)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    p.append(circ_fill(64, 84, 5, OUTLINE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 abacus
def abacus():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect(16, 20, 96, 88, 10, o))
    p.append(rect_fill(26, 30, 76, 68, 6, WHITE))
    p.append(rect(26, 30, 76, 68, 6, "none"))
    # hastes
    for x in (40, 56, 72, 88):
        p.append(line(x, 34, x, 94, OUTLINE, sw=4))
    # contas (algumas em cima, outras embaixo)
    p.append(rect_fill(34, 38, 12, 10, 5, b))
    p.append(rect_fill(34, 50, 12, 10, 5, b))
    p.append(rect_fill(50, 38, 12, 10, 5, g))
    p.append(rect_fill(50, 76, 12, 10, 5, g))
    p.append(rect_fill(66, 62, 12, 10, 5, r))
    p.append(rect_fill(66, 74, 12, 10, 5, r))
    p.append(rect_fill(82, 38, 12, 10, 5, a))
    p.append(rect_fill(82, 80, 12, 10, 5, a))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 periodic-table
def periodic_table():
    cols = [FAM["azul"][0], FAM["verde"][0], FAM["amarelo"][0],
            FAM["roxo"][0], FAM["ciano"][0]]
    p = []
    p.append(rect(14, 22, 100, 84, 8, WHITE))
    # grade 5 x 4; algumas células vazias (brancas)
    empty = {(0, 3), (1, 3), (1, 4), (2, 3), (2, 4)}
    for r in range(4):
        for c in range(5):
            x, y = 18 + c * 19, 26 + r * 19
            fill = WHITE if (r, c) in empty else cols[(r + c) % 5]
            p.append(rect_fill(x, y, 17, 17, 3, fill))
            p.append(rect(x, y, 17, 17, 3, "none", sw=4))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 proton
def proton():
    v, vs, vl = FAM["vermelho"]
    p = circle_icon(v, vs, vl)
    p.append(line(64, 40, 64, 88, WHITE, sw=12))
    p.append(line(40, 64, 88, 64, WHITE, sw=12))
    p.append(spark(106, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 neutron
def neutron():
    p = circle_icon(NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(circ(64, 64, 30, NEUTRAL_DARK, sw=4))
    p.append(circ_fill(64, 64, 8, OUTLINE))
    p.append(spark(106, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 27 electron
def electron():
    b, bs, bl = FAM["azul"]
    p = circle_icon(b, bs, bl)
    p.append(line(40, 64, 88, 64, WHITE, sw=12))
    p.append(spark(106, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 28 orbit
def orbit():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # órbita inclinada
    p.append(path(ellipse_path(64, 64, 50, 20, -25), "none", sw=4))
    # sol
    p.append(circ_fill(40, 46, 13, a))
    p.append(circ(40, 46, 13, "none"))
    p.append(circ_fill(36, 42, 3, WHITE))
    # planeta na órbita
    p.append(circ_fill(94, 84, 10, b))
    p.append(circ(94, 84, 10, "none", sw=4))
    # lua pequena
    p.append(circ_fill(104, 68, 4, NEUTRAL_MID))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 29 barometer
def barometer():
    p = []
    p.append(circ_fill(64, 56, 44, WHITE))
    p.append(shadow_cap_circle(64, 56, 44, 76, NEUTRAL_MID))
    p.append(light_line(36, 36, 48, 26, WHITE, sw=8))
    p.append(circ(64, 56, 44, "none"))
    # marcações
    for deg in (210, 180, 150, 120, 90, 60, 30):
        a = math.radians(deg)
        x1, y1 = 64 + 34 * math.cos(a), 56 + 34 * math.sin(a)
        x2, y2 = 64 + 40 * math.cos(a), 56 + 40 * math.sin(a)
        p.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1),
                      OUTLINE, sw=4))
    # agulha
    v, vs, vl = FAM["vermelho"]
    p.append(line(64, 56, 88, 38, v, sw=6))
    p.append(circ_fill(64, 56, 6, OUTLINE))
    # base
    p.append(rect(40, 100, 48, 8, 4, NEUTRAL_DARK))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 30 anemometer
def anemometer():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # braços + copos maiores
    for deg in (270, 30, 150):
        a = math.radians(deg)
        x, y = 64 + 30 * math.cos(a), 48 + 30 * math.sin(a)
        p.append(line(64, 48, round(x, 1), round(y, 1), OUTLINE, sw=6))
        p.append(circ_fill(round(x, 1), round(y, 1), 11, c))
        p.append(circ(round(x, 1), round(y, 1), 11, "none", sw=4))
    # haste + base
    p.append(rect_fill(60, 56, 8, 48, 4, NEUTRAL_DARK))
    p.append(rect(60, 56, 8, 48, 4, "none"))
    p.append(rect(40, 102, 48, 8, 4, NEUTRAL_DARK))
    # cubo central
    p.append(circ_fill(64, 48, 10, v))
    p.append(circ(64, 48, 10, "none"))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 31 rain-gauge
def rain_gauge():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    # funil
    p.append(polygon("30,14 98,14 78,40 50,40", c))
    p.append(light_line(38, 20, 50, 20, cl, sw=5))
    # tubo
    p.append(rect_fill(50, 40, 28, 66, 6, NEUTRAL_LIGHT))
    p.append(rect_fill(54, 72, 20, 30, 5, b))
    p.append(rect(50, 40, 28, 66, 6, "none"))
    # marcações
    for y in (52, 64, 76, 88):
        p.append(line(54, y, 62, y, OUTLINE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 32 seismograph
def seismograph():
    v, vs, vl = FAM["vermelho"]
    p = []
    # caixa
    p.append(rect_fill(16, 74, 96, 34, 8, NEUTRAL_MID))
    p.append(rect_fill(16, 96, 96, 12, 7, NEUTRAL_DARK))
    p.append(rect(16, 74, 96, 34, 8, "none"))
    # tambor de papel
    p.append(rect_fill(24, 82, 44, 18, 6, WHITE))
    p.append(rect(24, 82, 44, 18, 6, "none"))
    # traço sísmico
    p.append(polyline("26,91 34,85 42,95 50,83 58,94 66,89", v, 4))
    # rolo de papel
    p.append(rect_fill(76, 80, 28, 22, 4, WHITE))
    p.append(rect(76, 80, 28, 22, 4, "none"))
    # agulha
    p.append(line(64, 56, 64, 92, OUTLINE, sw=4))
    p.append(circ_fill(64, 56, 5, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 fossil
def fossil():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(circ_fill(64, 64, 48, o))
    p.append(shadow_cap_circle(64, 64, 48, 84, o_s))
    p.append(light_line(36, 40, 50, 28, o_l, sw=8))
    p.append(circ(64, 64, 48, "none"))
    # espiral da amonite
    d = ("M 58 64 A 6 6 0 1 1 70 64 A 12 12 0 1 1 46 64 "
         "A 20 20 0 1 1 86 64 A 28 28 0 1 1 36 64")
    p.append(path(d, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 34 bone
def bone():
    p = []
    d = ("M 30 52 Q 22 52 22 60 Q 22 66 28 68 Q 22 70 22 76 Q 22 84 30 84 "
         "Q 38 84 38 76 L 90 76 Q 90 84 98 84 Q 106 84 106 76 Q 106 70 "
         "100 68 Q 106 66 106 60 Q 106 52 98 52 Q 90 52 90 60 L 38 60 "
         "Q 38 52 30 52 Z")
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 22 74 Q 22 84 30 84 Q 38 84 38 76 L 90 76 "
                       "Q 90 84 98 84 Q 106 84 106 74 L 22 74 Z", NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(line(56, 60, 70, 70, OUTLINE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 35 skull
def skull():
    p = []
    d = ("M 64 14 A 36 36 0 0 1 88 42 V 64 Q 88 78 78 78 H 76 V 96 "
         "Q 76 106 66 106 H 62 Q 52 106 52 96 V 78 H 50 Q 40 78 40 64 "
         "V 42 A 36 36 0 0 1 64 14 Z")
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 52 88 H 76 V 96 Q 76 106 66 106 H 62 Q 52 106 52 96 Z",
                       NEUTRAL_MID))
    p.append(light_line(40, 30, 50, 22, WHITE, sw=6))
    p.append(path(d, "none"))
    # olhos + nariz + dentes
    p.append(circ_fill(50, 50, 7, OUTLINE))
    p.append(circ_fill(78, 50, 7, OUTLINE))
    p.append(polygon("64,60 58,72 70,72", OUTLINE))
    p.append(line(56, 84, 56, 98, OUTLINE, sw=4))
    p.append(line(64, 84, 64, 98, OUTLINE, sw=4))
    p.append(line(72, 84, 72, 98, OUTLINE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 skeleton
def skeleton():
    p = []
    # crânio
    p.append(circ_fill(64, 24, 14, WHITE))
    p.append(circ(64, 24, 14, "none"))
    p.append(circ_fill(58, 22, 3, OUTLINE))
    p.append(circ_fill(70, 22, 3, OUTLINE))
    # coluna
    p.append(line(64, 40, 64, 94, OUTLINE, sw=6))
    # costelas
    for y0, y1 in ((52, 46), (64, 58), (76, 70)):
        p.append(path(f"M 42 {y0} Q 64 {y1} 86 {y0}", "none", sw=4))
    # braços e pernas
    p.append(line(52, 48, 30, 82, OUTLINE, sw=6))
    p.append(line(76, 48, 98, 82, OUTLINE, sw=6))
    p.append(line(58, 94, 48, 112, OUTLINE, sw=6))
    p.append(line(70, 94, 80, 112, OUTLINE, sw=6))
    # pelve
    p.append(polygon("54,90 74,90 70,100 58,100", WHITE))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 37 neuron
def neuron():
    r, rs, rl = FAM["roxo"]
    p = []
    # dendritos
    for (x1, y1, x2, y2) in [(38, 46, 20, 32), (40, 64, 20, 78),
                             (42, 42, 32, 20), (58, 40, 74, 22)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
        p.append(circ_fill(x2, y2, 4, r))
    # corpo celular
    p.append(circ_fill(52, 58, 20, r))
    p.append(shadow_cap_circle(52, 58, 20, 68, rs))
    p.append(light_line(40, 48, 48, 40, rl, sw=6))
    p.append(circ(52, 58, 20, "none"))
    p.append(circ_fill(52, 58, 7, WHITE))
    # axônio
    p.append(path("M 70 64 Q 92 70 96 88 Q 98 100 92 108", "none", sw=5))
    p.append(line(92, 108, 82, 116, OUTLINE, sw=4))
    p.append(line(92, 108, 102, 116, OUTLINE, sw=4))
    p.append(circ_fill(82, 116, 3, r))
    p.append(circ_fill(102, 116, 3, r))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 heart-monitor
def heart_monitor():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # monitor
    p.append(rect_fill(16, 22, 96, 64, 10, NEUTRAL_DARK))
    p.append(rect_fill(24, 30, 80, 48, 6, gl))
    p.append(light_line(30, 36, 44, 36, WHITE, sw=5))
    p.append(rect(16, 22, 96, 64, 10, "none"))
    p.append(rect(24, 30, 80, 48, 6, "none"))
    # ECG
    p.append(polyline("26,56 42,56 50,38 58,72 66,50 74,56 102,56", v, 5))
    # suporte
    p.append(line(64, 86, 64, 100, OUTLINE, sw=6))
    p.append(line(44, 104, 84, 104, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 39 x-ray
def x_ray():
    p = []
    p.append(rect_fill(30, 14, 68, 100, 8, NEUTRAL_DARK))
    p.append(rect_fill(30, 100, 68, 14, 7, "#8A97B1"))
    p.append(light_line(38, 22, 50, 22, WHITE, sw=5))
    p.append(rect(30, 14, 68, 100, 8, "none"))
    # coluna + costelas em branco
    p.append(line(64, 28, 64, 96, WHITE, sw=4))
    for y0, y1 in ((38, 30), (52, 44), (66, 58), (80, 72)):
        p.append(path(f"M 44 {y0} Q 64 {y1} 84 {y0}", "none", sw=4, stroke=WHITE))
    # marcas de canto do filme
    p.append(line(36, 20, 44, 20, WHITE, sw=4))
    p.append(line(36, 20, 36, 28, WHITE, sw=4))
    p.append(line(92, 20, 84, 20, WHITE, sw=4))
    p.append(line(92, 20, 92, 28, WHITE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 40 graduated-cylinder
def graduated_cylinder():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(44, 16, 40, 96, 6, c))
    p.append(rect_fill(44, 96, 40, 16, 5, cs))
    p.append(rect_fill(48, 60, 32, 48, 4, b))
    p.append(light_line(50, 22, 50, 44, cl, sw=5))
    p.append(rect(44, 16, 40, 96, 6, "none"))
    for y in (32, 48, 76, 92):
        p.append(line(48, y, 58, y, OUTLINE, sw=4))
    p.append(rect(34, 108, 60, 8, 4, NEUTRAL_DARK))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 mortar-pestle
def mortar_pestle():
    c, cs, cl = FAM["ciano"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pilão (atrás da borda do almofariz)
    p.append(double_line(78, 18, 100, 50, o, w=10, ow=20))
    # almofariz
    d = "M 24 54 H 104 Q 100 96 64 96 Q 28 96 24 54 Z"
    p.append(path_fill(d, c))
    p.append(path_fill("M 28 82 Q 36 94 64 94 Q 92 94 100 82 Q 96 96 64 96 "
                       "Q 32 96 28 82 Z", cs))
    p.append(light_line(32, 60, 44, 60, cl, sw=5))
    p.append(path(d, "none"))
    p.append(line(20, 54, 108, 54, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 42 crucible
def crucible():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # cadinho
    d = "M 40 44 H 88 L 80 96 Q 78 104 64 104 Q 50 104 48 96 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 48 96 Q 50 104 64 104 Q 78 104 80 96 L 79 90 "
                       "Q 64 98 49 90 Z", o_s))
    p.append(light_line(48, 52, 58, 52, o_l, sw=5))
    p.append(path(d, "none"))
    # tampa + botão
    p.append(rect(36, 32, 56, 12, 6, NEUTRAL_DARK))
    p.append(rect_fill(58, 22, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(58, 22, 12, 10, 5, "none"))
    # tripé + chama
    p.append(line(52, 104, 44, 118, OUTLINE, sw=5))
    p.append(line(76, 104, 84, 118, OUTLINE, sw=5))
    p.append(path("M 64 108 Q 71 116 64 122 Q 57 116 64 108 Z",
                  FAM["amarelo"][0], sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 43 retort
def retort():
    c, cs, cl = FAM["ciano"]
    p = []
    # pescoço curvo, mais longo e voltado para baixo
    p.append(double_path("M 70 64 Q 100 32 110 40 Q 118 48 108 60 L 98 72",
                         c, w=12, ow=22))
    # balão redondo
    p.append(circ_fill(48, 84, 28, c))
    p.append(shadow_cap_circle(48, 84, 28, 96, cs))
    p.append(light_line(30, 70, 40, 60, cl, sw=6))
    p.append(circ(48, 84, 28, "none"))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 44 evaporating-dish
def evaporating_dish():
    b, bs, bl = FAM["azul"]
    p = []
    # suporte (haste + base + anel)
    p.append(line(20, 36, 20, 112, OUTLINE, sw=6))
    p.append(line(12, 112, 36, 112, OUTLINE, sw=6))
    p.append(line(20, 58, 104, 58, OUTLINE, sw=5))
    # chama
    p.append(path("M 64 88 Q 72 98 64 106 Q 56 98 64 88 Z",
                  FAM["amarelo"][0], sw=4))
    # cápsula
    d = "M 24 52 H 104 Q 100 84 64 84 Q 28 84 24 52 Z"
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 32 58 H 96 Q 92 76 64 76 Q 36 76 32 58 Z", b))
    p.append(path(d, "none"))
    p.append(line(20, 52, 108, 52, OUTLINE, sw=6))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 45 test-tube-rack
def test_tube_rack():
    o, o_s, o_l = FAM["laranja"]
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    p = []
    # tubos (atrás da barra superior)
    for x, col in ((30, b), (56, g), (82, r)):
        p.append(rect_fill(x, 20, 16, 66, 8, c))
        p.append(rect_fill(x + 3, 58, 10, 24, 5, col))
        p.append(rect(x, 20, 16, 66, 8, "none"))
    # estrutura
    p.append(rect(18, 44, 92, 10, 5, o))
    p.append(rect(18, 88, 92, 10, 5, o))
    p.append(line(24, 54, 24, 108, OUTLINE, sw=6))
    p.append(line(104, 54, 104, 108, OUTLINE, sw=6))
    p.append(line(18, 108, 110, 108, OUTLINE, sw=6))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 lab-bench
def lab_bench():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    p = []
    # vidraria maior sobre a bancada
    p.append(polygon("30,72 22,52 48,52 40,72", c))
    p.append(line(30, 44, 40, 44, OUTLINE, sw=5))
    p.append(rect(56, 48, 24, 24, 4, g))
    p.append(rect_fill(59, 60, 18, 9, 3, gl))
    p.append(rect(90, 42, 14, 30, 6, r))
    # bancada
    p.append(rect(14, 72, 100, 10, 5, NEUTRAL_DARK))
    p.append(line(24, 82, 24, 112, OUTLINE, sw=6))
    p.append(line(104, 82, 104, 112, OUTLINE, sw=6))
    p.append(rect(20, 92, 88, 8, 4, NEUTRAL_MID))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 fume-hood
def fume_hood():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    # exaustor + corpo
    p.append(rect_fill(48, 8, 32, 10, 5, NEUTRAL_DARK))
    p.append(rect(48, 8, 32, 10, 5, "none"))
    p.append(rect_fill(20, 16, 88, 96, 8, NEUTRAL_LIGHT))
    p.append(rect_fill(20, 100, 88, 12, 7, NEUTRAL_MID))
    p.append(rect(20, 16, 88, 96, 8, "none"))
    # janela com vidraria dentro
    p.append(rect_fill(30, 34, 68, 52, 6, c))
    p.append(polygon("52,78 46,64 62,64 58,78", b))
    p.append(rect_fill(72, 62, 12, 16, 3, g))
    p.append(light_line(36, 40, 48, 40, cl, sw=5))
    p.append(rect(30, 34, 68, 52, 6, "none"))
    p.append(line(30, 60, 98, 60, OUTLINE, sw=5))
    # base
    p.append(rect(20, 106, 88, 8, 4, NEUTRAL_DARK))
    p.append(spark(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 biohazard
def biohazard():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 50, a))
    p.append(shadow_cap_circle(64, 64, 50, 84, a_s))
    p.append(light_line(34, 42, 48, 30, a_l, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # três crescentes (setores de anel escuros)
    for center in (90, 210, 330):
        p.append(path_fill(ring_sector(64, 64, 42, 22, center - 50,
                                        center + 50), OUTLINE))
    p.append(circ_fill(64, 64, 11, a))
    p.append(circ(64, 64, 11, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 radiation
def radiation():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 50, a))
    p.append(shadow_cap_circle(64, 64, 50, 84, a_s))
    p.append(light_line(34, 42, 48, 30, a_l, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # três pás do trifólio
    for center in (90, 210, 330):
        p.append(path_fill(ring_sector(64, 64, 44, 16, center - 30,
                                        center + 30), OUTLINE))
    p.append(circ_fill(64, 64, 12, OUTLINE))
    p.append(circ(64, 64, 12, "none", sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 50 chemical-bottle
def chemical_bottle():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = ("M 52 26 H 76 V 40 Q 92 48 92 66 V 100 Q 92 110 82 110 H 46 "
         "Q 36 110 36 100 V 66 Q 36 48 52 40 Z")
    p.append(path_fill(d, c))
    p.append(path_fill("M 36 96 Q 36 110 46 110 H 82 Q 92 110 92 96 L 92 92 "
                       "H 36 Z", cs))
    p.append(light_line(44, 52, 44, 70, cl, sw=5))
    p.append(path(d, "none"))
    # tampa
    p.append(rect_fill(50, 12, 28, 16, 5, r))
    p.append(rect(50, 12, 28, 16, 5, "none"))
    # rótulo + losango de perigo
    p.append(rect(44, 62, 40, 28, 4, WHITE))
    p.append(polygon("64,66 70,72 64,78 58,72", a))
    p.append(line(72, 84, 76, 84, OUTLINE, sw=4))
    p.append(spark(110, 16, 7))
    return "".join(p)

SCIENCE = [
    ("microscope", microscope), ("test-tube", test_tube), ("flask", flask),
    ("beaker", beaker), ("petri-dish", petri_dish), ("pipette", pipette),
    ("bunsen-burner", bunsen_burner), ("atom", atom), ("molecule", molecule),
    ("gene", gene), ("chromosome", chromosome), ("cell", cell),
    ("bacteria", bacteria), ("virus", virus), ("vaccine", vaccine),
    ("dropper", dropper), ("lab-coat", lab_coat),
    ("safety-goggles", safety_goggles), ("gloves", gloves),
    ("telescope", telescope), ("compass", compass), ("protractor", protractor),
    ("abacus", abacus), ("periodic-table", periodic_table),
    ("proton", proton), ("neutron", neutron), ("electron", electron),
    ("orbit", orbit), ("barometer", barometer), ("anemometer", anemometer),
    ("rain-gauge", rain_gauge), ("seismograph", seismograph),
    ("fossil", fossil), ("bone", bone), ("skull", skull),
    ("skeleton", skeleton), ("neuron", neuron),
    ("heart-monitor", heart_monitor), ("x-ray", x_ray),
    ("graduated-cylinder", graduated_cylinder),
    ("mortar-pestle", mortar_pestle), ("crucible", crucible),
    ("retort", retort), ("evaporating-dish", evaporating_dish),
    ("test-tube-rack", test_tube_rack), ("lab-bench", lab_bench),
    ("fume-hood", fume_hood), ("biohazard", biohazard),
    ("radiation", radiation), ("chemical-bottle", chemical_bottle),
]

if __name__ == "__main__":
    n = 0
    for name, fn in SCIENCE:
        if save(name, fn()):
            n += 1
    print(f"SCIENCE: {len(SCIENCE)} ícones | {n} gravados")
