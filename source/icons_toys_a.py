#!/usr/bin/env python3
"""ICONOTECA — Expansão 2, BRINQUEDOS E JOGOS DE TABULEIRO, metade A (25 ícones).
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Nenhuma marca registrada: blocos genéricos, sem letras/números.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    # Antes deste lote, nenhum dos 25 nomes existia em source/svg/
    # (verificado em 2026-12-05); todos os arquivos aqui são deste script.
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def head_circ(cx, cy, r, base, shadow, light):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx-r*0.55), round(cy-r*0.45), round(cx-r*0.2), round(cy-r*0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def body_ell(cx, cy, rx, ry, base, shadow, light):
    d = f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z"
    return [path_fill(d, base),
            path_fill(f"M {cx-rx*0.72} {cy+ry*0.45} A {rx*0.72} {ry*0.32} 0 0 0 {cx+rx*0.72} {cy+ry*0.45} Z", shadow),
            light_line(round(cx-rx*0.55), round(cy-ry*0.45), round(cx-rx*0.2), round(cy-ry*0.7), light, sw=8),
            path(d, "none")]

def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def eyes(y, dx, r=5):
    return eye(64 - dx, y, r) + eye(64 + dx, y, r)

def nose(x, y, rx=9, ry=7, fill=OUTLINE):
    return path_fill(f"M {x-rx} {y} A {rx} {ry} 0 1 0 {x+rx} {y} A {rx} {ry} 0 1 0 {x-rx} {y} Z", fill)

def muzzle(cx, cy, rx, ry, fill=NEUTRAL_LIGHT):
    return [path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", fill),
            path(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", "none", sw=4)]

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def star(cx, cy, R, r, fill):
    d, _ = star5_path(cx, cy, R, r)
    return path(d, fill, sw=4)

# ---------------------------------------------------------------- 1 teddy-bear
def teddy_bear():
    o, os_, ol = FAM["laranja"]
    p = []
    # orelhas
    p.append(circ_fill(36, 20, 11, o))
    p.append(circ(36, 20, 11, "none"))
    p.append(circ_fill(92, 20, 11, o))
    p.append(circ(92, 20, 11, "none"))
    p.append(circ_fill(36, 20, 5, os_))
    p.append(circ_fill(92, 20, 5, os_))
    # cabeça + corpo
    p += head_circ(64, 48, 34, o, os_, ol)
    p += body_ell(64, 92, 32, 26, o, os_, ol)
    # braços
    p.append(circ_fill(34, 90, 11, o))
    p.append(circ(34, 90, 11, "none"))
    p.append(circ_fill(94, 90, 11, o))
    p.append(circ(94, 90, 11, "none"))
    p += muzzle(64, 56, 18, 11, ol)
    p.append(nose(64, 50))
    p.append(eyes(44, 14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 plush-bunny
def plush_bunny():
    r, rs, rl = FAM["rosa"]
    p = []
    # orelhas longas
    p.append(rect_fill(42, 10, 14, 46, 7, NEUTRAL_LIGHT))
    p.append(rect(42, 10, 14, 46, 7, "none", sw=4))
    p.append(rect_fill(72, 10, 14, 46, 7, NEUTRAL_LIGHT))
    p.append(rect(72, 10, 14, 46, 7, "none", sw=4))
    p.append(rect_fill(46, 18, 6, 30, 3, rl))
    p.append(rect_fill(76, 18, 6, 30, 3, rl))
    p += head_circ(64, 74, 36, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    p.append(circ_fill(42, 82, 5, rl))
    p.append(circ_fill(86, 82, 5, rl))
    p.append(nose(64, 80, 7, 5, r))
    p.append(eyes(70, 14))
    p.append(rect_fill(60, 88, 8, 10, 3, WHITE))
    p.append(rect(60, 88, 8, 10, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 doll
def doll():
    r, rs, rl = FAM["rosa"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # coques de cabelo
    p.append(circ_fill(30, 26, 12, r))
    p.append(circ(30, 26, 12, "none"))
    p.append(circ_fill(98, 26, 12, r))
    p.append(circ(98, 26, 12, "none"))
    # cabelo + rosto
    p.append(circ_fill(64, 42, 32, r))
    p.append(circ(64, 42, 32, "none"))
    p.append(circ_fill(64, 48, 21, NEUTRAL_LIGHT))
    p.append(circ(64, 48, 21, "none", sw=4))
    p.append(path_fill("M 43 48 A 21 21 0 0 1 85 48 L 85 40 Q 64 28 43 40 Z", r))
    p.append(eyes(48, 9, 4))
    p.append(path("M 57 58 Q 64 63 71 58", "none", sw=4, stroke=OUTLINE))
    # vestido
    p.append(polygon("64,68 22,114 106,114", v))
    p.append(path_fill("M 34 100 L 94 100 L 100 114 L 28 114 Z", vs))
    p.append(line(40, 92, 88, 92, OUTLINE))
    # braços
    p.append(line(46, 78, 30, 96, OUTLINE, sw=5))
    p.append(line(82, 78, 98, 96, OUTLINE, sw=5))
    p.append(circ_fill(29, 98, 5, rl))
    p.append(circ_fill(99, 98, 5, rl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 doll-house
def doll_house():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    # chaminé
    p.append(rect_fill(84, 18, 12, 22, 4, NEUTRAL_DARK))
    p.append(rect(84, 18, 12, 22, 4, "none", sw=4))
    # telhado
    p.append(polygon("64,12 12,52 116,52", v))
    # corpo
    p.append(rect_fill(24, 52, 80, 58, 6, a))
    p.append(rect_fill(24, 96, 80, 14, 6, a_s))
    p.append(rect(24, 52, 80, 58, 6, "none"))
    # porta + janelas
    p.append(rect_fill(56, 80, 16, 30, 6, o))
    p.append(rect(56, 80, 16, 30, 6, "none", sw=4))
    p.append(circ_fill(68, 96, 2, OUTLINE))
    p.append(rect_fill(32, 62, 16, 14, 4, FAM["ciano"][2]))
    p.append(rect(32, 62, 16, 14, 4, "none", sw=4))
    p.append(rect_fill(80, 62, 16, 14, 4, FAM["ciano"][2]))
    p.append(rect(80, 62, 16, 14, 4, "none", sw=4))
    p.append(line(40, 62, 40, 76, OUTLINE))
    p.append(line(88, 62, 88, 76, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 robot-toy
def robot_toy():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # antena
    p.append(line(64, 22, 64, 14, OUTLINE, sw=5))
    p.append(circ_fill(64, 12, 4, FAM["amarelo"][0]))
    p.append(circ(64, 12, 4, "none", sw=4))
    # orelhas
    p.append(rect_fill(20, 32, 12, 14, 4, b))
    p.append(rect(20, 32, 12, 14, 4, "none", sw=4))
    p.append(rect_fill(96, 32, 12, 14, 4, b))
    p.append(rect(96, 32, 12, 14, 4, "none", sw=4))
    # cabeça
    p.append(rect_fill(32, 22, 64, 42, 10, c))
    p.append(rect_fill(32, 54, 64, 10, 5, cs))
    p.append(rect(32, 22, 64, 42, 10, "none"))
    p.append(rect_fill(42, 34, 12, 12, 3, WHITE))
    p.append(rect(42, 34, 12, 12, 3, "none", sw=4))
    p.append(rect_fill(74, 34, 12, 12, 3, WHITE))
    p.append(rect(74, 34, 12, 12, 3, "none", sw=4))
    p.append(line(50, 56, 78, 56, OUTLINE))
    # corpo
    p.append(rect_fill(38, 68, 52, 30, 8, b))
    p.append(rect_fill(38, 88, 52, 10, 5, bs))
    p.append(rect(38, 68, 52, 30, 8, "none"))
    p.append(circ_fill(52, 80, 4, FAM["amarelo"][0]))
    p.append(circ_fill(64, 80, 4, FAM["vermelho"][0]))
    p.append(circ_fill(76, 80, 4, FAM["verde"][0]))
    # braços + pernas
    p.append(line(38, 76, 24, 90, OUTLINE, sw=6))
    p.append(line(90, 76, 104, 90, OUTLINE, sw=6))
    p.append(circ_fill(22, 92, 5, FAM["vermelho"][0]))
    p.append(circ_fill(106, 92, 5, FAM["vermelho"][0]))
    p.append(rect_fill(46, 98, 12, 14, 4, NEUTRAL_DARK))
    p.append(rect(46, 98, 12, 14, 4, "none", sw=4))
    p.append(rect_fill(70, 98, 12, 14, 4, NEUTRAL_DARK))
    p.append(rect(70, 98, 12, 14, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 toy-car
def toy_car():
    v, vs, vl = FAM["vermelho"]
    p = []
    # carroceria
    p.append(path_fill("M 12 88 L 12 70 Q 12 62 20 62 L 30 62 L 40 44 Q 42 40 48 40 L 80 40 Q 86 40 88 44 L 96 62 L 108 62 Q 116 62 116 70 L 116 88 Q 116 92 112 92 L 16 92 Q 12 92 12 88 Z", v))
    p.append(path_fill("M 12 80 L 116 80 L 116 88 Q 116 92 112 92 L 16 92 Q 12 92 12 88 Z", vs))
    p.append(path("M 12 88 L 12 70 Q 12 62 20 62 L 30 62 L 40 44 Q 42 40 48 40 L 80 40 Q 86 40 88 44 L 96 62 L 108 62 Q 116 62 116 70 L 116 88 Q 116 92 112 92 L 16 92 Q 12 92 12 88 Z", "none"))
    # janela
    p.append(path_fill("M 48 48 L 80 48 L 88 62 L 40 62 Z", FAM["azul"][2]))
    p.append(path("M 48 48 L 80 48 L 88 62 L 40 62 Z", "none", sw=4))
    p.append(line(64, 48, 64, 62, OUTLINE))
    # farol
    p.append(circ_fill(110, 72, 4, FAM["amarelo"][0]))
    # rodas
    p.append(circ_fill(38, 92, 13, NEUTRAL_DARK))
    p.append(circ(38, 92, 13, "none"))
    p.append(circ_fill(90, 92, 13, NEUTRAL_DARK))
    p.append(circ(90, 92, 13, "none"))
    p.append(circ_fill(38, 92, 5, WHITE))
    p.append(circ_fill(90, 92, 5, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 toy-train
def toy_train():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # fumaça
    p.append(circ_fill(30, 22, 6, NEUTRAL_MID))
    p.append(circ(30, 22, 6, "none", sw=4))
    p.append(circ_fill(40, 13, 5, NEUTRAL_MID))
    p.append(circ(40, 13, 5, "none", sw=4))
    # chaminé
    p.append(rect_fill(28, 30, 12, 26, 4, NEUTRAL_DARK))
    p.append(rect(28, 30, 12, 26, 4, "none", sw=4))
    p.append(rect_fill(24, 26, 20, 8, 4, OUTLINE))
    # caldeira
    p.append(rect_fill(16, 56, 72, 36, 12, b))
    p.append(rect_fill(16, 80, 72, 12, 6, bs))
    p.append(rect(16, 56, 72, 36, 12, "none"))
    p.append(circ_fill(24, 74, 5, FAM["amarelo"][0]))
    # cabine
    p.append(rect_fill(84, 32, 34, 8, 4, NEUTRAL_DARK))
    p.append(rect_fill(88, 38, 26, 54, 8, v))
    p.append(rect_fill(88, 80, 26, 12, 4, vs))
    p.append(rect(88, 38, 26, 54, 8, "none"))
    p.append(rect_fill(94, 46, 14, 12, 3, WHITE))
    p.append(rect(94, 46, 14, 12, 3, "none", sw=4))
    # limpa-trilhos
    p.append(polygon("16,92 30,92 18,106", FAM["amarelo"][0], sw=4))
    # rodas
    for x in (32, 60, 100):
        p.append(circ_fill(x, 96, 11, NEUTRAL_DARK))
        p.append(circ(x, 96, 11, "none"))
        p.append(circ_fill(x, 96, 4, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 toy-plane
def toy_plane():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # cauda
    p.append(polygon("20,56 26,30 42,54", v))
    p.append(polygon("18,66 36,66 28,80", v, sw=4))
    # fuselagem
    p += body_ell(62, 64, 46, 15, c, cs, cl)
    # asas (por cima da fuselagem, senão a elipse as cobre)
    p.append(polygon("46,52 88,52 78,66 56,66", b))
    p.append(polygon("50,76 84,76 74,92 60,92", b))
    # nariz + hélice
    p.append(polygon("100,52 118,64 100,76", v))
    p.append(line(114, 48, 114, 80, OUTLINE, sw=5))
    p.append(circ_fill(114, 64, 4, OUTLINE))
    # janelas
    for x in (48, 62, 76):
        p.append(circ_fill(x, 64, 4, WHITE))
        p.append(circ(x, 64, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 toy-boat
def toy_boat():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # mastro + bandeira
    p.append(line(64, 78, 64, 16, OUTLINE, sw=5))
    p.append(polygon("64,16 80,21 64,26", v))
    # velas
    p.append(polygon("60,22 60,74 32,74", WHITE))
    p.append(polygon("68,32 68,74 96,74", v))
    # casco
    p.append(path_fill("M 18 78 L 110 78 L 98 102 Q 64 110 30 102 Z", o))
    p.append(path_fill("M 30 96 Q 64 104 98 96 L 96 102 Q 64 110 30 102 Z", os_))
    p.append(path("M 18 78 L 110 78 L 98 102 Q 64 110 30 102 Z", "none"))
    for x in (48, 64, 80):
        p.append(circ_fill(x, 88, 4, WHITE))
        p.append(circ(x, 88, 4, "none", sw=4))
    # ondas
    p.append(path("M 14 114 Q 24 108 34 114 T 54 114 T 74 114 T 94 114 T 114 114", "none", sw=4, stroke=FAM["ciano"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 toy-block
def toy_block():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # faces do cubo
    p.append(polygon("18,54 34,38 118,38 102,54", a_l))
    p.append(polygon("102,54 118,38 118,100 102,116", a_s))
    p.append(rect_fill(18, 54, 68, 62, 6, a))
    p.append(rect_fill(18, 100, 68, 16, 6, a_s))
    p.append(polygon("18,54 34,38 118,38 102,54", "none"))
    p.append(polygon("102,54 118,38 118,100 102,116", "none", sw=4))
    p.append(rect(18, 54, 68, 62, 6, "none"))
    p.append(light_line(28, 64, 40, 58, a_l, sw=8))
    p.append(star(52, 85, 13, 5, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 alphabet-blocks
def alphabet_blocks():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # bloco de baixo, esquerda (círculo)
    p.append(rect_fill(14, 64, 48, 46, 6, v))
    p.append(rect_fill(14, 96, 48, 14, 6, vs))
    p.append(rect(14, 64, 48, 46, 6, "none"))
    p.append(circ_fill(38, 84, 10, WHITE))
    p.append(circ(38, 84, 10, "none", sw=4))
    # bloco de baixo, direita (triângulo)
    p.append(rect_fill(66, 64, 48, 46, 6, b))
    p.append(rect_fill(66, 96, 48, 14, 6, bs))
    p.append(rect(66, 64, 48, 46, 6, "none"))
    p.append(polygon("90,72 104,98 76,98", WHITE, sw=4))
    # bloco de cima (estrela)
    p.append(rect_fill(40, 16, 48, 46, 6, a))
    p.append(rect_fill(40, 48, 48, 14, 6, a_s))
    p.append(rect(40, 16, 48, 46, 6, "none"))
    p.append(star(64, 36, 12, 5, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 building-blocks
def building_blocks():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    r, rs, rl = FAM["roxo"]
    p = []
    # bola no topo
    p.append(circ_fill(64, 22, 8, FAM["rosa"][0]))
    p.append(circ(64, 22, 8, "none", sw=4))
    # topo
    p.append(rect_fill(48, 32, 32, 26, 6, r))
    p.append(rect(48, 32, 32, 26, 6, "none"))
    # meio
    p.append(rect_fill(32, 58, 32, 26, 6, g))
    p.append(rect(32, 58, 32, 26, 6, "none"))
    p.append(rect_fill(64, 58, 32, 26, 6, o))
    p.append(rect(64, 58, 32, 26, 6, "none"))
    # base
    p.append(rect_fill(16, 84, 32, 26, 6, v))
    p.append(rect(16, 84, 32, 26, 6, "none"))
    p.append(rect_fill(48, 84, 32, 26, 6, b))
    p.append(rect(48, 84, 32, 26, 6, "none"))
    p.append(rect_fill(80, 84, 32, 26, 6, a))
    p.append(rect(80, 84, 32, 26, 6, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 wooden-blocks
def wooden_blocks():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    # triângulo no topo
    p.append(polygon("50,46 78,46 64,24", g))
    # bloco do meio
    p.append(rect_fill(40, 46, 48, 30, 6, v))
    p.append(rect_fill(40, 66, 48, 10, 5, vs))
    p.append(rect(40, 46, 48, 30, 6, "none"))
    p.append(line(50, 58, 78, 58, os_))
    # base
    p.append(rect_fill(14, 78, 48, 32, 6, o))
    p.append(rect_fill(14, 98, 48, 12, 6, os_))
    p.append(rect(14, 78, 48, 32, 6, "none"))
    p.append(line(24, 88, 52, 88, os_))
    p.append(rect_fill(66, 78, 48, 32, 6, a))
    p.append(rect_fill(66, 98, 48, 12, 6, a_s))
    p.append(rect(66, 78, 48, 32, 6, "none"))
    p.append(line(76, 88, 104, 88, a_s))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 kite
def kite():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # losango
    p.append(polygon("64,10 100,58 64,100 28,58", v))
    p.append(polygon("64,58 100,58 64,100 28,58", vs))
    p.append(polygon("64,10 100,58 64,100 28,58", "none"))
    p.append(line(64, 10, 64, 100, OUTLINE))
    p.append(line(28, 58, 100, 58, OUTLINE))
    p.append(circ_fill(64, 58, 7, a))
    p.append(circ(64, 58, 7, "none", sw=4))
    # rabo com laços
    p.append(double_path("M 64 100 C 56 106 70 109 64 112", v, w=7, ow=14))
    p.append(polygon("56,104 64,108 56,112", a, sw=4))
    p.append(polygon("66,108 60,111 66,114", a, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 kite-diamond
def kite_diamond():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # losango em duas metades
    p.append(polygon("64,10 106,64 64,118 22,64", b))
    p.append(polygon("64,10 106,64 64,118", r))
    p.append(polygon("64,10 106,64 64,118 22,64", "none"))
    p.append(line(64, 10, 64, 118, OUTLINE))
    p.append(line(22, 64, 106, 64, OUTLINE))
    p.append(circ_fill(64, 64, 8, a))
    p.append(circ(64, 64, 8, "none", sw=4))
    # pontos nos vértices
    for (x, y) in [(64, 28), (88, 64), (64, 100), (40, 64)]:
        p.append(circ_fill(x, y, 4, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 balloon-toy
def balloon_toy():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(64, 48, 34, v))
    p.append(shadow_cap_circle(64, 48, 34, 48 + 15, vs))
    p.append(path("M 40 38 Q 46 28 56 26", "none", sw=8, stroke=WHITE))
    p.append(circ(64, 48, 34, "none"))
    # nó + barbante
    p.append(polygon("58,80 70,80 64,92", vs))
    p.append(double_path("M 64 92 C 56 102 72 110 64 118", OUTLINE, w=5, ow=11))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 balloon-animal
def balloon_animal():
    r, rs, rl = FAM["rosa"]
    p = []
    # orelhas
    p.append(polygon("24,42 30,22 38,40", r))
    p.append(polygon("38,40 46,22 50,42", r))
    # cabeça + focinho
    p.append(circ_fill(32, 52, 13, r))
    p.append(circ(32, 52, 13, "none"))
    p.append(path_fill("M 13 56 A 9 6 0 1 0 31 56 A 9 6 0 1 0 13 56 Z", rl))
    p.append(path("M 13 56 A 9 6 0 1 0 31 56 A 9 6 0 1 0 13 56 Z", "none", sw=4))
    p.append(circ_fill(30, 48, 3, OUTLINE))
    # pescoço
    p.append(double_path("M 40 62 C 44 68 48 70 54 70", r, w=10, ow=18))
    # corpo + pernas
    p += body_ell(68, 76, 28, 12, r, rs, rl)
    p.append(rect_fill(50, 84, 8, 22, 4, r))
    p.append(rect(50, 84, 8, 22, 4, "none", sw=4))
    p.append(rect_fill(78, 84, 8, 22, 4, r))
    p.append(rect(78, 84, 8, 22, 4, "none", sw=4))
    # rabo
    p.append(double_path("M 94 72 C 108 64 112 52 104 44", r, w=8, ow=15))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 bubble
def bubble():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(58, 56, 45, cl))
    p.append(shadow_cap_circle(58, 56, 45, 56 + 20, c))
    p.append(path("M 30 44 Q 38 26 56 22", "none", sw=8, stroke=WHITE))
    p.append(path("M 86 82 Q 94 76 96 68", "none", sw=6, stroke=WHITE))
    p.append(circ(58, 56, 45, "none"))
    # bolhinhas satélite
    p.append(circ_fill(104, 102, 8, cl))
    p.append(circ(104, 102, 8, "none", sw=4))
    p.append(circ_fill(108, 22, 6, cl))
    p.append(circ(108, 22, 6, "none", sw=4))
    p.append(circ_fill(20, 96, 5, cl))
    p.append(circ(20, 96, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 bubble-bath
def bubble_bath():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # bolhas acima da borda
    for (x, y, r) in [(38, 42, 12), (62, 30, 15), (86, 42, 11), (50, 54, 8), (76, 54, 8)]:
        p.append(circ_fill(x, y, r, cl))
        p.append(circ(x, y, r, "none", sw=4))
    # borda
    p.append(rect_fill(16, 56, 96, 12, 6, WHITE))
    p.append(rect(16, 56, 96, 12, 6, "none"))
    # banheira
    p.append(path_fill("M 20 68 L 108 68 L 100 102 Q 64 110 28 102 Z", b))
    p.append(path_fill("M 30 96 Q 64 104 98 96 L 96 102 Q 64 110 30 102 Z", bs))
    p.append(path("M 20 68 L 108 68 L 100 102 Q 64 110 28 102 Z", "none"))
    # pezinhos
    p.append(rect_fill(30, 102, 12, 8, 4, NEUTRAL_DARK))
    p.append(rect(30, 102, 12, 8, 4, "none", sw=4))
    p.append(rect_fill(86, 102, 12, 8, 4, NEUTRAL_DARK))
    p.append(rect(86, 102, 12, 8, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 bubble-wand
def bubble_wand():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    p = []
    # bolhas satélite
    for (x, y, r) in [(20, 62, 9), (108, 58, 8), (104, 26, 6), (24, 24, 6)]:
        p.append(circ_fill(x, y, r, cl))
        p.append(circ(x, y, r, "none", sw=4))
    # aro com película
    p.append(circ_fill(64, 40, 28, cl))
    p.append(circ_fill(64, 40, 16, WHITE))
    p.append(circ(64, 40, 16, "none", sw=4))
    p.append(path("M 46 28 Q 52 20 62 18", "none", sw=6, stroke=WHITE))
    p.append(circ(64, 40, 28, "none"))
    # cabo
    p.append(rect_fill(58, 68, 12, 42, 6, a))
    p.append(rect_fill(58, 98, 12, 12, 6, a_s))
    p.append(rect(58, 68, 12, 42, 6, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 soap-bubbles
def soap_bubbles():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(48, 50, 27, cl))
    p.append(shadow_cap_circle(48, 50, 27, 50 + 12, c))
    p.append(path("M 30 38 Q 36 26 48 24", "none", sw=7, stroke=WHITE))
    p.append(circ(48, 50, 27, "none"))
    p.append(circ_fill(86, 74, 19, cl))
    p.append(path("M 74 64 Q 78 58 86 56", "none", sw=6, stroke=WHITE))
    p.append(circ(86, 74, 19, "none"))
    p.append(circ_fill(88, 28, 13, cl))
    p.append(circ(88, 28, 13, "none", sw=4))
    p.append(circ_fill(28, 90, 11, cl))
    p.append(circ(28, 90, 11, "none", sw=4))
    p.append(circ_fill(110, 48, 6, cl))
    p.append(circ(110, 48, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 jump-rope-toy
def jump_rope_toy():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # corda em U
    p.append(double_path("M 18 30 C 18 118 110 118 110 30", v, w=8, ow=16))
    # cabos
    p.append(rect_fill(12, 12, 12, 18, 6, o))
    p.append(rect(12, 12, 12, 18, 6, "none", sw=4))
    p.append(rect_fill(104, 12, 12, 18, 6, o))
    p.append(rect(104, 12, 12, 18, 6, "none", sw=4))
    p.append(sp(64, 64, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 hula-hoop
def hula_hoop():
    v, vs, vl = FAM["vermelho"]
    p = []
    # aro: contorno grosso + miolo colorido (raio 50 -> 100 de diâmetro)
    p.append(circ(64, 64, 50, "none", sw=20))
    p.append(circ(64, 64, 50, "none", sw=12, stroke=v))
    # listras no aro
    p.append(line(64, 9, 64, 21, FAM["amarelo"][0], sw=8))
    p.append(line(9, 64, 21, 64, FAM["azul"][0], sw=8))
    p.append(line(107, 64, 119, 64, FAM["verde"][0], sw=8))
    p.append(line(64, 107, 64, 119, FAM["amarelo"][0], sw=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 yo-yo
def yo_yo():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    # barbante + laço
    p.append(line(64, 50, 64, 16, OUTLINE, sw=5))
    p.append(circ(64, 12, 4, "none", sw=4))
    # disco
    p.append(circ_fill(64, 80, 30, v))
    p.append(shadow_cap_circle(64, 80, 30, 80 + 13, vs))
    p.append(light_line(44, 62, 52, 56, vl, sw=8))
    p.append(circ(64, 80, 30, "none"))
    p.append(circ_fill(64, 80, 15, b))
    p.append(circ(64, 80, 15, "none", sw=4))
    p.append(circ_fill(64, 80, 5, WHITE))
    p.append(circ(64, 80, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 spinning-top
def spinning_top():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # haste + botão
    p.append(line(64, 34, 64, 14, OUTLINE, sw=5))
    p.append(circ_fill(64, 13, 5, a))
    p.append(circ(64, 13, 5, "none", sw=4))
    # corpo
    p.append(path_fill("M 26 46 Q 64 32 102 46 L 86 82 Q 64 94 42 82 Z", v))
    p.append(path_fill("M 34 60 Q 64 52 94 60 L 90 70 Q 64 62 38 70 Z", a))
    p.append(path_fill("M 42 82 Q 64 94 86 82 L 82 88 Q 64 96 46 88 Z", vs))
    p.append(path("M 26 46 Q 64 32 102 46 L 86 82 Q 64 94 42 82 Z", "none"))
    p.append(path("M 44 74 Q 64 80 84 74", "none", sw=4, stroke=OUTLINE))
    # ponta
    p.append(polygon("58,86 70,86 64,112", a_s, sw=4))
    p.append(sp())
    return "".join(p)

TOYS_A = [
    ("teddy-bear", teddy_bear), ("plush-bunny", plush_bunny), ("doll", doll),
    ("doll-house", doll_house), ("robot-toy", robot_toy), ("toy-car", toy_car),
    ("toy-train", toy_train), ("toy-plane", toy_plane), ("toy-boat", toy_boat),
    ("toy-block", toy_block), ("alphabet-blocks", alphabet_blocks),
    ("building-blocks", building_blocks), ("wooden-blocks", wooden_blocks),
    ("kite", kite), ("kite-diamond", kite_diamond), ("balloon-toy", balloon_toy),
    ("balloon-animal", balloon_animal), ("bubble", bubble),
    ("bubble-bath", bubble_bath), ("bubble-wand", bubble_wand),
    ("soap-bubbles", soap_bubbles), ("jump-rope-toy", jump_rope_toy),
    ("hula-hoop", hula_hoop), ("yo-yo", yo_yo), ("spinning-top", spinning_top),
]

if __name__ == "__main__":
    assert len(TOYS_A) == 25, len(TOYS_A)
    for name, fn in TOYS_A:
        save(name, fn())
