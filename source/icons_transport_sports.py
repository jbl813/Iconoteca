#!/usr/bin/env python3
"""ICONOTECA — ícones-fonte: TRANSPORTE (20) + ESPORTE (30) = 50 ícones.
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO (100-112), camadas:
base sem traço -> sombra -> luz -> contorno redesenhado -> detalhes -> faísca.
Saída: source/svg/<nome>.svg (nomes em inglês, kebab-case).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def wheel(cx, cy, r=11):
    """Roda: pneu escuro + cubo claro (visível em fundo claro e escuro)."""
    return circ_fill(cx, cy, r, OUTLINE) + circ_fill(cx, cy, max(4, r // 2), NEUTRAL_LIGHT)

def tire(cx, cy, r):
    """Roda de aro aberto (bicicleta/moto): anel cinza + miolo branco + cubo.
    O aro só de contorno some no fundo escuro; o anel preenchido não."""
    return (circ_fill(cx, cy, r, NEUTRAL_DARK)
            + circ_fill(cx, cy, r - 8, WHITE)
            + circ(cx, cy, r - 8, "none")
            + circ_fill(cx, cy, 4, OUTLINE))

def ball_icon(cx, cy, r, fill, shadow, light):
    return [circ_fill(cx, cy, r, fill),
            shadow_cap_circle(cx, cy, r, cy + r // 2 + 4, shadow),
            light_line(cx - r + 8, cy - r + 14, cx - r + 22, cy - r + 2, light, sw=9),
            circ(cx, cy, r, "none")]

# ================================================================ TRANSPORTE
def car():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    # carroceria
    p.append(path_fill("M 14 82 L 20 62 Q 22 56 30 56 L 98 56 Q 106 56 108 62 L 114 82 Q 116 88 108 88 L 20 88 Q 12 88 14 82 Z", v))
    p.append(rect_fill(14, 80, 102, 8, 4, vs))
    p.append(light_line(24, 64, 40, 64, vl, sw=7))
    # cabine + janela
    p.append(path_fill("M 36 56 L 46 38 Q 48 34 54 34 L 76 34 Q 82 34 84 38 L 94 56 Z", bl))
    p.append(path("M 36 56 L 46 38 Q 48 34 54 34 L 76 34 Q 82 34 84 38 L 94 56 Z", "none"))
    p.append(line(65, 36, 65, 54, OUTLINE))
    # contorno da carroceria
    p.append(path("M 14 82 L 20 62 Q 22 56 30 56 L 98 56 Q 106 56 108 62 L 114 82 Q 116 88 108 88 L 20 88 Q 12 88 14 82 Z", "none"))
    p.append(line(20, 72, 108, 72, OUTLINE))
    p.append(wheel(38, 92, 12))
    p.append(wheel(90, 92, 12))
    p.append(spark(110, 20, 7))
    return "".join(p)

def bus():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(24, 14, 80, 90, 14, a))
    p.append(rect_fill(24, 88, 80, 16, 8, a_s))
    p.append(light_line(32, 24, 48, 24, a_l, sw=7))
    p.append(rect(24, 14, 80, 90, 14, "none"))
    # para-brisa
    p.append(rect(32, 26, 64, 26, 8, NEUTRAL_LIGHT))
    # faróis
    p.append(circ_fill(36, 84, 6, WHITE))
    p.append(circ_fill(92, 84, 6, WHITE))
    # grade
    p.append(line(48, 84, 80, 84, OUTLINE))
    p.append(line(48, 92, 80, 92, OUTLINE))
    p.append(wheel(40, 106, 10))
    p.append(wheel(88, 106, 10))
    p.append(spark(112, 18, 6))
    return "".join(p)

def bicycle():
    b, bs, bl = FAM["azul"]
    p = []
    # quadro (tubos com contorno duplo)
    p.append(double_line(36, 88, 64, 88, b, w=6, ow=12))
    p.append(double_line(64, 88, 92, 88, b, w=6, ow=12))
    p.append(double_line(64, 88, 56, 52, b, w=6, ow=12))
    p.append(double_line(56, 52, 88, 56, b, w=6, ow=12))
    p.append(double_line(88, 56, 92, 88, b, w=6, ow=12))
    p.append(double_line(36, 88, 56, 52, b, w=6, ow=12))
    # selim e guidão
    p.append(line(48, 50, 64, 50, OUTLINE, sw=6))
    p.append(line(88, 56, 98, 44, OUTLINE, sw=6))
    p.append(line(92, 44, 102, 44, OUTLINE, sw=6))
    # rodas (aro preenchido: some no fundo escuro se for só contorno)
    p.append(tire(36, 88, 20))
    p.append(tire(92, 88, 20))
    p.append(spark(108, 22, 8))
    return "".join(p)

def airplane():
    b, bs, bl = FAM["azul"]
    p = []
    # cauda
    p.append(polygon("22,52 28,28 46,52", b))
    # fuselagem
    d = "M 14 60 Q 14 50 28 50 L 88 50 Q 112 50 116 61 Q 112 72 88 72 L 28 72 Q 14 72 14 60 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 14 66 Q 14 72 28 72 L 88 72 Q 112 72 116 61 L 108 66 Z", bs))
    p.append(light_line(26, 56, 42, 56, bl, sw=6))
    p.append(path(d, "none"))
    # asa
    p.append(polygon("54,72 86,72 72,96 54,96", bl))
    # janelas
    for x in (44, 62, 80):
        p.append(circ_fill(x, 61, 4, WHITE))
    p.append(spark(108, 24, 7))
    return "".join(p)

def train():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(30, 12, 68, 92, 14, c))
    p.append(rect_fill(30, 88, 68, 16, 8, cs))
    p.append(light_line(38, 22, 54, 22, cl, sw=7))
    p.append(rect(30, 12, 68, 92, 14, "none"))
    p.append(rect(38, 32, 52, 24, 8, NEUTRAL_LIGHT))
    p.append(line(64, 34, 64, 54, OUTLINE))
    p.append(circ_fill(42, 86, 6, FAM["amarelo"][0]))
    p.append(circ_fill(86, 86, 6, FAM["amarelo"][0]))
    p.append(line(44, 104, 44, 118, OUTLINE, sw=6))
    p.append(line(84, 104, 84, 118, OUTLINE, sw=6))
    p.append(line(32, 118, 96, 118, OUTLINE, sw=6))
    return "".join(p)

def boat():
    o, o_s, o_l = FAM["laranja"]
    p = []
    d = "M 14 76 L 114 76 L 98 102 L 30 102 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 28 92 L 100 92 L 98 102 L 30 102 Z", o_s))
    p.append(light_line(24, 82, 40, 82, o_l, sw=6))
    p.append(path(d, "none"))
    # para-brisa
    p.append(polygon("52,76 58,58 82,58 88,76", FAM["ciano"][0]))
    # água
    p.append(line(16, 112, 44, 112, FAM["ciano"][0], sw=5))
    p.append(line(84, 112, 112, 112, FAM["ciano"][0], sw=5))
    p.append(spark(110, 22, 7))
    return "".join(p)

def truck():
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # baú
    p.append(rect_fill(14, 28, 62, 54, 10, b))
    p.append(rect_fill(14, 70, 62, 12, 6, bs))
    p.append(light_line(22, 36, 38, 36, bl, sw=7))
    p.append(rect(14, 28, 62, 54, 10, "none"))
    # cabine
    d = "M 76 44 L 98 44 L 112 60 L 112 82 L 76 82 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 76 72 L 112 72 L 112 82 L 76 82 Z", o_s))
    p.append(path(d, "none"))
    p.append(rect(84, 50, 16, 12, 4, NEUTRAL_LIGHT))
    p.append(wheel(36, 92, 11))
    p.append(wheel(92, 92, 11))
    p.append(spark(110, 18, 6))
    return "".join(p)

def motorcycle():
    v, vs, vl = FAM["vermelho"]
    p = []
    # rodas (aro preenchido)
    p.append(tire(34, 90, 17))
    p.append(tire(94, 90, 17))
    # corpo: tanque + banco + guidão
    p.append(double_line(34, 90, 58, 90, v, w=7, ow=13))
    p.append(double_line(58, 90, 94, 90, v, w=7, ow=13))
    p.append(double_line(58, 90, 74, 62, v, w=7, ow=13))
    p.append(double_line(74, 62, 94, 90, v, w=7, ow=13))
    p.append(double_line(74, 62, 88, 44, v, w=6, ow=12))
    p.append(line(86, 44, 100, 38, OUTLINE, sw=6))
    p.append(line(52, 62, 68, 62, OUTLINE, sw=6))
    p.append(spark(110, 22, 7))
    return "".join(p)

def rocket():
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # corpo
    d = "M 64 10 Q 86 32 86 64 L 86 88 L 42 88 L 42 64 Q 42 32 64 10 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 42 76 L 86 76 L 86 88 L 42 88 Z", vs))
    p.append(light_line(50, 28, 58, 44, vl, sw=6))
    p.append(path(d, "none"))
    # aletas
    p.append(polygon("42,74 26,100 42,94", o))
    p.append(polygon("86,74 102,100 86,94", o))
    # janela
    p.append(circ(64, 52, 11, FAM["ciano"][0]))
    p.append(circ_fill(64, 52, 4, WHITE))
    # chama
    p.append(polygon("52,88 76,88 64,112", a))
    p.append(spark(108, 20, 7))
    return "".join(p)

def helicopter():
    b, bs, bl = FAM["azul"]
    p = []
    # rotor: barra preenchida clara (a linha só escura some no fundo escuro)
    p.append(rect_fill(16, 28, 96, 8, 4, NEUTRAL_MID))
    p.append(rect(16, 28, 96, 8, 4, "none"))
    p.append(line(58, 36, 58, 44, OUTLINE, sw=6))
    # cauda
    p.append(polygon("88,58 116,50 116,68 88,70", b))
    # corpo
    p.append(path_fill("M 20 66 Q 20 44 48 44 L 72 44 Q 92 44 92 66 Q 92 88 64 88 L 48 88 Q 20 88 20 66 Z", b))
    p.append(path_fill("M 20 76 Q 20 88 48 88 L 64 88 Q 92 88 92 66 L 84 76 Z", bs))
    p.append(light_line(28, 52, 44, 52, bl, sw=6))
    p.append(path("M 20 66 Q 20 44 48 44 L 72 44 Q 92 44 92 66 Q 92 88 64 88 L 48 88 Q 20 88 20 66 Z", "none"))
    # janela
    p.append(circ_fill(40, 64, 9, WHITE))
    # esquis
    p.append(line(32, 100, 84, 100, OUTLINE, sw=6))
    p.append(line(40, 88, 40, 100, OUTLINE, sw=5))
    p.append(line(76, 88, 76, 100, OUTLINE, sw=5))
    p.append(spark(112, 18, 6))
    return "".join(p)

# ---------------------------------------------------------------- tram
def tram():
    g, gs, gl = FAM["verde"]
    p = []
    # pantógrafo
    p.append(polyline("50,22 64,10 78,22", OUTLINE, 5))
    p.append(rect_fill(28, 22, 72, 78, 12, g))
    p.append(rect_fill(28, 84, 72, 16, 8, gs))
    p.append(light_line(36, 30, 52, 30, gl, sw=7))
    p.append(rect(28, 22, 72, 78, 12, "none"))
    # janelas
    for x in (36, 56, 76):
        p.append(rect(x, 34, 16, 20, 5, NEUTRAL_LIGHT))
    p.append(circ_fill(40, 86, 5, FAM["amarelo"][0]))
    p.append(circ_fill(88, 86, 5, FAM["amarelo"][0]))
    p.append(wheel(42, 104, 9))
    p.append(wheel(86, 104, 9))
    p.append(line(28, 116, 100, 116, OUTLINE, sw=5))
    return "".join(p)

def taxi():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 14 82 L 20 62 Q 22 56 30 56 L 98 56 Q 106 56 108 62 L 114 82 Q 116 88 108 88 L 20 88 Q 12 88 14 82 Z", a))
    p.append(rect_fill(14, 80, 102, 8, 4, a_s))
    p.append(light_line(24, 64, 40, 64, a_l, sw=7))
    p.append(path_fill("M 36 56 L 46 38 Q 48 34 54 34 L 76 34 Q 82 34 84 38 L 94 56 Z", NEUTRAL_LIGHT))
    p.append(path("M 36 56 L 46 38 Q 48 34 54 34 L 76 34 Q 82 34 84 38 L 94 56 Z", "none"))
    p.append(path("M 14 82 L 20 62 Q 22 56 30 56 L 98 56 Q 106 56 108 62 L 114 82 Q 116 88 108 88 L 20 88 Q 12 88 14 82 Z", "none"))
    # faixa xadrez
    for i, x in enumerate((26, 38, 50, 62, 74, 86)):
        if i % 2 == 0:
            p.append(rect_fill(x, 70, 12, 10, 2, OUTLINE))
    p.append(line(20, 70, 108, 70, OUTLINE))
    p.append(line(20, 80, 108, 80, OUTLINE))
    # letreiro
    p.append(rect(52, 26, 24, 12, 4, WHITE))
    p.append(wheel(38, 92, 12))
    p.append(wheel(90, 92, 12))
    p.append(spark(110, 20, 7))
    return "".join(p)

def ambulance():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 16 46 L 94 46 L 112 64 L 112 92 L 16 92 Z"
    p.append(path_fill(d, WHITE))
    p.append(rect_fill(16, 80, 96, 12, 6, NEUTRAL_MID))
    p.append(light_line(24, 54, 40, 54, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    # cruz vermelha
    p.append(path_fill(plus_path(58, 66, arm=15, half=5), v))
    # giroflex
    p.append(rect_fill(44, 36, 28, 10, 5, v))
    p.append(rect(44, 36, 28, 10, 5, "none", sw=4))
    p.append(wheel(38, 96, 11))
    p.append(wheel(92, 96, 11))
    p.append(spark(110, 20, 7))
    return "".join(p)

def fire_truck():
    v, vs, vl = FAM["vermelho"]
    p = []
    # escada no topo
    p.append(double_line(20, 50, 66, 16, NEUTRAL_DARK, w=6, ow=12))
    p.append(line(30, 44, 36, 52, OUTLINE))
    p.append(line(42, 36, 48, 44, OUTLINE))
    p.append(line(54, 28, 60, 36, OUTLINE))
    # baú
    p.append(rect_fill(14, 52, 56, 40, 8, v))
    p.append(rect_fill(14, 80, 56, 12, 6, vs))
    p.append(light_line(22, 60, 38, 60, vl, sw=6))
    p.append(rect(14, 52, 56, 40, 8, "none"))
    # cabine
    d = "M 70 52 L 94 52 L 110 68 L 110 92 L 70 92 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 70 82 L 110 82 L 110 92 L 70 92 Z", vs))
    p.append(path(d, "none"))
    p.append(rect(78, 58, 16, 12, 4, NEUTRAL_LIGHT))
    p.append(wheel(34, 96, 11))
    p.append(wheel(90, 96, 11))
    p.append(spark(110, 18, 6))
    return "".join(p)

def tractor():
    o, o_s, o_l = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # roda traseira grande + dianteira
    p.append(circ_fill(36, 86, 24, OUTLINE))
    p.append(circ_fill(36, 86, 10, NEUTRAL_LIGHT))
    p.append(circ_fill(96, 94, 14, OUTLINE))
    p.append(circ_fill(96, 94, 6, NEUTRAL_LIGHT))
    # capô
    p.append(rect_fill(58, 54, 46, 30, 8, o))
    p.append(rect_fill(58, 74, 46, 10, 5, o_s))
    p.append(light_line(64, 60, 80, 60, o_l, sw=6))
    p.append(rect(58, 54, 46, 30, 8, "none"))
    # cabine
    p.append(rect_fill(28, 28, 32, 40, 8, bl))
    p.append(rect(28, 28, 32, 40, 8, "none"))
    p.append(rect(34, 34, 20, 16, 4, NEUTRAL_LIGHT))
    # escapamento
    p.append(line(62, 54, 62, 28, OUTLINE, sw=6))
    p.append(spark(110, 20, 7))
    return "".join(p)

def scooter():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(wheel(32, 96, 12))
    p.append(wheel(96, 96, 12))
    # plataforma
    p.append(double_line(32, 96, 96, 96, c, w=8, ow=14))
    # coluna de direção
    p.append(double_line(88, 92, 100, 44, c, w=7, ow=13))
    p.append(line(92, 44, 108, 38, OUTLINE, sw=6))
    # farol
    p.append(circ_fill(100, 58, 5, FAM["amarelo"][0]))
    p.append(spark(112, 20, 7))
    return "".join(p)

def skateboard():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_path("M 18 84 Q 64 68 110 84", o, w=12, ow=22))
    p.append(line(64, 74, 64, 82, OUTLINE))
    p.append(circ_fill(40, 98, 8, OUTLINE))
    p.append(circ_fill(88, 98, 8, OUTLINE))
    p.append(spark(110, 22, 8))
    return "".join(p)

def sailboat():
    v, vs, vl = FAM["vermelho"]
    p = []
    # casco
    d = "M 18 82 L 110 82 L 94 104 L 34 104 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 30 94 L 98 94 L 94 104 L 34 104 Z", vs))
    p.append(light_line(26, 88, 42, 88, vl, sw=6))
    p.append(path(d, "none"))
    # mastro
    p.append(line(64, 82, 64, 18, OUTLINE, sw=6))
    # vela maior (direita, branca) e bujarrona (esquerda, ciano)
    p.append(polygon("68,22 68,78 106,78", WHITE))
    p.append(polygon("60,28 60,78 30,78", FAM["ciano"][0]))
    # água
    p.append(line(14, 114, 46, 114, FAM["ciano"][0], sw=5))
    p.append(line(82, 114, 114, 114, FAM["ciano"][0], sw=5))
    return "".join(p)

def submarine():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # corpo (cápsula)
    d = "M 18 64 Q 18 44 44 44 L 86 44 Q 112 44 112 64 Q 112 84 86 84 L 44 84 Q 18 84 18 64 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 18 74 Q 18 84 44 84 L 86 84 Q 112 84 112 64 L 104 74 Z", a_s))
    p.append(light_line(28, 52, 44, 52, a_l, sw=6))
    p.append(path(d, "none"))
    # torre + periscópio
    p.append(rect_fill(52, 28, 24, 16, 6, bl))
    p.append(rect(52, 28, 24, 16, 6, "none"))
    p.append(line(60, 28, 60, 18, OUTLINE, sw=5))
    # janelas
    for x in (40, 62, 84):
        p.append(circ_fill(x, 64, 5, WHITE))
    # hélice
    p.append(line(112, 64, 122, 52, OUTLINE, sw=5))
    p.append(line(112, 64, 122, 76, OUTLINE, sw=5))
    # bolhas
    p.append(circ_fill(30, 30, 4, FAM["ciano"][0]))
    p.append(circ_fill(42, 22, 3, FAM["ciano"][0]))
    return "".join(p)

def hot_air_balloon():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # balão: base vermelha + listras curvas (painéis) em amarelo claro
    p.append(circ_fill(64, 52, 44, v))
    p.append(shadow_cap_circle(64, 52, 44, 78, vs))
    p.append(path("M 44 16 Q 34 52 44 88", "none", sw=7, stroke=a_l))
    p.append(path("M 84 16 Q 94 52 84 88", "none", sw=7, stroke=a_l))
    p.append(line(64, 10, 64, 94, a_l, sw=7))
    p.append(light_line(34, 30, 44, 22, vl, sw=7))
    p.append(circ(64, 52, 44, "none"))
    # cordas + cesto
    p.append(line(48, 90, 54, 100, OUTLINE, sw=5))
    p.append(line(80, 90, 74, 100, OUTLINE, sw=5))
    p.append(rect_fill(50, 100, 28, 16, 6, o))
    p.append(rect(50, 100, 28, 16, 6, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)

# ================================================================ ESPORTE
def soccer_ball():
    p = ball_icon(64, 64, 50, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # pentágono central escuro + costuras
    cx, cy = 64, 64
    pts = []
    import math as _m
    for i in range(5):
        ang = _m.radians(-90 + i * 72)
        pts.append((round(cx + 14 * _m.cos(ang), 1), round(cy + 14 * _m.sin(ang), 1)))
    pent = " ".join(f"{x},{y}" for x, y in pts)
    p.append(polygon(pent, OUTLINE, sw=4, stroke=OUTLINE))
    for (x, y) in pts:
        p.append(line(cx + (x - cx) * 1.5, cy + (y - cy) * 1.5, cx + (x - cx) * 3.0, cy + (y - cy) * 3.0, OUTLINE))
    p.append(spark(108, 18, 7))
    return "".join(p)

def basketball():
    o, o_s, o_l = FAM["laranja"]
    p = ball_icon(64, 64, 50, o, o_s, o_l)
    p.append(line(14, 64, 114, 64, OUTLINE, sw=5))
    p.append(line(64, 14, 64, 114, OUTLINE, sw=5))
    p.append(path("M 26 28 Q 64 64 26 100", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 102 28 Q 64 64 102 100", "none", sw=5, stroke=OUTLINE))
    p.append(spark(108, 18, 7))
    return "".join(p)

def tennis_ball():
    a, a_s, a_l = FAM["amarelo"]
    p = ball_icon(64, 64, 50, a, a_s, a_l)
    p.append(path("M 28 30 Q 64 64 28 98", "none", sw=7, stroke=WHITE))
    p.append(path("M 100 30 Q 64 64 100 98", "none", sw=7, stroke=WHITE))
    p.append(spark(108, 18, 7))
    return "".join(p)

def baseball():
    v, vs, vl = FAM["vermelho"]
    p = ball_icon(64, 64, 50, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(path("M 32 28 Q 54 64 32 100", "none", sw=4, stroke=v, ))
    # costura tracejada: usa dasharray via line? path com dash
    p[-1] = p[-1].replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="1 9"')
    p.append(path("M 96 28 Q 74 64 96 100", "none", sw=4, stroke=v))
    p[-1] = p[-1].replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="1 9"')
    p.append(spark(108, 18, 7))
    return "".join(p)

def volleyball():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = ball_icon(64, 64, 50, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(path("M 22 46 Q 64 66 106 46", "none", sw=8, stroke=b))
    p.append(path("M 22 84 Q 64 64 106 84", "none", sw=8, stroke=a))
    p.append(path("M 64 16 Q 48 64 64 112", "none", sw=8, stroke=FAM["verde"][0]))
    p.append(spark(108, 18, 7))
    return "".join(p)

def golf_ball():
    p = ball_icon(64, 64, 50, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    for (x, y) in [(44, 40), (66, 34), (86, 48), (38, 62), (60, 58), (84, 72), (50, 84), (72, 88)]:
        p.append(circ_fill(x, y, 4, NEUTRAL_DARK))
    p.append(spark(108, 18, 7))
    return "".join(p)

def trophy():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    d = "M 36 16 L 92 16 L 92 46 Q 92 72 64 72 Q 36 72 36 46 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 36 58 Q 36 72 64 72 Q 92 72 92 58 L 92 46 L 36 46 Z", a_s))
    p.append(light_line(44, 24, 56, 24, a_l, sw=6))
    p.append(path(d, "none"))
    # alças
    p.append(path("M 36 26 Q 18 26 18 42 Q 18 56 36 54", "none", sw=6, stroke=OUTLINE))
    p.append(path("M 92 26 Q 110 26 110 42 Q 110 56 92 54", "none", sw=6, stroke=OUTLINE))
    # haste + base
    p.append(rect_fill(58, 72, 12, 16, 4, a))
    p.append(rect_fill(44, 88, 40, 16, 6, o))
    p.append(rect(44, 88, 40, 16, 6, "none"))
    p.append(spark(110, 18, 7))
    return "".join(p)

def medal():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    # fita
    p.append(polygon("46,12 64,46 56,52 38,18", v))
    p.append(polygon("82,12 64,46 72,52 90,18", b))
    # medalha
    p.append(circ_fill(64, 80, 32, a))
    p.append(shadow_cap_circle(64, 80, 32, 96, a_s))
    p.append(light_line(46, 62, 56, 54, a_l, sw=6))
    p.append(circ(64, 80, 32, "none"))
    d, _ = star5_path(64, 80, 14, 6)
    p.append(path(d, WHITE, sw=4))
    p.append(spark(108, 20, 7))
    return "".join(p)

def whistle():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 20 72 Q 20 46 46 46 L 70 46 Q 96 46 96 62 Q 96 78 80 78 L 46 78 Q 20 78 20 72 Z"
    p.append(path_fill(d, b))
    p.append(path_fill("M 20 70 Q 20 78 46 78 L 80 78 Q 96 78 96 62 L 88 70 Z", bs))
    p.append(light_line(30, 54, 44, 54, bl, sw=6))
    p.append(path(d, "none"))
    # bocal
    p.append(rect_fill(88, 50, 26, 18, 8, b))
    p.append(rect(88, 50, 26, 18, 8, "none"))
    p.append(circ_fill(46, 64, 9, WHITE))
    p.append(spark(108, 20, 7))
    return "".join(p)

def dumbbell():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(22, 64, 106, 64, NEUTRAL_DARK, w=10, ow=20))
    p.append(rect_fill(12, 42, 12, 44, 6, b))
    p.append(rect(12, 42, 12, 44, 6, "none"))
    p.append(rect_fill(26, 36, 12, 56, 6, bs))
    p.append(rect(26, 36, 12, 56, 6, "none"))
    p.append(rect_fill(104, 42, 12, 44, 6, b))
    p.append(rect(104, 42, 12, 44, 6, "none"))
    p.append(rect_fill(90, 36, 12, 56, 6, bs))
    p.append(rect(90, 36, 12, 56, 6, "none"))
    p.append(spark(110, 18, 6))
    return "".join(p)

def running_shoe():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 16 86 L 16 66 Q 16 56 28 56 L 54 56 Q 68 56 80 64 L 106 82 Q 114 88 110 94 Q 106 100 96 100 L 28 100 Q 16 100 16 86 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 16 90 Q 16 100 28 100 L 96 100 Q 106 100 110 94 L 104 90 Z", vs))
    p.append(light_line(26, 62, 42, 62, vl, sw=6))
    p.append(path(d, "none"))
    # cadarços
    for x in (58, 68, 78):
        p.append(line(x, 60, x + 6, 70, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def swimming():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # cabeça encostada no braço (antes ficava solta)
    p.append(circ(50, 46, 13, NEUTRAL_LIGHT))
    # braço em arco
    p.append(double_path("M 50 58 Q 70 78 96 62", b, w=12, ow=22))
    # corpo
    p.append(double_path("M 58 80 Q 80 94 104 82", b, w=12, ow=22))
    # água
    p.append(line(16, 102, 48, 102, c, sw=5))
    p.append(line(72, 102, 112, 102, c, sw=5))
    p.append(line(28, 114, 100, 114, c, sw=5))
    p.append(spark(110, 20, 7))
    return "".join(p)

def surfboard():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 28 102 L 90 40 Q 98 30 106 36 Q 114 42 106 52 L 44 114 Q 36 118 28 102 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 44 114 Q 36 118 28 102 L 34 96 L 46 108 Z", a_s))
    p.append(light_line(82, 46, 92, 38, a_l, sw=6))
    p.append(path(d, "none"))
    # quilha
    p.append(polygon("40,106 52,106 46,118", FAM["vermelho"][0]))
    # onda
    p.append(line(16, 116, 48, 116, FAM["ciano"][0], sw=5))
    p.append(line(76, 116, 112, 116, FAM["ciano"][0], sw=5))
    return "".join(p)

def ski():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(20, 102, 102, 28, v, w=10, ow=20))
    p.append(double_line(28, 112, 110, 38, b, w=10, ow=20))
    # fixações
    p.append(rect_fill(48, 58, 16, 10, 4, OUTLINE))
    p.append(rect_fill(72, 76, 16, 10, 4, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def snowboard():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(22, 102, 106, 38, g, w=22, ow=32))
    p.append(rect_fill(48, 60, 18, 12, 5, OUTLINE))
    p.append(rect_fill(72, 76, 18, 12, 5, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def bowling():
    v, vs, vl = FAM["vermelho"]
    p = []
    # pino
    d = "M 40 44 Q 40 40 44 40 L 58 40 Q 62 40 62 44 L 68 74 Q 70 96 51 96 Q 32 96 34 74 Z"
    p.append(path_fill(d, WHITE))
    p.append(circ_fill(51, 28, 13, WHITE))
    p.append(circ(51, 28, 13, "none"))
    p.append(path(d, "none"))
    p.append(line(40, 46, 62, 46, v, sw=5))
    # bola
    p.append(circ_fill(94, 88, 18, NEUTRAL_DARK))
    p.append(circ(94, 88, 18, "none"))
    for (x, y) in [(88, 82), (98, 82), (93, 92)]:
        p.append(circ_fill(x, y, 3, WHITE))
    p.append(spark(110, 18, 6))
    return "".join(p)

def dart_target():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(62, 66, 46, v))
    p.append(circ_fill(62, 66, 34, WHITE))
    p.append(circ_fill(62, 66, 22, b))
    p.append(circ_fill(62, 66, 10, v))
    p.append(circ(62, 66, 46, "none"))
    # dardo cravado no canto superior direito
    p.append(line(88, 40, 108, 20, OUTLINE, sw=6))
    p.append(polygon("108,20 116,12 118,24", FAM["amarelo"][0]))
    p.append(polygon("88,40 96,32 92,44", FAM["amarelo"][0]))
    return "".join(p)

def boxing_glove():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 34 46 Q 34 22 62 22 Q 94 22 94 52 Q 94 82 62 82 L 46 82 Q 30 82 30 64 Q 30 52 34 46 Z"
    p.append(path_fill(d, v))
    p.append(path_fill("M 30 66 Q 30 82 46 82 L 62 82 Q 94 82 94 52 L 86 66 Z", vs))
    p.append(light_line(42, 30, 56, 30, vl, sw=6))
    p.append(path(d, "none"))
    # polegar
    p.append(path("M 40 56 Q 52 50 60 58", "none", sw=5, stroke=OUTLINE))
    # punho
    p.append(rect_fill(28, 82, 44, 20, 8, bl))
    p.append(rect(28, 82, 44, 20, 8, "none"))
    p.append(spark(110, 20, 7))
    return "".join(p)

def yoga_mat():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(16, 50, 96, 28, 14, g))
    p.append(rect_fill(16, 64, 96, 14, 7, gs))
    p.append(light_line(26, 56, 44, 56, gl, sw=6))
    p.append(rect(16, 50, 96, 28, 14, "none"))
    # rolo na ponta
    p.append(circ_fill(102, 64, 14, gs))
    p.append(circ(102, 64, 14, "none"))
    p.append(circ_fill(102, 64, 6, gl))
    # faixa
    p.append(line(40, 50, 40, 78, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def jump_rope():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(double_path("M 30 96 Q 30 38 64 38 Q 98 38 98 96", r, w=8, ow=16))
    # cabos
    p.append(rect_fill(22, 92, 14, 22, 6, FAM["amarelo"][0]))
    p.append(rect(22, 92, 14, 22, 6, "none"))
    p.append(rect_fill(92, 92, 14, 22, 6, FAM["amarelo"][0]))
    p.append(rect(92, 92, 14, 22, 6, "none"))
    p.append(spark(110, 20, 7))
    return "".join(p)

def stopwatch():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(58, 12, 12, 12, 4, NEUTRAL_DARK))
    p.append(rect(58, 12, 12, 12, 4, "none", sw=4))
    p.append(line(64, 24, 64, 32, OUTLINE, sw=6))
    p.append(circ_fill(64, 70, 40, b))
    p.append(shadow_cap_circle(64, 70, 40, 88, bs))
    p.append(light_line(40, 48, 52, 38, bl, sw=7))
    p.append(circ(64, 70, 40, "none"))
    p.append(line(64, 70, 64, 48, WHITE, sw=6))
    p.append(line(64, 70, 80, 70, WHITE, sw=6))
    p.append(circ_fill(64, 70, 4, WHITE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def scoreboard():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(14, 26, 100, 66, 10, NEUTRAL_DARK))
    p.append(rect(14, 26, 100, 66, 10, "none"))
    p.append(rect_fill(22, 36, 38, 46, 8, v))
    p.append(rect(22, 36, 38, 46, 8, "none", sw=4))
    p.append(rect_fill(68, 36, 38, 46, 8, b))
    p.append(rect(68, 36, 38, 46, 8, "none", sw=4))
    # placar: 3 bolinhas acesas de um lado, 2 do outro
    for (x, y) in [(32, 52), (44, 52), (56, 52), (76, 52), (88, 52)]:
        p.append(circ_fill(x, y, 5, WHITE))
    p.append(line(44, 92, 44, 108, OUTLINE, sw=6))
    p.append(line(84, 92, 84, 108, OUTLINE, sw=6))
    p.append(spark(110, 18, 6))
    return "".join(p)

def goal():
    p = []
    # rede (grade)
    for x in (36, 52, 68, 84, 100):
        p.append(line(x, 34, x, 100, NEUTRAL_DARK, sw=4))
    for y in (50, 66, 82):
        p.append(line(20, y, 108, y, NEUTRAL_DARK, sw=4))
    # traves
    p.append(double_line(20, 100, 20, 32, WHITE, w=8, ow=16))
    p.append(double_line(20, 32, 108, 32, WHITE, w=8, ow=16))
    p.append(double_line(108, 32, 108, 100, WHITE, w=8, ow=16))
    # bola na rede
    p.append(circ_fill(84, 84, 12, WHITE))
    p.append(circ(84, 84, 12, "none", sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)

def tennis_racket():
    b, bs, bl = FAM["azul"]
    p = []
    # cabeça (elipse) + cordas
    p.append(path_fill("M 24 48 Q 24 14 52 14 Q 80 14 80 48 Q 80 82 52 82 Q 24 82 24 48 Z", WHITE))
    p.append(path("M 24 48 Q 24 14 52 14 Q 80 14 80 48 Q 82 82 52 82 Q 24 82 24 48 Z", "none"))
    for x in (38, 52, 66):
        p.append(line(x, 20, x, 76, NEUTRAL_DARK, sw=4))
    for y in (32, 48, 64):
        p.append(line(28, y, 76, y, NEUTRAL_DARK, sw=4))
    # cabo
    p.append(double_line(52, 82, 88, 114, b, w=10, ow=20))
    p.append(spark(110, 18, 6))
    return "".join(p)

def baseball_bat():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 40 22 Q 48 18 52 26 L 84 94 Q 86 102 78 104 Q 70 106 66 98 L 36 32 Q 34 24 40 22 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 66 98 Q 70 106 78 104 L 84 94 L 76 90 Z", o_s))
    p.append(light_line(44, 28, 50, 40, o_l, sw=5))
    p.append(path(d, "none"))
    # bola
    p.append(circ_fill(98, 28, 13, WHITE))
    p.append(circ(98, 28, 13, "none", sw=4))
    p.append(line(92, 24, 102, 32, v, sw=4))
    p.append(spark(112, 60, 6))
    return "".join(p)

def american_football():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(path_fill("M 16 64 Q 16 34 64 34 Q 112 34 112 64 Q 112 94 64 94 Q 16 94 16 64 Z", o))
    p.append(path_fill("M 16 76 Q 16 94 64 94 Q 112 94 112 76 L 100 82 Q 64 96 28 82 Z", o_s))
    p.append(light_line(28, 44, 44, 40, o_l, sw=6))
    p.append(path("M 16 64 Q 16 34 64 34 Q 112 34 112 64 Q 112 94 64 94 Q 16 94 16 64 Z", "none"))
    # listras + cadarço
    p.append(path("M 36 40 Q 28 64 36 88", "none", sw=5, stroke=WHITE))
    p.append(path("M 92 40 Q 100 64 92 88", "none", sw=5, stroke=WHITE))
    p.append(line(52, 64, 76, 64, WHITE, sw=5))
    for x in (56, 64, 72):
        p.append(line(x, 58, x, 70, WHITE, sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)

def rugby_ball():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 16 64 Q 16 34 64 34 Q 112 34 112 64 Q 112 94 64 94 Q 16 94 16 64 Z", WHITE))
    p.append(path_fill("M 16 76 Q 16 94 64 94 Q 112 94 112 76 L 100 82 Q 64 96 28 82 Z", NEUTRAL_MID))
    p.append(light_line(28, 44, 44, 40, NEUTRAL_LIGHT, sw=6))
    p.append(path("M 16 64 Q 16 34 64 34 Q 112 34 112 64 Q 112 94 64 94 Q 16 94 16 64 Z", "none"))
    p.append(path("M 38 38 Q 30 64 38 90", "none", sw=8, stroke=b))
    p.append(path("M 90 38 Q 98 64 90 90", "none", sw=8, stroke=v))
    p.append(spark(110, 18, 6))
    return "".join(p)

def shuttlecock():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # penas (leque branco)
    d = "M 40 46 L 64 14 L 88 46 L 80 78 L 48 78 Z"
    p.append(path_fill(d, WHITE))
    p.append(path(d, "none"))
    p.append(line(64, 20, 64, 76, OUTLINE))
    p.append(line(52, 30, 56, 76, OUTLINE))
    p.append(line(76, 30, 72, 76, OUTLINE))
    # rolha
    p.append(path_fill("M 48 78 L 80 78 L 80 92 Q 80 104 64 104 Q 48 104 48 92 Z", o))
    p.append(path("M 48 78 L 80 78 L 80 92 Q 80 104 64 104 Q 48 104 48 92 Z", "none"))
    p.append(line(48, 88, 80, 88, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

def chess_knight():
    b, bs, bl = FAM["azul"]
    p = []
    d = ("M 42 110 L 42 82 Q 40 64 50 52 L 62 30 Q 66 22 74 26 L 70 38 L 82 34 "
         "Q 92 34 94 46 L 100 64 Q 104 78 94 84 L 90 110 Z")
    p.append(path_fill(d, b))
    p.append(path_fill("M 90 84 L 94 84 L 90 110 L 42 110 L 42 96 L 80 96 Z", bs))
    p.append(light_line(52, 40, 58, 52, bl, sw=5))
    p.append(path(d, "none"))
    # orelha + crina + olho (o cavalo precisa da orelha para ler)
    p.append(polygon("60,32 66,14 74,30", b))
    p.append(path("M 62 30 Q 54 48 50 66", "none", sw=5, stroke=OUTLINE))
    p.append(circ_fill(78, 50, 4, OUTLINE))
    # base
    p.append(rect_fill(34, 110, 60, 10, 5, NEUTRAL_DARK))
    p.append(rect(34, 110, 60, 10, 5, "none", sw=4))
    p.append(spark(110, 18, 6))
    return "".join(p)

def dice():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(22, 22, 84, 84, 16, WHITE))
    p.append(rect_fill(22, 90, 84, 16, 8, NEUTRAL_MID))
    p.append(light_line(32, 32, 48, 32, NEUTRAL_LIGHT, sw=7))
    p.append(rect(22, 22, 84, 84, 16, "none"))
    for (x, y) in [(44, 44), (84, 44), (64, 64), (44, 84), (84, 84)]:
        p.append(circ_fill(x, y, 8, OUTLINE))
    p.append(spark(110, 18, 6))
    return "".join(p)

ICONS = [
    ("car", car), ("bus", bus), ("bicycle", bicycle), ("airplane", airplane),
    ("train", train), ("boat", boat), ("truck", truck), ("motorcycle", motorcycle),
    ("rocket", rocket), ("helicopter", helicopter), ("tram", tram), ("taxi", taxi),
    ("ambulance", ambulance), ("fire-truck", fire_truck), ("tractor", tractor),
    ("scooter", scooter), ("skateboard", skateboard), ("sailboat", sailboat),
    ("submarine", submarine), ("hot-air-balloon", hot_air_balloon),
    ("soccer-ball", soccer_ball), ("basketball", basketball),
    ("tennis-ball", tennis_ball), ("baseball", baseball),
    ("volleyball", volleyball), ("golf-ball", golf_ball), ("trophy", trophy),
    ("medal", medal), ("whistle", whistle), ("dumbbell", dumbbell),
    ("running-shoe", running_shoe), ("swimming", swimming),
    ("surfboard", surfboard), ("ski", ski), ("snowboard", snowboard),
    ("bowling", bowling), ("dart-target", dart_target), ("boxing-glove", boxing_glove),
    ("yoga-mat", yoga_mat), ("jump-rope", jump_rope), ("stopwatch", stopwatch),
    ("scoreboard", scoreboard), ("goal", goal), ("tennis-racket", tennis_racket),
    ("baseball-bat", baseball_bat), ("american-football", american_football),
    ("rugby-ball", rugby_ball), ("shuttlecock", shuttlecock),
    ("chess-knight", chess_knight), ("dice", dice),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
