#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de INSETOS E ARACNÍDEOS (source, Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg
e NUNCA sobrescreve um arquivo existente.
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
        print("EXISTE, pulando (sem sobrescrever):", name)
        return
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def ell_d(cx, cy, rx, ry):
    return (f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} "
            f"A {rx} {ry} 0 1 0 {cx-rx} {cy} Z")

def ell(cx, cy, rx, ry, base, shadow, light):
    """Elipse: base sem traço, sombra (calota inferior), luz, contorno."""
    dy = ry * 0.35
    dx = rx * math.sqrt(1 - 0.35 ** 2)
    return [path_fill(ell_d(cx, cy, rx, ry), base),
            path_fill(f"M {cx-dx:.1f} {cy+dy:.1f} A {rx} {ry} 0 0 0 "
                      f"{cx+dx:.1f} {cy+dy:.1f} Z", shadow),
            light_line(round(cx - rx * 0.55), round(cy - ry * 0.45),
                       round(cx - rx * 0.2), round(cy - ry * 0.7), light, sw=8),
            path(ell_d(cx, cy, rx, ry), "none")]

def ball(cx, cy, r, base, shadow, light):
    """Círculo: base, sombra, luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def wing(d, fill, sw=6):
    return [path_fill(d, fill), path(d, "none", sw=sw)]

def leg(x1, y1, x2, y2, sw=5):
    return line(x1, y1, x2, y2, OUTLINE, sw=sw)

def legs(pairs, sw=5):
    return "".join(leg(*q, sw=sw) for q in pairs)

def ant(x1, y1, x2, y2, sw=5):
    return line(x1, y1, x2, y2, OUTLINE, sw=sw) + circ_fill(x2, y2, 4, OUTLINE)

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def beetle_legs(sw=5):
    return legs([(38, 56, 18, 44), (36, 74, 15, 78), (38, 92, 18, 108),
                 (90, 56, 110, 44), (92, 74, 113, 78), (90, 92, 110, 108)], sw=sw)

# ---------------------------------------------------------------- 1 beetle
def beetle():
    g, gs, gl = FAM["verde"]
    p = [beetle_legs()]
    p += wing("M 46 42 Q 26 32 24 54 Q 26 70 46 62 Z", WHITE, sw=4)
    p += wing("M 82 42 Q 102 32 104 54 Q 102 70 82 62 Z", WHITE, sw=4)
    p += ell(64, 68, 34, 40, g, gs, gl)
    p += ball(64, 26, 13, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(64, 32, 64, 106, OUTLINE))
    p.append(eye(58, 24, 4))
    p.append(eye(70, 24, 4))
    p.append(ant(56, 16, 46, 10))
    p.append(ant(72, 16, 82, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 stag-beetle
def stag_beetle():
    v, vs, vl = FAM["vermelho"]
    p = [beetle_legs()]
    # mandíbulas grandes (chifres) curvadas para cima
    p.append(double_path("M 56 22 C 44 12 36 10 30 18", NEUTRAL_DARK, w=8, ow=16))
    p.append(double_path("M 72 22 C 84 12 92 10 98 18", NEUTRAL_DARK, w=8, ow=16))
    p.append(line(38, 16, 46, 20, OUTLINE))
    p.append(line(90, 16, 82, 20, OUTLINE))
    p += ell(64, 70, 32, 38, v, vs, vl)
    p += ball(64, 30, 13, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(64, 36, 64, 106, OUTLINE))
    p.append(eye(58, 28, 4))
    p.append(eye(70, 28, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 firefly
def firefly():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wing("M 48 44 Q 26 32 24 54 Q 28 70 48 62 Z", WHITE, sw=4)
    p += wing("M 80 44 Q 102 32 104 54 Q 100 70 80 62 Z", WHITE, sw=4)
    p.append(legs([(44, 62, 26, 56), (44, 76, 26, 86), (46, 90, 32, 102),
                   (84, 62, 102, 56), (84, 76, 102, 86), (82, 90, 96, 102)]))
    p += ell(64, 64, 26, 40, a, a_s, a_l)
    p += ball(64, 28, 12, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # ponta do abdômen brilhando
    p.append(circ_fill(64, 96, 10, a_l))
    p.append(circ(64, 96, 10, "none", sw=4))
    p.append(circ_fill(64, 96, 4, WHITE))
    p.append(eye(59, 26, 4))
    p.append(eye(69, 26, 4))
    p.append(ant(58, 18, 50, 10))
    p.append(ant(70, 18, 78, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 dragonfly
def dragonfly():
    c, cs, cl = FAM["ciano"]
    p = []
    # 4 asas longas e estreitas
    p += wing("M 58 50 Q 30 38 14 50 Q 30 62 58 58 Z", WHITE, sw=4)
    p += wing("M 70 50 Q 98 38 114 50 Q 98 62 70 58 Z", WHITE, sw=4)
    p += wing("M 58 70 Q 34 62 18 74 Q 34 84 58 78 Z", WHITE, sw=4)
    p += wing("M 70 70 Q 94 62 110 74 Q 94 84 70 78 Z", WHITE, sw=4)
    p += ball(64, 32, 13, c, cs, cl)
    p.append(circ_fill(56, 30, 6, OUTLINE))
    p.append(circ_fill(72, 30, 6, OUTLINE))
    p.append(circ_fill(54, 28, 2, WHITE))
    p.append(circ_fill(70, 28, 2, WHITE))
    # corpo longo e fino
    p.append(rect_fill(58, 44, 12, 62, 6, c))
    p.append(rect_fill(58, 88, 12, 18, 6, cs))
    p.append(light_line(61, 50, 61, 62, cl, sw=5))
    p.append(rect(58, 44, 12, 62, 6, "none"))
    p.append(line(58, 62, 70, 62, OUTLINE))
    p.append(line(58, 78, 70, 78, OUTLINE))
    p.append(ant(60, 20, 54, 12))
    p.append(ant(68, 20, 74, 12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 moth
def moth():
    r, rs, rl = FAM["roxo"]
    p = []
    # asas superiores largas
    p += wing("M 60 40 Q 30 20 20 48 Q 18 74 56 68 Z", r)
    p += wing("M 68 40 Q 98 20 108 48 Q 110 74 72 68 Z", r)
    # asas inferiores
    p += wing("M 58 72 Q 34 72 32 92 Q 36 108 58 100 Z", FAM["rosa"][0])
    p += wing("M 70 72 Q 94 72 96 92 Q 92 108 70 100 Z", FAM["rosa"][0])
    p.append(circ_fill(38, 52, 5, rl))
    p.append(circ_fill(90, 52, 5, rl))
    p.append(circ_fill(44, 88, 4, FAM["rosa"][2]))
    p.append(circ_fill(84, 88, 4, FAM["rosa"][2]))
    # corpo felpudo
    p.append(rect_fill(58, 38, 12, 60, 6, NEUTRAL_DARK))
    p.append(rect_fill(58, 82, 12, 16, 6, NEUTRAL_MID))
    p.append(rect(58, 38, 12, 60, 6, "none"))
    # antenas emplumadas
    p.append(line(60, 38, 48, 18, OUTLINE, sw=5))
    p.append(line(68, 38, 80, 18, OUTLINE, sw=5))
    p.append(line(50, 26, 58, 22, OUTLINE))
    p.append(line(78, 26, 70, 22, OUTLINE))
    p.append(eye(60, 44, 4))
    p.append(eye(68, 44, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 caterpillar
def caterpillar():
    g, gs, gl = FAM["verde"]
    p = []
    # perninhas
    p.append(legs([(30, 86, 26, 100), (48, 88, 46, 102), (64, 88, 64, 102),
                   (80, 88, 82, 102), (96, 84, 100, 98)], sw=5))
    # segmentos
    for (x, r) in [(26, 14), (44, 16), (62, 17), (80, 16), (98, 15)]:
        p += ball(x, 70, r, g, gs, gl)
    # cabeça (último segmento, à direita) com olhos e antenas
    p.append(eye(96, 64, 4))
    p.append(eye(104, 68, 4))
    p.append(ant(102, 56, 112, 42))
    p.append(ant(94, 54, 90, 40))
    p.append(path("M 100 76 Q 104 80 108 76", "none", sw=4, stroke=OUTLINE))
    p.append(sp(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- 7 cocoon
def cocoon():
    p = []
    # galho + fio
    p.append(line(14, 20, 114, 20, OUTLINE, sw=6))
    p.append(line(64, 20, 64, 34, OUTLINE, sw=5))
    p.append(line(20, 20, 14, 12, OUTLINE, sw=5))
    p.append(line(108, 20, 114, 12, OUTLINE, sw=5))
    p += ell(64, 72, 26, 36, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    # fios de seda enrolados
    p.append(path("M 42 52 Q 64 62 86 52", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 40 70 Q 64 80 88 70", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 44 88 Q 64 98 84 88", "none", sw=4, stroke=OUTLINE))
    p.append(sp(18, 108, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 grasshopper
def grasshopper():
    g, gs, gl = FAM["verde"]
    p = []
    # pernas traseiras grandes dobradas (em Z)
    p.append(polyline("66,76 44,100 22,94", OUTLINE, 6))
    p.append(polyline("72,80 52,106 30,102", OUTLINE, 6))
    p.append(legs([(56, 74, 40, 88), (76, 74, 92, 88)], sw=5))
    # corpo diagonal em folha
    d = "M 30 86 Q 48 52 84 38 Q 104 32 106 48 Q 100 68 70 84 Q 48 94 30 86 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 30 86 Q 48 94 70 84 Q 88 76 100 62 L 106 48 Q 100 68 70 84 Q 48 94 30 86 Z", gs))
    p.append(light_line(44, 66, 62, 50, gl, sw=7))
    p.append(path(d, "none"))
    p.append(line(36, 84, 98, 48, OUTLINE))
    # cabeça + olho grande
    p.append(circ_fill(92, 42, 7, OUTLINE))
    p.append(circ_fill(90, 40, 2, WHITE))
    # antenas longas
    p.append(ant(96, 36, 112, 12))
    p.append(ant(88, 34, 98, 10))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 9 cricket
def cricket():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pernas traseiras dobradas
    p.append(polyline("48,80 30,102 16,96", OUTLINE, 6))
    p.append(polyline("80,80 98,102 112,96", OUTLINE, 6))
    p.append(legs([(46, 66, 28, 60), (82, 66, 100, 60)], sw=5))
    p += ell(64, 68, 28, 36, o, o_s, o_l)
    p += ball(64, 34, 13, o, o_s, o_l)
    # asas sobre o corpo
    p.append(path("M 52 44 Q 46 68 52 96", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 76 44 Q 82 68 76 96", "none", sw=5, stroke=OUTLINE))
    p.append(eye(58, 32, 4))
    p.append(eye(70, 32, 4))
    # antenas bem longas
    p.append(ant(56, 24, 30, 10))
    p.append(ant(72, 24, 98, 10))
    p.append(sp(18, 110, 8))
    return "".join(p)

# ---------------------------------------------------------------- 10 cicada
def cicada():
    g, gs, gl = FAM["verde"]
    p = []
    # asas grandes translúcidas por cima do corpo
    p += wing("M 58 46 Q 40 18 20 28 Q 24 54 58 56 Z", WHITE, sw=4)
    p += wing("M 70 46 Q 88 18 108 28 Q 104 54 70 56 Z", WHITE, sw=4)
    p.append(legs([(44, 66, 24, 58), (44, 80, 26, 92), (46, 94, 34, 106),
                   (84, 66, 104, 58), (84, 80, 102, 92), (82, 94, 94, 106)]))
    p += ell(64, 72, 30, 32, g, gs, gl)
    # olhos salientes nas laterais da cabeça
    p.append(circ_fill(42, 42, 9, OUTLINE))
    p.append(circ_fill(86, 42, 9, OUTLINE))
    p.append(circ_fill(40, 40, 3, WHITE))
    p.append(circ_fill(84, 40, 3, WHITE))
    p.append(line(64, 44, 64, 100, OUTLINE))
    p.append(ant(58, 34, 50, 22))
    p.append(ant(70, 34, 78, 22))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 mantis
def mantis():
    g, gs, gl = FAM["verde"]
    p = []
    # braços dianteiros dobrados em prece
    p.append(double_path("M 56 60 C 44 70 40 84 48 94", g, w=8, ow=16))
    p.append(double_path("M 72 60 C 84 70 88 84 80 94", g, w=8, ow=16))
    p.append(legs([(56, 88, 40, 106), (72, 88, 88, 106)], sw=5))
    # cabeça triangular
    p.append(polygon("44,30 84,30 64,54", g))
    p.append(circ_fill(50, 34, 7, OUTLINE))
    p.append(circ_fill(78, 34, 7, OUTLINE))
    p.append(circ_fill(48, 32, 2, WHITE))
    p.append(circ_fill(76, 32, 2, WHITE))
    # corpo longo e fino
    p.append(rect_fill(58, 52, 12, 54, 6, g))
    p.append(rect_fill(58, 88, 12, 18, 6, gs))
    p.append(light_line(61, 58, 61, 70, gl, sw=5))
    p.append(rect(58, 52, 12, 54, 6, "none"))
    p.append(ant(58, 28, 48, 12))
    p.append(ant(70, 28, 80, 12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 cockroach
def cockroach():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # antenas longas e curvas
    p.append(path("M 58 22 Q 40 10 24 12", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 70 22 Q 88 10 104 12", "none", sw=4, stroke=OUTLINE))
    p.append(legs([(40, 58, 20, 46), (38, 74, 18, 78), (40, 90, 22, 104),
                   (88, 58, 108, 46), (90, 74, 110, 78), (88, 90, 106, 104)]))
    p += ell(64, 70, 32, 38, o, o_s, o_l)
    # escudo do pronoto
    p.append(path_fill("M 38 44 Q 64 30 90 44 Q 84 56 64 56 Q 44 56 38 44 Z", o_l))
    p.append(path("M 38 44 Q 64 30 90 44 Q 84 56 64 56 Q 44 56 38 44 Z", "none", sw=4))
    p += ball(64, 30, 11, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(64, 56, 64, 104, OUTLINE))
    p.append(eye(59, 28, 4))
    p.append(eye(69, 28, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 termite
def termite():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # antenas retas com contas
    p.append(line(58, 20, 48, 10, OUTLINE, sw=5))
    p.append(line(70, 20, 80, 10, OUTLINE, sw=5))
    p.append(circ_fill(52, 14, 3, OUTLINE))
    p.append(circ_fill(76, 14, 3, OUTLINE))
    p.append(legs([(46, 62, 28, 54), (46, 76, 28, 86), (48, 90, 34, 102),
                   (82, 62, 100, 54), (82, 76, 100, 86), (80, 90, 94, 102)]))
    p += ell(64, 68, 24, 36, a_l, a, a_l)
    p += ball(64, 32, 12, a_l, a, a_l)
    # segmentos do corpo
    p.append(path("M 44 58 Q 64 66 84 58", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 42 76 Q 64 84 86 76", "none", sw=4, stroke=OUTLINE))
    p.append(eye(59, 30, 4))
    p.append(eye(69, 30, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 flea
def flea():
    p = []
    # perna traseira grande de salto
    p.append(polyline("70,70 90,96 106,86", OUTLINE, 7))
    p.append(legs([(52, 72, 38, 88), (58, 78, 48, 96)], sw=5))
    p += ell(64, 62, 26, 30, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += ball(40, 56, 10, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(path("M 52 40 Q 64 62 52 84", "none", sw=4, stroke=NEUTRAL_MID))
    p.append(path("M 62 36 Q 76 62 62 88", "none", sw=4, stroke=NEUTRAL_MID))
    p.append(circ_fill(38, 54, 3, WHITE))
    p.append(ant(34, 48, 26, 40))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 tick
def tick():
    v, vs, vl = FAM["vermelho"]
    p = []
    # 8 pernas
    p.append(legs([(40, 56, 20, 44), (38, 68, 16, 68), (40, 80, 20, 92), (44, 92, 30, 106),
                   (88, 56, 108, 44), (90, 68, 112, 68), (88, 80, 108, 92), (84, 92, 98, 106)], sw=5))
    p += ball(64, 70, 32, v, vs, vl)
    # escudo (scutum) na parte superior do corpo
    p.append(path_fill("M 40 52 Q 64 38 88 52 Q 80 64 64 64 Q 48 64 40 52 Z", vs))
    p.append(path("M 40 52 Q 64 38 88 52 Q 80 64 64 64 Q 48 64 40 52 Z", "none", sw=4))
    # cabecinha
    p.append(rect_fill(56, 30, 16, 12, 5, NEUTRAL_DARK))
    p.append(rect(56, 30, 16, 12, 5, "none", sw=4))
    p.append(ant(58, 30, 50, 20))
    p.append(ant(70, 30, 78, 20))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 louse
def louse():
    p = []
    # 6 pernas com ganchos
    p.append(legs([(46, 58, 28, 48), (44, 70, 24, 72), (46, 82, 30, 94),
                   (82, 58, 100, 48), (84, 70, 104, 72), (82, 82, 98, 94)], sw=5))
    p.append(circ_fill(26, 46, 4, OUTLINE))
    p.append(circ_fill(102, 46, 4, OUTLINE))
    p += ell(64, 68, 22, 30, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    p += ball(64, 36, 10, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    p.append(path("M 48 60 Q 64 66 80 60", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 46 76 Q 64 82 82 76", "none", sw=4, stroke=OUTLINE))
    p.append(eye(60, 34, 3))
    p.append(eye(68, 34, 3))
    p.append(ant(58, 28, 50, 18))
    p.append(ant(70, 28, 78, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 bedbug
def bedbug():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(legs([(42, 60, 24, 50), (40, 74, 20, 76), (44, 88, 28, 102),
                   (86, 60, 104, 50), (88, 74, 108, 76), (84, 88, 100, 102)]))
    p += ell(64, 68, 30, 36, v, vs, vl)
    # faixas do abdômen
    p.append(path("M 38 62 Q 64 70 90 62", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 36 76 Q 64 84 92 76", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 40 90 Q 64 98 88 90", "none", sw=4, stroke=OUTLINE))
    p += ball(64, 32, 11, v, vs, vl)
    p.append(eye(59, 30, 4))
    p.append(eye(69, 30, 4))
    p.append(ant(58, 24, 48, 14))
    p.append(ant(70, 24, 80, 14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 mosquito
def mosquito():
    p = []
    # pernas bem longas e finas
    p.append(legs([(60, 56, 30, 72), (60, 70, 26, 96), (60, 86, 40, 110),
                   (68, 56, 98, 72), (68, 70, 102, 96), (68, 86, 88, 110)], sw=4))
    # asas
    p += wing("M 56 48 Q 34 38 30 56 Q 36 68 56 60 Z", WHITE, sw=4)
    p += wing("M 72 48 Q 94 38 98 56 Q 92 68 72 60 Z", WHITE, sw=4)
    p += ball(64, 36, 10, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # probóscide longa para baixo
    p.append(line(64, 46, 64, 66, OUTLINE, sw=5))
    p.append(circ_fill(64, 68, 3, OUTLINE))
    # corpo fino listrado
    p.append(rect_fill(59, 48, 10, 50, 5, NEUTRAL_DARK))
    p.append(rect_fill(59, 82, 10, 16, 5, NEUTRAL_MID))
    p.append(rect(59, 48, 10, 50, 5, "none", sw=4))
    p.append(line(59, 62, 69, 62, WHITE, sw=4))
    p.append(line(59, 74, 69, 74, WHITE, sw=4))
    p.append(eye(60, 34, 4))
    p.append(eye(68, 34, 4))
    p.append(ant(58, 28, 50, 18))
    p.append(ant(70, 28, 78, 18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 fly
def fly():
    p = []
    p += wing("M 44 46 Q 24 34 20 54 Q 26 70 46 62 Z", WHITE, sw=4)
    p += wing("M 84 46 Q 104 34 108 54 Q 102 70 82 62 Z", WHITE, sw=4)
    p.append(legs([(44, 66, 26, 60), (44, 80, 26, 92), (46, 94, 34, 106),
                   (84, 66, 102, 60), (84, 80, 102, 92), (82, 94, 94, 106)]))
    p += ell(64, 72, 26, 32, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += ball(64, 36, 14, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # olhos grandes vermelhos
    p.append(circ_fill(56, 34, 8, FAM["vermelho"][0]))
    p.append(circ(56, 34, 8, "none", sw=4))
    p.append(circ_fill(72, 34, 8, FAM["vermelho"][0]))
    p.append(circ(72, 34, 8, "none", sw=4))
    p.append(circ_fill(53, 31, 3, WHITE))
    p.append(circ_fill(69, 31, 3, WHITE))
    p.append(ant(58, 24, 52, 14))
    p.append(ant(70, 24, 76, 14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 gnat
def gnat():
    p = []
    # pernas longas e finas
    p.append(legs([(61, 58, 30, 74), (61, 72, 28, 98), (62, 86, 44, 110),
                   (67, 58, 98, 74), (67, 72, 100, 98), (66, 86, 84, 110)], sw=4))
    # asinhas
    p += wing("M 60 52 Q 46 44 44 56 Q 48 64 60 60 Z", WHITE, sw=4)
    p += wing("M 68 52 Q 82 44 84 56 Q 80 64 68 60 Z", WHITE, sw=4)
    p.append(circ_fill(64, 42, 7, NEUTRAL_DARK))
    p.append(circ(64, 42, 7, "none", sw=4))
    # corpinho fino
    p.append(rect_fill(61, 50, 6, 44, 3, NEUTRAL_DARK))
    p.append(rect(61, 50, 6, 44, 3, "none", sw=4))
    p.append(ant(60, 36, 52, 26))
    p.append(ant(68, 36, 76, 26))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 hornet
def hornet():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wing("M 46 44 Q 26 32 22 52 Q 26 68 48 60 Z", WHITE, sw=4)
    p += wing("M 82 44 Q 102 32 106 52 Q 102 68 80 60 Z", WHITE, sw=4)
    p.append(legs([(44, 66, 26, 60), (44, 80, 26, 92), (46, 94, 34, 106),
                   (84, 66, 102, 60), (84, 80, 102, 92), (82, 94, 94, 106)]))
    p += ell(64, 76, 26, 30, a, a_s, a_l)
    # faixas laranja no abdômen
    p.append(path_fill("M 40 66 Q 64 74 88 66 L 88 76 Q 64 84 40 76 Z", o))
    p.append(path_fill("M 42 88 Q 64 96 86 88 L 86 96 Q 64 102 42 96 Z", o))
    p += ball(64, 38, 14, o, o_s, o_l)
    p += ball(64, 22, 10, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(60, 20, 4))
    p.append(eye(68, 20, 4))
    # ferrão
    p.append(polygon("60,104 68,104 64,116", OUTLINE, sw=4))
    p.append(ant(58, 14, 48, 10))
    p.append(ant(70, 14, 80, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 wasp
def wasp():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wing("M 48 44 Q 28 32 24 52 Q 28 68 50 60 Z", WHITE, sw=4)
    p += wing("M 80 44 Q 100 32 104 52 Q 100 68 78 60 Z", WHITE, sw=4)
    p.append(legs([(46, 64, 28, 58), (46, 78, 28, 90), (48, 92, 36, 104),
                   (82, 64, 100, 58), (82, 78, 100, 90), (80, 92, 92, 104)]))
    p += ell(64, 80, 22, 26, a, a_s, a_l)
    # faixas pretas no abdômen
    p.append(path("M 44 70 Q 64 78 84 70", "none", sw=7, stroke=OUTLINE))
    p.append(path("M 44 84 Q 64 92 84 84", "none", sw=7, stroke=OUTLINE))
    # cintura fina
    p.append(rect_fill(61, 50, 6, 10, 3, OUTLINE))
    p += ball(64, 40, 13, a, a_s, a_l)
    p += ball(64, 24, 10, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(60, 22, 4))
    p.append(eye(68, 22, 4))
    p.append(polygon("61,104 67,104 64,114", OUTLINE, sw=4))
    p.append(ant(58, 16, 48, 10))
    p.append(ant(70, 16, 80, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 bumblebee
def bumblebee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas redondas em cima
    p += wing("M 44 42 Q 32 20 52 20 Q 62 28 56 44 Z", WHITE, sw=4)
    p += wing("M 84 42 Q 96 20 76 20 Q 66 28 72 44 Z", WHITE, sw=4)
    p.append(legs([(40, 84, 28, 98), (52, 94, 48, 108), (76, 94, 80, 108), (88, 84, 100, 98)], sw=5))
    p += ball(64, 66, 36, a, a_s, a_l)
    # faixa preta larga no meio
    p.append(path_fill("M 30 58 Q 64 70 98 58 L 98 74 Q 64 86 30 74 Z", OUTLINE))
    p.append(path_fill("M 36 92 Q 64 100 92 92 L 92 100 Q 64 106 36 100 Z", OUTLINE))
    # cabecinha escura em cima
    p.append(path_fill("M 40 44 Q 64 28 88 44 Q 80 52 64 52 Q 48 52 40 44 Z", OUTLINE))
    p.append(eye(54, 42, 4))
    p.append(eye(74, 42, 4))
    p.append(ant(58, 34, 50, 22))
    p.append(ant(70, 34, 78, 22))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 carpenter-bee
def carpenter_bee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wing("M 44 46 Q 26 32 22 52 Q 28 68 48 60 Z", WHITE, sw=4)
    p += wing("M 84 46 Q 102 32 106 52 Q 100 68 80 60 Z", WHITE, sw=4)
    p.append(legs([(44, 68, 26, 62), (44, 82, 26, 94), (46, 94, 34, 106),
                   (84, 68, 102, 62), (84, 82, 102, 94), (82, 94, 94, 106)]))
    p += ell(64, 70, 28, 34, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # mancha amarela no tórax
    p.append(path_fill("M 42 48 Q 64 34 86 48 Q 78 60 64 60 Q 50 60 42 48 Z", a))
    p.append(path("M 42 48 Q 64 34 86 48 Q 78 60 64 60 Q 50 60 42 48 Z", "none", sw=4))
    p += ball(64, 34, 12, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(59, 32, 4))
    p.append(eye(69, 32, 4))
    p.append(ant(58, 24, 50, 14))
    p.append(ant(70, 24, 78, 14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 honeybee
def honeybee():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wing("M 46 44 Q 30 26 46 24 Q 58 30 54 46 Z", WHITE, sw=4)
    p += wing("M 82 44 Q 98 26 82 24 Q 70 30 74 46 Z", WHITE, sw=4)
    p.append(legs([(46, 66, 28, 60), (46, 80, 28, 92), (48, 92, 36, 104),
                   (82, 66, 100, 60), (82, 80, 100, 92), (80, 92, 92, 104)]))
    p += ell(64, 70, 24, 34, a, a_s, a_l)
    # listras escuras
    p.append(path("M 44 62 Q 64 70 84 62", "none", sw=7, stroke=OUTLINE))
    p.append(path("M 42 76 Q 64 84 86 76", "none", sw=7, stroke=OUTLINE))
    p.append(path("M 46 90 Q 64 97 82 90", "none", sw=7, stroke=OUTLINE))
    p += ball(64, 34, 12, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(59, 32, 4))
    p.append(eye(69, 32, 4))
    p.append(ant(58, 24, 50, 14))
    p.append(ant(70, 24, 78, 14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 monarch
def monarch():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # asas superiores
    p += wing("M 60 36 Q 26 14 18 46 Q 16 76 56 70 Z", o)
    p += wing("M 68 36 Q 102 14 110 46 Q 112 76 72 70 Z", o)
    # asas inferiores
    p += wing("M 58 74 Q 32 74 30 94 Q 36 110 58 102 Z", o)
    p += wing("M 70 74 Q 96 74 98 94 Q 92 110 70 102 Z", o)
    # veias das asas
    p.append(line(56, 44, 28, 56, OUTLINE))
    p.append(line(72, 44, 100, 56, OUTLINE))
    p.append(line(56, 84, 40, 94, OUTLINE))
    p.append(line(72, 84, 88, 94, OUTLINE))
    # bolinhas brancas na borda
    for (x, y) in [(28, 62), (100, 62), (40, 100), (88, 100)]:
        p.append(circ_fill(x, y, 4, WHITE))
    # corpo
    p.append(rect_fill(58, 36, 12, 62, 6, OUTLINE))
    p.append(rect(58, 36, 12, 62, 6, "none", sw=4))
    p.append(ant(60, 36, 48, 16))
    p.append(ant(68, 36, 80, 16))
    p.append(circ_fill(48, 14, 4, OUTLINE))
    p.append(circ_fill(80, 14, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 swallowtail
def swallowtail():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas superiores com faixas pretas
    p += wing("M 60 36 Q 28 16 20 46 Q 18 74 56 70 Z", a)
    p += wing("M 68 36 Q 100 16 108 46 Q 110 74 72 70 Z", a)
    # asas inferiores com caudas
    p += wing("M 58 74 Q 34 76 32 96 L 26 112 L 40 104 Q 48 110 58 100 Z", a)
    p += wing("M 70 74 Q 94 76 96 96 L 102 112 L 88 104 Q 80 110 70 100 Z", a)
    p.append(line(56, 44, 30, 56, OUTLINE))
    p.append(line(72, 44, 98, 56, OUTLINE))
    p.append(circ_fill(36, 58, 4, OUTLINE))
    p.append(circ_fill(92, 58, 4, OUTLINE))
    p.append(rect_fill(58, 36, 12, 62, 6, OUTLINE))
    p.append(rect(58, 36, 12, 62, 6, "none", sw=4))
    p.append(ant(60, 36, 48, 16))
    p.append(ant(68, 36, 80, 16))
    p.append(circ_fill(48, 14, 4, OUTLINE))
    p.append(circ_fill(80, 14, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 blue-morpho
def blue_morpho():
    b, bs, bl = FAM["azul"]
    p = []
    # asas superiores azuis com borda escura
    p += wing("M 60 34 Q 24 12 16 46 Q 14 78 56 70 Z", b)
    p += wing("M 68 34 Q 104 12 112 46 Q 114 78 72 70 Z", b)
    # asas inferiores
    p += wing("M 58 74 Q 30 74 28 96 Q 34 112 58 102 Z", b)
    p += wing("M 70 74 Q 98 74 100 96 Q 94 112 70 102 Z", b)
    # faixa escura na borda das asas superiores
    p.append(path("M 24 48 Q 22 66 44 68", "none", sw=7, stroke=OUTLINE))
    p.append(path("M 104 48 Q 106 66 84 68", "none", sw=7, stroke=OUTLINE))
    p.append(circ_fill(40, 50, 5, bl))
    p.append(circ_fill(88, 50, 5, bl))
    p.append(rect_fill(58, 36, 12, 62, 6, OUTLINE))
    p.append(rect(58, 36, 12, 62, 6, "none", sw=4))
    p.append(ant(60, 36, 48, 16))
    p.append(ant(68, 36, 80, 16))
    p.append(circ_fill(48, 14, 4, OUTLINE))
    p.append(circ_fill(80, 14, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 centipede
def centipede():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pernas de cada segmento
    for x in range(32, 108, 11):
        p.append(line(x, 56, x - 4, 46, OUTLINE, sw=5))
        p.append(line(x, 72, x - 4, 82, OUTLINE, sw=5))
    # segmentos
    for x in range(32, 108, 11):
        p += ball(x, 64, 10, o, o_s, o_l)
    # cabeça à esquerda + antenas
    p += ball(20, 64, 10, o, o_s, o_l)
    p.append(eye(16, 60, 3))
    p.append(ant(14, 58, 10, 48))
    p.append(ant(14, 70, 10, 80))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 millipede
def millipede():
    p = []
    # perninhas curtas embaixo
    for x in range(24, 108, 10):
        p.append(line(x, 80, x - 3, 92, OUTLINE, sw=4))
    # corpo cilíndrico segmentado
    p.append(rect_fill(16, 58, 92, 24, 12, NEUTRAL_DARK))
    p.append(rect_fill(16, 74, 92, 8, 4, NEUTRAL_MID))
    p.append(light_line(24, 64, 100, 64, NEUTRAL_LIGHT, sw=5))
    p.append(rect(16, 58, 92, 24, 12, "none"))
    for x in range(32, 104, 12):
        p.append(line(x, 60, x, 80, OUTLINE))
    # cabeça à direita + antenas
    p.append(circ_fill(106, 70, 10, NEUTRAL_DARK))
    p.append(circ(106, 70, 10, "none", sw=4))
    p.append(circ_fill(108, 68, 3, WHITE))
    p.append(ant(110, 62, 114, 52))
    p.append(ant(112, 66, 116, 60))
    p.append(sp(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- 31 earwig
def earwig():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pinças da cauda (à esquerda)
    p.append(double_path("M 26 58 C 18 54 14 48 14 42", NEUTRAL_DARK, w=6, ow=12))
    p.append(double_path("M 26 66 C 18 70 14 76 14 82", NEUTRAL_DARK, w=6, ow=12))
    p.append(legs([(44, 56, 34, 44), (56, 58, 52, 44), (68, 58, 72, 44),
                   (44, 70, 34, 82), (56, 70, 52, 84), (68, 70, 72, 84)], sw=5))
    # corpo achatado
    p.append(rect_fill(24, 52, 72, 20, 10, o))
    p.append(rect_fill(24, 64, 72, 8, 4, o_s))
    p.append(light_line(30, 58, 88, 58, o_l, sw=5))
    p.append(rect(24, 52, 72, 20, 10, "none"))
    p.append(line(48, 54, 48, 70, OUTLINE))
    p.append(line(72, 54, 72, 70, OUTLINE))
    # cabeça à direita + antenas
    p.append(circ_fill(100, 62, 10, o))
    p.append(circ(100, 62, 10, "none", sw=4))
    p.append(eye(102, 60, 3))
    p.append(ant(106, 56, 116, 46))
    p.append(ant(106, 68, 116, 78))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 silverfish
def silverfish():
    p = []
    # 3 filamentos da cauda
    p.append(line(56, 102, 46, 116, OUTLINE, sw=4))
    p.append(line(64, 104, 64, 118, OUTLINE, sw=4))
    p.append(line(72, 102, 82, 116, OUTLINE, sw=4))
    # antenas longas
    p.append(ant(56, 26, 26, 12))
    p.append(ant(72, 26, 102, 12))
    p.append(legs([(50, 62, 36, 56), (50, 76, 38, 84), (78, 62, 92, 56), (78, 76, 90, 84)], sw=4))
    # corpo em gota
    d = "M 64 20 Q 88 48 84 78 Q 80 100 64 106 Q 48 100 44 78 Q 40 48 64 20 Z"
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 48 82 Q 64 96 80 82 Q 76 100 64 106 Q 52 100 48 82 Z", NEUTRAL_DARK))
    p.append(light_line(54, 40, 60, 56, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    p.append(path("M 48 52 Q 64 60 80 52", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 46 70 Q 64 78 82 70", "none", sw=4, stroke=OUTLINE))
    p.append(eye(58, 34, 3))
    p.append(eye(70, 34, 3))
    p.append(sp(108, 22, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 pillbug
def pillbug():
    p = []
    # perninhas embaixo
    p.append(legs([(36, 90, 30, 104), (52, 92, 50, 106), (64, 92, 64, 106),
                   (76, 92, 78, 106), (92, 90, 98, 104)], sw=5))
    # cúpula segmentada
    d = "M 12 92 A 52 44 0 0 1 116 92 Z"
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 12 92 A 52 44 0 0 1 116 92 L 116 84 A 52 44 0 0 0 12 84 Z", NEUTRAL_DARK))
    p.append(light_line(34, 62, 48, 52, NEUTRAL_LIGHT, sw=7))
    p.append(path(d, "none"))
    # arcos dos segmentos
    p.append(path("M 34 52 Q 34 72 34 92", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 52 48 Q 52 70 52 92", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 76 48 Q 76 70 76 92", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 94 52 Q 94 72 94 92", "none", sw=4, stroke=OUTLINE))
    # anteninhas à direita
    p.append(ant(112, 84, 114, 76))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 34 woodlouse
def woodlouse():
    p = []
    p.append(legs([(34, 88, 26, 102), (50, 92, 46, 106), (64, 92, 64, 106),
                   (78, 92, 82, 106), (94, 88, 102, 102)], sw=5))
    p += ell(64, 68, 46, 26, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    # segmentos (arcos verticais)
    for x in (34, 48, 64, 80, 94):
        p.append(path(f"M {x} 46 Q {x} 68 {x} 90", "none", sw=4, stroke=OUTLINE))
    # cabeça à direita + antenas
    p.append(circ_fill(108, 66, 9, NEUTRAL_DARK))
    p.append(circ(108, 66, 9, "none", sw=4))
    p.append(eye(110, 64, 3))
    p.append(ant(112, 60, 114, 52))
    p.append(ant(112, 72, 114, 80))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 35 aphid
def aphid():
    g, gs, gl = FAM["verde"]
    p = []
    # pernas finas e longas
    p.append(legs([(50, 58, 28, 46), (48, 72, 24, 74), (50, 86, 30, 100),
                   (78, 58, 100, 46), (80, 72, 104, 74), (78, 86, 98, 100)], sw=4))
    # corpo em pera
    d = "M 64 34 Q 86 44 86 68 Q 86 96 64 102 Q 42 96 42 68 Q 42 44 64 34 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 46 84 Q 64 96 82 84 Q 78 100 64 102 Q 50 100 46 84 Z", gs))
    p.append(light_line(50, 46, 58, 60, gl, sw=6))
    p.append(path(d, "none"))
    # cornículos (dois tubinhos traseiros)
    p.append(line(54, 38, 48, 26, OUTLINE, sw=5))
    p.append(line(74, 38, 80, 26, OUTLINE, sw=5))
    p.append(circ_fill(47, 24, 4, OUTLINE))
    p.append(circ_fill(81, 24, 4, OUTLINE))
    p.append(eye(58, 44, 4))
    p.append(eye(70, 44, 4))
    p.append(ant(58, 36, 50, 26))
    p.append(ant(70, 36, 78, 26))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 leafhopper
def leafhopper():
    g, gs, gl = FAM["verde"]
    p = []
    # pernas traseiras dobradas
    p.append(polyline("70,84 56,104 38,100", OUTLINE, 6))
    p.append(polyline("80,80 92,98 108,92", OUTLINE, 6))
    p.append(legs([(44, 80, 30, 90)], sw=5))
    # corpo em cunha
    d = "M 28 78 L 96 46 Q 108 50 104 66 Q 88 88 60 92 Q 36 92 28 78 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 28 78 Q 36 92 60 92 Q 88 88 104 66 Q 96 82 60 90 Q 38 90 28 78 Z", gs))
    p.append(light_line(40, 70, 62, 58, gl, sw=6))
    p.append(path(d, "none"))
    p.append(line(34, 78, 98, 52, OUTLINE))
    # olho grande na cabeça (à esquerda)
    p.append(circ_fill(40, 70, 7, OUTLINE))
    p.append(circ_fill(38, 68, 2, WHITE))
    p.append(ant(34, 64, 22, 52))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 37 planthopper
def planthopper():
    g, gs, gl = FAM["verde"]
    p = []
    # asas largas cobrindo o corpo
    p += wing("M 56 44 Q 24 38 18 62 Q 26 84 56 78 Z", FAM["ciano"][2])
    p += wing("M 72 44 Q 104 38 110 62 Q 102 84 72 78 Z", FAM["ciano"][2])
    p.append(legs([(48, 74, 32, 88), (52, 86, 40, 102), (80, 74, 96, 88), (76, 86, 88, 102)], sw=5))
    p += ell(64, 64, 24, 30, g, gs, gl)
    p += ball(64, 36, 11, g, gs, gl)
    p.append(eye(58, 34, 4))
    p.append(eye(70, 34, 4))
    p.append(line(64, 40, 64, 92, OUTLINE))
    p.append(ant(58, 28, 48, 16))
    p.append(ant(70, 28, 80, 16))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 water-strider
def water_strider():
    p = []
    # linha d'água
    p.append(line(12, 84, 116, 84, FAM["ciano"][0], sw=4))
    p.append(line(12, 96, 116, 96, FAM["ciano"][2], sw=4))
    # pernas bem longas tocando a água
    p.append(legs([(52, 62, 22, 82), (58, 64, 36, 108), (70, 64, 92, 108), (76, 62, 106, 82)], sw=4))
    # covinhas na água onde as pernas tocam
    for (x, y) in [(22, 84), (106, 84)]:
        p.append(circ_fill(x, y, 4, FAM["ciano"][0]))
    # corpo fino
    p.append(rect_fill(48, 56, 32, 10, 5, NEUTRAL_DARK))
    p.append(rect_fill(48, 62, 32, 4, 2, NEUTRAL_MID))
    p.append(rect(48, 56, 32, 10, 5, "none", sw=4))
    p.append(circ_fill(80, 61, 4, NEUTRAL_DARK))
    p.append(circ(80, 61, 4, "none", sw=4))
    p.append(circ_fill(81, 60, 1, WHITE))
    p.append(ant(82, 58, 94, 48))
    p.append(ant(82, 64, 94, 74))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 39 diving-beetle
def diving_beetle():
    b, bs, bl = FAM["azul"]
    p = []
    # patas traseiras achatadas (remos)
    p.append(path_fill("M 36 84 Q 22 92 18 104 Q 30 108 40 98 Z", bs))
    p.append(path("M 36 84 Q 22 92 18 104 Q 30 108 40 98 Z", "none", sw=4))
    p.append(path_fill("M 92 84 Q 106 92 110 104 Q 98 108 88 98 Z", bs))
    p.append(path("M 92 84 Q 106 92 110 104 Q 98 108 88 98 Z", "none", sw=4))
    p.append(legs([(38, 58, 20, 48), (38, 72, 18, 74), (90, 58, 108, 48), (90, 72, 110, 74)]))
    p += ell(64, 66, 32, 40, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # borda amarela do élitro
    p.append(path(ell_d(64, 66, 25, 33), "none", sw=4, stroke=FAM["amarelo"][0]))
    p.append(line(64, 32, 64, 98, OUTLINE))
    p += ball(64, 28, 12, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(59, 26, 4))
    p.append(eye(69, 26, 4))
    p.append(ant(58, 18, 48, 10))
    p.append(ant(70, 18, 80, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 longhorn-beetle
def longhorn_beetle():
    p = []
    # antenas bem longas varrendo para trás
    p.append(double_path("M 58 32 C 40 60 30 84 22 106", NEUTRAL_DARK, w=5, ow=12))
    p.append(double_path("M 70 32 C 88 60 98 84 106 106", NEUTRAL_DARK, w=5, ow=12))
    p.append(beetle_legs())
    p += ell(64, 70, 26, 36, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # faixas claras no élitro
    p.append(path("M 42 58 Q 64 66 86 58", "none", sw=6, stroke=NEUTRAL_MID))
    p.append(path("M 42 78 Q 64 86 86 78", "none", sw=6, stroke=NEUTRAL_MID))
    p.append(line(64, 38, 64, 104, OUTLINE))
    p += ball(64, 32, 11, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(59, 30, 4))
    p.append(eye(69, 30, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 rhinoceros-beetle
def rhinoceros_beetle():
    p = []
    # chifre grande curvado para cima + forquilha
    p.append(double_path("M 64 36 C 64 22 74 16 88 18", NEUTRAL_DARK, w=10, ow=18))
    p.append(double_path("M 74 26 L 68 18", NEUTRAL_DARK, w=7, ow=14))
    p.append(beetle_legs())
    p += ell(64, 72, 30, 34, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(64, 42, 64, 104, OUTLINE))
    p += ball(64, 36, 12, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(59, 34, 4))
    p.append(eye(69, 34, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 jewel-beetle
def jewel_beetle():
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(beetle_legs())
    p += ell(64, 68, 30, 40, g, gs, gl)
    # faixas iridescentes
    p.append(path("M 38 56 Q 64 64 90 56", "none", sw=7, stroke=c))
    p.append(path("M 38 76 Q 64 84 90 76", "none", sw=7, stroke=c))
    p.append(path("M 40 96 Q 64 103 88 96", "none", sw=5, stroke=cl))
    p.append(line(64, 32, 64, 106, OUTLINE))
    p += ball(64, 28, 12, c, cs, cl)
    p.append(eye(59, 26, 4))
    p.append(eye(69, 26, 4))
    p.append(ant(58, 18, 48, 10))
    p.append(ant(70, 18, 80, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 weevil
def weevil():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(legs([(44, 66, 26, 60), (44, 80, 26, 92), (46, 92, 34, 104),
                   (84, 66, 102, 60), (84, 80, 102, 92), (82, 92, 94, 104)]))
    p += ball(64, 72, 30, o, o_s, o_l)
    p += ball(64, 42, 12, o, o_s, o_l)
    # focinho longo curvado para baixo
    p.append(double_path("M 64 50 C 64 62 58 70 48 76", o, w=10, ow=18))
    p.append(circ_fill(46, 78, 5, o_s))
    # antenas cotoveladas no focinho
    p.append(line(56, 62, 44, 52, OUTLINE, sw=4))
    p.append(line(44, 52, 36, 54, OUTLINE, sw=4))
    p.append(line(72, 62, 84, 52, OUTLINE, sw=4))
    p.append(line(84, 52, 92, 54, OUTLINE, sw=4))
    p.append(eye(59, 40, 4))
    p.append(eye(69, 40, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 bark-beetle
def bark_beetle():
    p = []
    p.append(legs([(44, 48, 26, 40), (44, 64, 24, 66), (44, 82, 28, 94),
                   (84, 48, 102, 40), (84, 64, 104, 66), (84, 82, 100, 94)]))
    # corpo cilíndrico com estrias
    p.append(rect_fill(44, 30, 40, 68, 12, NEUTRAL_DARK))
    p.append(rect_fill(44, 82, 40, 16, 8, NEUTRAL_MID))
    p.append(light_line(50, 38, 50, 60, NEUTRAL_LIGHT, sw=5))
    p.append(rect(44, 30, 40, 68, 12, "none"))
    p.append(line(56, 32, 56, 96, OUTLINE))
    p.append(line(64, 32, 64, 96, OUTLINE))
    p.append(line(72, 32, 72, 96, OUTLINE))
    p += ball(64, 26, 10, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(eye(60, 24, 3))
    p.append(eye(68, 24, 3))
    p.append(ant(58, 18, 50, 10))
    p.append(ant(70, 18, 78, 10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 click-beetle
def click_beetle():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(legs([(44, 60, 26, 52), (44, 76, 24, 80), (46, 90, 32, 104),
                   (84, 60, 102, 52), (84, 76, 104, 80), (82, 90, 96, 104)]))
    # corpo alongado
    d = "M 64 22 Q 84 30 84 62 Q 84 96 64 106 Q 44 96 44 62 Q 44 30 64 22 Z"
    p.append(path_fill(d, o))
    p.append(path_fill("M 48 88 Q 64 98 80 88 Q 76 102 64 106 Q 52 102 48 88 Z", o_s))
    p.append(light_line(52, 34, 58, 48, o_l, sw=6))
    p.append(path(d, "none"))
    # cantos pontudos do tórax
    p.append(polygon("46,44 34,52 48,56", o_s, sw=4))
    p.append(polygon("82,44 94,52 80,56", o_s, sw=4))
    p.append(line(64, 56, 64, 102, OUTLINE))
    p.append(path("M 48 66 Q 64 72 80 66", "none", sw=4, stroke=OUTLINE))
    p += ball(64, 30, 11, o, o_s, o_l)
    p.append(eye(59, 28, 4))
    p.append(eye(69, 28, 4))
    p.append(ant(58, 20, 50, 12))
    p.append(ant(70, 20, 78, 12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 glowworm
def glowworm():
    g, gs, gl = FAM["verde"]
    a_l = FAM["amarelo"][2]
    p = []
    p.append(legs([(26, 84, 22, 96), (46, 86, 44, 98), (64, 86, 64, 98),
                   (82, 86, 84, 98), (100, 84, 104, 96)], sw=4))
    # segmentos luminosos
    for (x, r) in [(24, 13), (42, 14), (62, 15), (82, 14), (100, 13)]:
        p += ball(x, 70, r, g, gs, gl)
        p.append(circ_fill(x, 62, 4, a_l))
    # cabecinha escura à direita
    p.append(circ_fill(108, 66, 8, NEUTRAL_DARK))
    p.append(circ(108, 66, 8, "none", sw=4))
    p.append(circ_fill(109, 64, 2, WHITE))
    p.append(ant(110, 58, 114, 50))
    p.append(sp(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- 47 red-ant
def red_ant():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(legs([(30, 78, 14, 66), (34, 88, 20, 104), (56, 80, 44, 98),
                   (70, 76, 84, 92), (88, 62, 104, 50), (92, 72, 110, 84)], sw=5))
    # três segmentos em diagonal
    p += ball(30, 80, 15, v, vs, vl)
    p += ball(62, 66, 17, v, vs, vl)
    p += ball(96, 50, 14, v, vs, vl)
    p.append(eye(100, 46, 4))
    p.append(ant(102, 38, 112, 26))
    p.append(ant(92, 38, 86, 26))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 48 army-ant
def army_ant():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # mandíbulas grandes em pinça
    p.append(double_path("M 100 44 C 108 36 112 28 110 20", NEUTRAL_DARK, w=7, ow=14))
    p.append(double_path("M 104 54 C 110 52 114 46 112 38", NEUTRAL_DARK, w=7, ow=14))
    p.append(legs([(28, 74, 12, 62), (32, 86, 18, 102), (54, 78, 42, 96),
                   (68, 72, 82, 88), (84, 58, 100, 46), (88, 68, 106, 80)], sw=5))
    # três segmentos em diagonal (sentido oposto ao red-ant)
    p += ball(28, 78, 14, o, o_s, o_l)
    p += ball(60, 64, 16, o, o_s, o_l)
    p += ball(92, 50, 13, o, o_s, o_l)
    p.append(eye(96, 46, 4))
    p.append(ant(98, 38, 104, 24))
    p.append(ant(88, 38, 80, 26))
    p.append(sp(18, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- 49 tarantula
def tarantula():
    p = []
    # 8 pernas grossas e peludas
    p.append(legs([(50, 46, 26, 32), (48, 58, 20, 58), (50, 74, 24, 86), (54, 90, 36, 108),
                   (78, 46, 102, 32), (80, 58, 108, 58), (78, 74, 104, 86), (74, 90, 92, 108)], sw=7))
    # pelos no abdômen (tracinhos)
    p += ball(64, 82, 24, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(48, 70, 42, 62, OUTLINE))
    p.append(line(80, 70, 86, 62, OUTLINE))
    p.append(line(48, 92, 42, 100, OUTLINE))
    p.append(line(80, 92, 86, 100, OUTLINE))
    # cefalotórax
    p += ball(64, 48, 16, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    # olhos
    p.append(circ_fill(58, 46, 3, WHITE))
    p.append(circ_fill(70, 46, 3, WHITE))
    p.append(circ_fill(58, 46, 1, OUTLINE))
    p.append(circ_fill(70, 46, 1, OUTLINE))
    # presas
    p.append(polygon("56,62 62,62 59,74", WHITE, sw=4))
    p.append(polygon("66,62 72,62 69,74", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 wolf-spider
def wolf_spider():
    p = []
    # 8 pernas mais finas, estendidas
    p.append(legs([(50, 48, 24, 36), (48, 60, 18, 60), (50, 74, 22, 88), (54, 90, 34, 108),
                   (78, 48, 104, 36), (80, 60, 110, 60), (78, 74, 106, 88), (74, 90, 94, 108)], sw=5))
    p += ball(64, 80, 22, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    # listra clara no abdômen
    p.append(line(64, 62, 64, 98, NEUTRAL_LIGHT, sw=5))
    p.append(path("M 50 74 Q 64 80 78 74", "none", sw=4, stroke=OUTLINE))
    p += ball(64, 48, 14, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    # padrão de olhos: 2 grandes + 4 pequenos
    p.append(circ_fill(58, 44, 4, OUTLINE))
    p.append(circ_fill(70, 44, 4, OUTLINE))
    p.append(circ_fill(52, 52, 2, OUTLINE))
    p.append(circ_fill(64, 52, 2, OUTLINE))
    p.append(circ_fill(76, 52, 2, OUTLINE))
    p.append(circ_fill(58, 43, 1, WHITE))
    p.append(circ_fill(70, 43, 1, WHITE))
    # presas pequenas
    p.append(polygon("58,60 63,60 60,68", OUTLINE, sw=4))
    p.append(polygon("65,60 70,60 68,68", OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

INSECTS = [
    ("beetle", beetle), ("stag-beetle", stag_beetle), ("firefly", firefly),
    ("dragonfly", dragonfly), ("moth", moth), ("caterpillar", caterpillar),
    ("cocoon", cocoon), ("grasshopper", grasshopper), ("cricket", cricket),
    ("cicada", cicada), ("mantis", mantis), ("cockroach", cockroach),
    ("termite", termite), ("flea", flea), ("tick", tick), ("louse", louse),
    ("bedbug", bedbug), ("mosquito", mosquito), ("fly", fly), ("gnat", gnat),
    ("hornet", hornet), ("wasp", wasp), ("bumblebee", bumblebee),
    ("carpenter-bee", carpenter_bee), ("honeybee", honeybee),
    ("monarch", monarch), ("swallowtail", swallowtail),
    ("blue-morpho", blue_morpho), ("centipede", centipede),
    ("millipede", millipede), ("earwig", earwig), ("silverfish", silverfish),
    ("pillbug", pillbug), ("woodlouse", woodlouse), ("aphid", aphid),
    ("leafhopper", leafhopper), ("planthopper", planthopper),
    ("water-strider", water_strider), ("diving-beetle", diving_beetle),
    ("longhorn-beetle", longhorn_beetle),
    ("rhinoceros-beetle", rhinoceros_beetle), ("jewel-beetle", jewel_beetle),
    ("weevil", weevil), ("bark-beetle", bark_beetle),
    ("click-beetle", click_beetle), ("glowworm", glowworm),
    ("red-ant", red_ant), ("army-ant", army_ant), ("tarantula", tarantula),
    ("wolf-spider", wolf_spider),
]

if __name__ == "__main__":
    assert len(INSECTS) == 50, len(INSECTS)
    for name, fn in INSECTS:
        save(name, fn())
