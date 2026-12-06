#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de CRIATURAS MÍTICAS E FANTASIA (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg
(só grava se o arquivo ainda não existir — nunca sobrescreve).
Humanoides: pessoa padrão (cabeça círculo + ombros), variando chapéu/
ferramenta/cor. Cada criatura tem um traço distintivo claro.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("PULAR (já existe):", name)
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

# ------------------------------------------------------------- auxiliares
def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def head_circ(cx, cy, r, base, shadow, light):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def head_ell(cx, cy, rx, ry, base, shadow, light):
    return [ell_fill(cx, cy, rx, ry, base),
            ell_fill(cx, cy + ry * 0.5, rx * 0.72, ry * 0.32, shadow),
            light_line(round(cx - rx * 0.55), round(cy - ry * 0.45),
                       round(cx - rx * 0.2), round(cy - ry * 0.7), light, sw=8),
            ell(cx, cy, rx, ry, "none")]

def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def eyes(y, dx, r=5):
    return eye(64 - dx, y, r) + eye(64 + dx, y, r)

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def person(fam, hair="short", hair_c="#8A97B1", skin=NEUTRAL_LIGHT):
    """Pessoa padrão: ombros em cúpula + cabeça círculo + rosto."""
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
    if hair == "short":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
    elif hair == "long":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
        p.append(rect(38, 44, 10, 46, 5, hair_c, sw=4))
        p.append(rect(80, 44, 10, 46, 5, hair_c, sw=4))
    elif hair == "curly":
        p.append(circ(64, 22, 6, hair_c, sw=4))
    p.append(circ_fill(56, 44, 3, OUTLINE))
    p.append(circ_fill(72, 44, 3, OUTLINE))
    p.append(path("M 57 55 Q 64 61 71 55", "none", sw=4, stroke=OUTLINE))
    return p

# ---------------------------------------------------------------- 1 dragon
def dragon():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas atrás
    p.append(path_fill("M 30 78 Q 10 52 20 26 Q 34 44 44 58 Q 40 72 30 78 Z", vs))
    p.append(path("M 30 78 Q 10 52 20 26 Q 34 44 44 58 Q 40 72 30 78 Z", "none"))
    p.append(path_fill("M 98 78 Q 118 52 108 26 Q 94 44 84 58 Q 88 72 98 78 Z", vs))
    p.append(path("M 98 78 Q 118 52 108 26 Q 94 44 84 58 Q 88 72 98 78 Z", "none"))
    # chifres amarelos
    p.append(polygon("44,44 34,14 56,36", a))
    p.append(polygon("84,44 94,14 72,36", a))
    p += head_ell(64, 68, 34, 30, v, vs, vl)
    # focinho
    p.append(ell(64, 84, 20, 12, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(58, 82, 3, OUTLINE))
    p.append(circ_fill(70, 82, 3, OUTLINE))
    # presas
    p.append(polygon("52,94 58,94 55,102", WHITE, sw=4))
    p.append(polygon("70,94 76,94 73,102", WHITE, sw=4))
    # sobrancelhas bravas + olhos
    p.append(line(46, 56, 58, 61, OUTLINE))
    p.append(line(82, 56, 70, 61, OUTLINE))
    p.append(eye(52, 64))
    p.append(eye(76, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 unicorn
def unicorn():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # orelhas
    p.append(polygon("40,48 32,24 54,40", WHITE))
    p.append(polygon("88,48 96,24 74,40", WHITE))
    # crina rosa (lado esquerdo)
    p.append(path_fill("M 36 48 Q 18 70 26 100 Q 40 90 42 68 Q 40 54 36 48 Z", r))
    p.append(path("M 36 48 Q 18 70 26 100 Q 40 90 42 68 Q 40 54 36 48 Z", "none"))
    p.append(path_fill("M 92 48 Q 108 66 100 94 Q 90 86 90 66 Q 91 52 92 48 Z", r))
    p.append(path("M 92 48 Q 108 66 100 94 Q 90 86 90 66 Q 91 52 92 48 Z", "none"))
    p += head_ell(64, 72, 30, 32, WHITE, NEUTRAL_MID, WHITE)
    # chifre dourado em espiral
    p.append(polygon("64,44 57,12 71,12", a))
    p.append(line(60, 34, 68, 30, OUTLINE))
    p.append(line(61, 26, 67, 22, OUTLINE))
    # focinho rosa
    p.append(ell(64, 88, 18, 11, rl, sw=4))
    p.append(circ_fill(58, 86, 3, OUTLINE))
    p.append(circ_fill(70, 86, 3, OUTLINE))
    p.append(eye(52, 68))
    p.append(eye(76, 68))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 griffin
def griffin():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas atrás
    p.append(path_fill("M 32 80 Q 12 56 22 30 Q 36 46 46 60 Q 42 74 32 80 Z", os_))
    p.append(path("M 32 80 Q 12 56 22 30 Q 36 46 46 60 Q 42 74 32 80 Z", "none"))
    p.append(path_fill("M 96 80 Q 116 56 106 30 Q 92 46 82 60 Q 86 74 96 80 Z", os_))
    p.append(path("M 96 80 Q 116 56 106 30 Q 92 46 82 60 Q 86 74 96 80 Z", "none"))
    # crista de penas
    p.append(polygon("56,42 50,20 62,38", os_))
    p.append(polygon("64,40 64,14 72,38", os_))
    p.append(polygon("72,42 78,20 66,38", os_))
    p += head_ell(64, 66, 30, 28, o, os_, ol)
    # bico adunco amarelo
    p.append(polygon("52,74 76,74 64,94", a))
    p.append(line(64, 94, 64, 100, OUTLINE))
    # sobrancelhas + olhos
    p.append(line(46, 56, 58, 60, OUTLINE))
    p.append(line(82, 56, 70, 60, OUTLINE))
    p.append(eye(52, 64))
    p.append(eye(76, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 phoenix
def phoenix():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas de fogo atrás
    p.append(path_fill("M 34 82 Q 12 58 22 28 Q 38 46 48 62 Q 44 76 34 82 Z", v))
    p.append(path("M 34 82 Q 12 58 22 28 Q 38 46 48 62 Q 44 76 34 82 Z", "none"))
    p.append(path_fill("M 94 82 Q 116 58 106 28 Q 90 46 80 62 Q 84 76 94 82 Z", v))
    p.append(path("M 94 82 Q 116 58 106 28 Q 90 46 80 62 Q 84 76 94 82 Z", "none"))
    # crista de chamas
    p.append(path_fill("M 48 52 Q 42 28 56 16 Q 54 32 64 26 Q 62 40 72 34 Q 76 44 66 54 Z", v))
    p.append(path("M 48 52 Q 42 28 56 16 Q 54 32 64 26 Q 62 40 72 34 Q 76 44 66 54 Z", "none"))
    p.append(path_fill("M 58 50 Q 56 34 64 28 Q 66 38 70 50 Z", a))
    p += head_circ(64, 70, 26, o, os_, ol)
    # bico
    p.append(polygon("56,74 72,74 64,86", a))
    p.append(eye(54, 66))
    p.append(eye(74, 66))
    # penas da cauda
    p.append(polygon("50,92 44,112 56,108", v, sw=4))
    p.append(polygon("64,94 64,114 72,94", o, sw=4))
    p.append(polygon("78,92 84,112 72,108", v, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 kraken
def kraken():
    r, rs, rl = FAM["roxo"]
    p = []
    # cúpula
    p.append(path_fill("M 22 88 A 42 42 0 0 1 106 88 Z", r))
    p.append(shadow_cap_circle(64, 88, 42, 78, rs))
    p.append(light_line(36, 62, 50, 50, rl, sw=8))
    p.append(path("M 22 88 A 42 42 0 0 1 106 88 Z", "none"))
    # tentáculos
    p.append(path("M 34 88 Q 26 102 34 114", "none", sw=10, stroke=r))
    p.append(path("M 48 88 Q 44 100 50 112", "none", sw=10, stroke=r))
    p.append(path("M 64 88 Q 64 100 64 112", "none", sw=10, stroke=r))
    p.append(path("M 80 88 Q 84 100 78 112", "none", sw=10, stroke=r))
    p.append(path("M 94 88 Q 102 102 94 114", "none", sw=10, stroke=r))
    # ventosas
    p.append(circ_fill(34, 106, 3, NEUTRAL_LIGHT))
    p.append(circ_fill(50, 104, 3, NEUTRAL_LIGHT))
    p.append(circ_fill(78, 104, 3, NEUTRAL_LIGHT))
    p.append(circ_fill(94, 106, 3, NEUTRAL_LIGHT))
    # olhos grandes
    p.append(circ(48, 64, 9, WHITE))
    p.append(circ_fill(48, 64, 4, OUTLINE))
    p.append(circ(80, 64, 9, WHITE))
    p.append(circ_fill(80, 64, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 hydra
def hydra():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # pescoços
    p.append(double_path("M 44 96 Q 36 66 36 44", g, w=12, ow=22))
    p.append(double_path("M 64 96 L 64 36", g, w=12, ow=22))
    p.append(double_path("M 84 96 Q 92 66 92 44", g, w=12, ow=22))
    # corpo
    p.append(ell(64, 104, 36, 12, g))
    # cabeças
    p += head_circ(36, 34, 15, g, gs, gl)
    p += head_circ(64, 26, 15, g, gs, gl)
    p += head_circ(92, 34, 15, g, gs, gl)
    # olhos
    p.append(eye(30, 32, 4))
    p.append(eye(42, 32, 4))
    p.append(eye(58, 24, 4))
    p.append(eye(70, 24, 4))
    p.append(eye(86, 32, 4))
    p.append(eye(98, 32, 4))
    # línguas bifurcadas
    p.append(line(36, 46, 36, 54, v))
    p.append(line(36, 54, 31, 60, v))
    p.append(line(36, 54, 41, 60, v))
    p.append(line(64, 38, 64, 46, v))
    p.append(line(64, 46, 59, 52, v))
    p.append(line(64, 46, 69, 52, v))
    p.append(line(92, 46, 92, 54, v))
    p.append(line(92, 54, 87, 60, v))
    p.append(line(92, 54, 97, 60, v))
    p.append(sp(110, 104, 8))
    return "".join(p)

# ---------------------------------------------------------------- 7 cerberus
def cerberus():
    p = []
    # corpo/ombros
    p.append(path_fill("M 14 112 A 50 50 0 0 1 114 112 Z", NEUTRAL_MID))
    p.append(rect_fill(22, 100, 84, 12, 6, NEUTRAL_DARK))
    p.append(path("M 14 112 A 50 50 0 0 1 114 112 Z", "none"))
    # orelhas das três cabeças
    for cx in (32, 64, 96):
        p.append(polygon(f"{cx-12},{40 if cx==64 else 48} {cx-6},{24 if cx==64 else 32} {cx+2},{40 if cx==64 else 48}", NEUTRAL_DARK))
        p.append(polygon(f"{cx+12},{40 if cx==64 else 48} {cx+6},{24 if cx==64 else 32} {cx-2},{40 if cx==64 else 48}", NEUTRAL_DARK))
    p += head_circ(32, 56, 17, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p += head_circ(64, 48, 17, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p += head_circ(96, 56, 17, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    # focinhos
    for cx, cy in ((32, 64), (64, 56), (96, 64)):
        p.append(ell(cx, cy, 10, 7, NEUTRAL_LIGHT, sw=4))
        p.append(circ_fill(cx, cy - 3, 3, OUTLINE))
    # olhos vermelhos
    for cx, cy in ((25, 52), (39, 52), (57, 44), (71, 44), (89, 52), (103, 52)):
        p.append(circ_fill(cx, cy, 4, FAM["vermelho"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 minotaur
def minotaur():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifres grandes curvados
    p.append(path_fill("M 40 46 Q 16 32 20 12 Q 38 22 48 38 Z", NEUTRAL_LIGHT))
    p.append(path("M 40 46 Q 16 32 20 12 Q 38 22 48 38 Z", "none"))
    p.append(path_fill("M 88 46 Q 112 32 108 12 Q 90 22 80 38 Z", NEUTRAL_LIGHT))
    p.append(path("M 88 46 Q 112 32 108 12 Q 90 22 80 38 Z", "none"))
    # orelhas
    p.append(ell(32, 64, 8, 6, os_, sw=4))
    p.append(ell(96, 64, 8, 6, os_, sw=4))
    p += head_ell(64, 66, 32, 30, o, os_, ol)
    # focinho + argola
    p.append(ell(64, 82, 20, 13, FAM["laranja"][2], sw=4))
    p.append(circ(64, 88, 6, a, sw=4))
    p.append(circ_fill(57, 80, 3, OUTLINE))
    p.append(circ_fill(71, 80, 3, OUTLINE))
    # sobrancelhas + olhos
    p.append(line(46, 56, 58, 61, OUTLINE))
    p.append(line(82, 56, 70, 61, OUTLINE))
    p.append(eye(52, 64))
    p.append(eye(76, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 centaur
def centaur():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # corpo de cavalo
    p.append(ell(64, 88, 40, 20, o))
    # pernas
    for x, h in ((30, 14), (48, 12), (72, 12), (90, 14)):
        p.append(rect(x, 100, 8, h, 4, os_, sw=4))
    # cauda
    p.append(path("M 26 82 Q 12 94 18 112", "none", sw=8, stroke=os_))
    # torso humano
    p.append(path_fill("M 44 54 Q 64 46 84 54 L 84 68 L 44 68 Z", g))
    p.append(path("M 44 54 Q 64 46 84 54 L 84 68 L 44 68 Z", "none"))
    p.append(circ_fill(64, 36, 15, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 36, 15, 42, NEUTRAL_DARK))
    p.append(light_line(54, 26, 60, 22, WHITE, sw=6))
    p.append(circ(64, 36, 15, "none"))
    p.append(path("M 49 36 A 15 15 0 0 1 79 36 Q 64 28 49 36 Z", "#8A97B1", sw=4))
    p.append(circ_fill(58, 34, 3, OUTLINE))
    p.append(circ_fill(70, 34, 3, OUTLINE))
    p.append(path("M 59 42 Q 64 46 69 42", "none", sw=4, stroke=OUTLINE))
    # crina do cavalo
    p.append(path("M 88 72 Q 98 78 98 90", "none", sw=6, stroke=os_))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 10 faun
def faun():
    g, gs, gl = FAM["verde"]
    p = person(FAM["verde"], hair="none")
    # chifres de bode
    p.append(path_fill("M 46 34 Q 36 22 42 10 Q 52 18 52 32 Z", FAM["amarelo"][0]))
    p.append(path("M 46 34 Q 36 22 42 10 Q 52 18 52 32 Z", "none", sw=4))
    p.append(path_fill("M 82 34 Q 92 22 86 10 Q 76 18 76 32 Z", FAM["amarelo"][0]))
    p.append(path("M 82 34 Q 92 22 86 10 Q 76 18 76 32 Z", "none", sw=4))
    # orelhas de bode
    p.append(ell(40, 48, 7, 5, gs, sw=4))
    p.append(ell(88, 48, 7, 5, gs, sw=4))
    # coroa de folhas
    p.append(polygon("64,26 58,12 70,12", gl, sw=4))
    p.append(polygon("52,28 42,18 56,34", gl, sw=4))
    p.append(polygon("76,28 86,18 72,34", gl, sw=4))
    # barba
    p.append(path_fill("M 50 58 Q 64 66 78 58 L 74 74 Q 64 84 54 74 Z", gs))
    p.append(path("M 50 58 Q 64 66 78 58 L 74 74 Q 64 84 54 74 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 satyr
def satyr():
    r, rs, rl = FAM["roxo"]
    p = person(FAM["roxo"], hair="short", hair_c="#1B2433")
    # chifrezinhos
    p.append(polygon("48,32 42,16 56,28", FAM["amarelo"][0], sw=4))
    p.append(polygon("80,32 86,16 72,28", FAM["amarelo"][0], sw=4))
    # orelhas pontudas
    p.append(polygon("42,46 28,38 42,58", NEUTRAL_LIGHT, sw=4))
    p.append(polygon("86,46 100,38 86,58", NEUTRAL_LIGHT, sw=4))
    # flauta de pã na diagonal, na boca
    p.append(polygon("54,62 88,44 92,52 58,70", FAM["amarelo"][0], sw=4))
    p.append(line(64, 58, 68, 64, OUTLINE))
    p.append(line(72, 54, 76, 60, OUTLINE))
    p.append(line(80, 50, 84, 56, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 cyclops
def cyclops():
    b, bs, bl = FAM["azul"]
    p = person(FAM["azul"], hair="short", hair_c="#1B2433")
    # um único olho grande no centro
    p.append(circ(64, 46, 11, WHITE))
    p.append(circ_fill(64, 46, 5, OUTLINE))
    p.append(circ_fill(62, 44, 2, WHITE))
    p.append(line(48, 30, 80, 30, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 medusa
def medusa():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # serpentes do cabelo (traços + cabecinhas)
    for d, hx, hy in (
        ("M 48 34 Q 36 22 28 12", 28, 12),
        ("M 56 28 Q 52 16 50 14", 50, 14),
        ("M 64 26 Q 64 14 64 14", 64, 14),
        ("M 72 28 Q 76 16 78 14", 78, 14),
        ("M 80 34 Q 92 22 100 12", 100, 12),
        ("M 44 44 Q 30 44 22 36", 22, 36),
        ("M 84 44 Q 98 44 106 36", 106, 36),
    ):
        p.append(path(d, "none", sw=8, stroke=g))
        p.append(circ(hx, hy, 6, g, sw=4))
        p.append(circ_fill(hx - 2, hy - 1, 1, OUTLINE))
        p.append(circ_fill(hx + 2, hy - 1, 1, OUTLINE))
    # rosto
    p += head_circ(64, 52, 22, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(eye(56, 50, 4))
    p.append(eye(72, 50, 4))
    # língua bifurcada
    p.append(line(64, 62, 64, 70, v))
    p.append(line(64, 70, 59, 76, v))
    p.append(line(64, 70, 69, 76, v))
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", g))
    p.append(rect_fill(30, 100, 68, 12, 6, gs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    p.append(sp(112, 104, 8))
    return "".join(p)

# ---------------------------------------------------------------- 14 sphinx
def sphinx():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    # nemes (lenço listrado)
    p.append(path_fill("M 40 28 L 88 28 L 100 72 L 28 72 Z", b))
    p.append(line(38, 42, 90, 42, bl, sw=4))
    p.append(line(34, 56, 94, 56, bl, sw=4))
    p.append(path("M 40 28 L 88 28 L 100 72 L 28 72 Z", "none"))
    # rosto
    p += head_circ(64, 46, 20, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(eye(56, 44, 4))
    p.append(eye(72, 44, 4))
    p.append(path("M 57 55 Q 64 60 71 55", "none", sw=4, stroke=OUTLINE))
    # corpo de leão
    p.append(ell(64, 96, 38, 16, a))
    p.append(rect(40, 104, 14, 10, 5, a_s, sw=4))
    p.append(rect(74, 104, 14, 10, 5, a_s, sw=4))
    # cauda com tufo
    p.append(path("M 100 90 Q 114 84 112 68", "none", sw=8, stroke=a))
    p.append(circ_fill(112, 66, 6, o))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 pegasus
def pegasus():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas brancas atrás
    p.append(path_fill("M 40 80 Q 12 60 16 30 Q 34 42 46 58 Q 44 72 40 80 Z", WHITE))
    p.append(path("M 40 80 Q 12 60 16 30 Q 34 42 46 58 Q 44 72 40 80 Z", "none"))
    p.append(path_fill("M 88 80 Q 116 60 112 30 Q 94 42 82 58 Q 84 72 88 80 Z", WHITE))
    p.append(path("M 88 80 Q 116 60 112 30 Q 94 42 82 58 Q 84 72 88 80 Z", "none"))
    # penas das asas
    p.append(line(28, 48, 40, 60, NEUTRAL_MID))
    p.append(line(100, 48, 88, 60, NEUTRAL_MID))
    # orelhas
    p.append(polygon("42,48 34,24 56,40", WHITE))
    p.append(polygon("86,48 94,24 72,40", WHITE))
    # crina dourada
    p.append(path_fill("M 38 44 Q 28 66 34 96 Q 44 86 42 64 Q 40 50 38 44 Z", a))
    p.append(path("M 38 44 Q 28 66 34 96 Q 44 86 42 64 Q 40 50 38 44 Z", "none"))
    p += head_ell(64, 70, 28, 30, WHITE, NEUTRAL_MID, WHITE)
    # focinho
    p.append(ell(64, 86, 16, 10, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(58, 84, 3, OUTLINE))
    p.append(circ_fill(70, 84, 3, OUTLINE))
    p.append(eye(52, 66))
    p.append(eye(76, 66))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 chimera
def chimera():
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # ombros
    p.append(path_fill("M 30 112 A 34 34 0 0 1 98 112 Z", o))
    p.append(path("M 30 112 A 34 34 0 0 1 98 112 Z", "none"))
    # cabeça de bode (esquerda, maior)
    p.append(polygon("20,34 12,14 28,26", NEUTRAL_LIGHT, sw=4))
    p.append(polygon("32,34 40,14 24,26", NEUTRAL_LIGHT, sw=4))
    p.append(circ(26, 44, 14, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(21, 42, 2, OUTLINE))
    p.append(circ_fill(31, 42, 2, OUTLINE))
    # cauda de serpente (direita, maior)
    p.append(path("M 96 84 Q 112 88 110 100", "none", sw=10, stroke=g))
    p.append(circ(110, 102, 10, g, sw=4))
    p.append(circ_fill(107, 100, 1, OUTLINE))
    p.append(circ_fill(113, 100, 1, OUTLINE))
    p.append(line(110, 110, 110, 116, FAM["vermelho"][0]))
    # juba de leão + cabeça
    p.append(circ(64, 62, 36, os_, sw=6))
    p += head_circ(64, 62, 24, o, os_, ol)
    p.append(ell(64, 72, 14, 9, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(64, 68, 3, OUTLINE))
    p.append(eye(54, 58))
    p.append(eye(74, 58))
    p.append(sp(110, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 17 basilisk
def basilisk():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # coroa dourada
    p.append(polygon("48,34 52,14 60,30 64,10 68,30 76,14 80,34", a))
    # cabeça
    p += head_ell(64, 54, 26, 18, g, gs, gl)
    # olhos vermelhos
    p.append(circ(54, 50, 6, v, sw=4))
    p.append(circ_fill(54, 50, 2, OUTLINE))
    p.append(circ(74, 50, 6, v, sw=4))
    p.append(circ_fill(74, 50, 2, OUTLINE))
    # presas + língua
    p.append(polygon("56,64 60,64 58,72", WHITE, sw=4))
    p.append(polygon("68,64 72,64 70,72", WHITE, sw=4))
    p.append(line(64, 66, 64, 74, v))
    # corpo enrolado
    p.append(ell(64, 88, 36, 14, g))
    p.append(ell(64, 104, 28, 10, gs, sw=4))
    p.append(line(40, 88, 88, 88, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 wyvern
def wyvern():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asa grande
    p.append(path_fill("M 54 74 Q 36 48 30 24 Q 44 34 54 52 Q 58 64 54 74 Z", gs))
    p.append(path("M 54 74 Q 36 48 30 24 Q 44 34 54 52 Q 58 64 54 74 Z", "none"))
    p.append(line(38, 40, 50, 58, g, sw=4))
    # cauda com ponta de flecha
    p.append(path("M 32 84 Q 16 88 14 102", "none", sw=8, stroke=g))
    p.append(polygon("14,100 10,114 22,114", v))
    # corpo
    p.append(ell(64, 82, 34, 18, g))
    # pernas (só duas: wyvern)
    p.append(rect(52, 96, 9, 16, 4, gs, sw=4))
    p.append(rect(72, 96, 9, 16, 4, gs, sw=4))
    # pescoço + cabeça maior
    p.append(path_fill("M 74 76 L 88 56 L 98 66 L 84 82 Z", g))
    p.append(path("M 74 76 L 88 56 L 98 66 L 84 82 Z", "none", sw=4))
    p.append(circ(90, 50, 17, g))
    p.append(polygon("96,36 106,18 100,40", a, sw=4))
    p.append(eye(94, 48, 4))
    p.append(path("M 96,58 Q 102,62 106,58", "none", sw=4, stroke=OUTLINE))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 19 fairy
def fairy():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas
    p.append(ell(42, 50, 12, 20, rl, sw=4))
    p.append(ell(86, 50, 12, 20, rl, sw=4))
    p.append(ell(40, 52, 6, 12, WHITE, sw=4))
    p.append(ell(88, 52, 6, 12, WHITE, sw=4))
    # cabeça
    p += head_circ(64, 42, 14, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(path("M 50 42 A 14 14 0 0 1 78 42 Q 64 34 50 42 Z", r, sw=4))
    p.append(circ_fill(59, 40, 2, OUTLINE))
    p.append(circ_fill(69, 40, 2, OUTLINE))
    p.append(path("M 60 47 Q 64 50 68 47", "none", sw=4, stroke=OUTLINE))
    # vestido
    p.append(path_fill("M 64 56 L 84 98 L 44 98 Z", r))
    p.append(line(52, 80, 76, 80, rs, sw=4))
    p.append(path("M 64 56 L 84 98 L 44 98 Z", "none"))
    # varinha com estrela
    p.append(line(84, 68, 102, 48, a))
    d, _ = star5_path(104, 44, 9, 4)
    p.append(path(d, a, sw=4))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 20 elf
def elf():
    g, gs, gl = FAM["verde"]
    p = person(FAM["verde"], hair="short", hair_c=FAM["amarelo"][0])
    # orelhas longas pontudas
    p.append(polygon("42,46 14,30 42,60", NEUTRAL_LIGHT))
    p.append(polygon("86,46 114,30 86,60", NEUTRAL_LIGHT))
    p.append(polygon("42,48 26,38 40,54", FAM["rosa"][2], sw=4))
    p.append(polygon("86,48 102,38 88,54", FAM["rosa"][2], sw=4))
    # folha no cabelo
    p.append(polygon("64,26 58,12 70,12", gl, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 dwarf
def dwarf():
    o, os_, ol = FAM["laranja"]
    p = []
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", o))
    p.append(rect_fill(30, 100, 68, 12, 6, os_))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # barba grande
    p.append(path_fill("M 46 60 Q 64 68 82 60 L 78 92 Q 64 102 50 92 Z", NEUTRAL_DARK))
    p.append(path("M 46 60 Q 64 68 82 60 L 78 92 Q 64 102 50 92 Z", "none", sw=4))
    # rosto
    p.append(circ_fill(64, 50, 20, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 50, 20, 57, NEUTRAL_DARK))
    p.append(circ(64, 50, 20, "none"))
    p.append(circ_fill(64, 58, 5, NEUTRAL_LIGHT))
    p.append(circ(64, 58, 5, OUTLINE, sw=4))
    p.append(circ_fill(56, 48, 3, OUTLINE))
    p.append(circ_fill(72, 48, 3, OUTLINE))
    # elmo
    p.append(path_fill("M 44 44 A 20 20 0 0 1 84 44 Z", NEUTRAL_MID))
    p.append(path("M 44 44 A 20 20 0 0 1 84 44 Z", "none"))
    p.append(circ_fill(64, 22, 4, FAM["amarelo"][0]))
    p.append(circ(64, 22, 4, OUTLINE, sw=4))
    # machado (lâmina à esquerda do cabo)
    p.append(line(102, 58, 102, 104, FAM["laranja"][1], sw=6))
    p.append(polygon("100,58 82,64 82,78 100,76", NEUTRAL_MID))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 22 orc
def orc():
    g, gs, gl = FAM["verde"]
    p = []
    # orelhas pontudas
    p.append(polygon("42,44 26,32 44,56", g))
    p.append(polygon("86,44 102,32 84,56", g))
    p += head_circ(64, 50, 24, g, gs, gl)
    # sobrancelhas bravas
    p.append(line(44, 40, 58, 45, OUTLINE))
    p.append(line(84, 40, 70, 45, OUTLINE))
    # olhos vermelhos
    p.append(circ_fill(52, 48, 4, FAM["vermelho"][0]))
    p.append(circ_fill(76, 48, 4, FAM["vermelho"][0]))
    # presas para cima
    p.append(polygon("52,64 58,64 55,52", WHITE, sw=4))
    p.append(polygon("70,64 76,64 73,52", WHITE, sw=4))
    # mandíbula
    p.append(path("M 50 62 Q 64 74 78 62", "none", sw=4, stroke=OUTLINE))
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", gs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 goblin
def goblin():
    g, gs, gl = FAM["verde"]
    p = []
    # orelhas enormes caídas
    p.append(path_fill("M 44 48 Q 20 50 14 70 Q 30 74 44 60 Z", g))
    p.append(path("M 44 48 Q 20 50 14 70 Q 30 74 44 60 Z", "none"))
    p.append(path_fill("M 84 48 Q 108 50 114 70 Q 98 74 84 60 Z", g))
    p.append(path("M 84 48 Q 108 50 114 70 Q 98 74 84 60 Z", "none"))
    # chapéu pontudo
    p.append(polygon("46,40 64,10 82,40", gs))
    # rosto
    p += head_circ(64, 54, 20, g, gs, gl)
    # nariz grande
    p.append(circ(64, 56, 6, gs, sw=4))
    # olhos grandes
    p.append(circ(55, 48, 7, WHITE, sw=4))
    p.append(circ_fill(55, 48, 3, OUTLINE))
    p.append(circ(73, 48, 7, WHITE, sw=4))
    p.append(circ_fill(73, 48, 3, OUTLINE))
    # sorriso com dentes
    p.append(path("M 52 66 Q 64 74 76 66", "none", sw=4, stroke=OUTLINE))
    p.append(line(60, 68, 60, 72, OUTLINE))
    p.append(line(68, 68, 68, 72, OUTLINE))
    # ombros
    p.append(path_fill("M 26 112 A 38 38 0 0 1 102 112 Z", gs))
    p.append(path("M 26 112 A 38 38 0 0 1 102 112 Z", "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 troll
def troll():
    p = []
    # ombros largos
    p.append(path_fill("M 14 112 A 50 50 0 0 1 114 112 Z", NEUTRAL_MID))
    p.append(rect_fill(22, 100, 84, 12, 6, NEUTRAL_DARK))
    p.append(path("M 14 112 A 50 50 0 0 1 114 112 Z", "none"))
    # tufo de musgo
    p.append(polygon("52,30 46,14 58,26", FAM["verde"][0], sw=4))
    p.append(polygon("64,28 64,10 72,26", FAM["verde"][0], sw=4))
    p.append(polygon("76,30 82,14 70,26", FAM["verde"][0], sw=4))
    # cabeça
    p += head_circ(64, 52, 27, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    # verruga
    p.append(circ_fill(48, 42, 3, FAM["verde"][0]))
    # nariz enorme
    p.append(circ(64, 58, 9, NEUTRAL_DARK, sw=4))
    p.append(circ_fill(61, 58, 2, OUTLINE))
    p.append(circ_fill(67, 58, 2, OUTLINE))
    # olhos pequenos + sobrancelha pesada
    p.append(line(44, 42, 58, 44, OUTLINE))
    p.append(line(84, 42, 70, 44, OUTLINE))
    p.append(circ_fill(52, 48, 3, OUTLINE))
    p.append(circ_fill(76, 48, 3, OUTLINE))
    # boca
    p.append(path("M 54 72 Q 64 78 74 72", "none", sw=4, stroke=OUTLINE))
    # clava
    p.append(rect(100, 58, 10, 46, 5, FAM["laranja"][0]))
    p.append(circ(105, 54, 8, FAM["laranja"][0]))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 25 ogre
def ogre():
    g, gs, gl = FAM["verde"]
    p = []
    # chifrinhos
    p.append(polygon("46,32 40,16 56,28", NEUTRAL_LIGHT))
    p.append(polygon("82,32 88,16 72,28", NEUTRAL_LIGHT))
    p += head_circ(64, 50, 25, g, gs, gl)
    # sobrancelhas + olhos
    p.append(line(44, 40, 58, 44, OUTLINE))
    p.append(line(84, 40, 70, 44, OUTLINE))
    p.append(eye(52, 48))
    p.append(eye(76, 48))
    # mandíbula com dentes
    p.append(path_fill("M 44 62 Q 64 78 84 62 L 80 72 Q 64 84 48 72 Z", gs))
    p.append(path("M 44 62 Q 64 78 84 62 L 80 72 Q 64 84 48 72 Z", "none", sw=4))
    p.append(rect(56, 62, 6, 8, 2, WHITE, sw=4))
    p.append(rect(66, 62, 6, 8, 2, WHITE, sw=4))
    # ombros
    p.append(path_fill("M 20 112 A 44 44 0 0 1 108 112 Z", gs))
    p.append(path("M 20 112 A 44 44 0 0 1 108 112 Z", "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 giant
def giant():
    b, bs, bl = FAM["azul"]
    p = []
    # corpo enorme
    p.append(path_fill("M 18 112 A 46 46 0 0 1 110 112 Z", b))
    p.append(rect_fill(26, 100, 76, 12, 6, bs))
    p.append(light_line(30, 80, 48, 80, bl, sw=6))
    p.append(path("M 18 112 A 46 46 0 0 1 110 112 Z", "none"))
    # cinto
    p.append(rect(34, 90, 60, 10, 5, FAM["amarelo"][0]))
    p.append(rect(58, 90, 12, 10, 2, NEUTRAL_LIGHT, sw=4))
    # pescoço ligando a cabeça ao corpo
    p.append(rect(56, 42, 16, 26, 6, NEUTRAL_LIGHT))
    # cabeça pequena no topo
    p.append(circ_fill(64, 32, 16, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 32, 16, 38, NEUTRAL_DARK))
    p.append(circ(64, 32, 16, "none"))
    p.append(path("M 48 32 A 16 16 0 0 1 80 32 Q 64 24 48 32 Z", "#8A97B1", sw=4))
    p.append(circ_fill(58, 30, 3, OUTLINE))
    p.append(circ_fill(70, 30, 3, OUTLINE))
    p.append(path("M 59 39 Q 64 43 69 39", "none", sw=4, stroke=OUTLINE))
    # clava na mão
    p.append(line(106, 66, 114, 108, FAM["laranja"][0], sw=8))
    p.append(circ_fill(106, 62, 7, FAM["laranja"][0]))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 27 gnome
def gnome():
    v, vs, vl = FAM["vermelho"]
    p = []
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", v))
    p.append(rect_fill(30, 100, 68, 12, 6, vs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # barba branca
    p.append(path_fill("M 46 54 Q 64 62 82 54 L 78 96 Q 64 108 50 96 Z", WHITE))
    p.append(path("M 46 54 Q 64 62 82 54 L 78 96 Q 64 108 50 96 Z", "none", sw=4))
    # rosto
    p.append(circ_fill(64, 46, 21, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 46, 21, 53, NEUTRAL_DARK))
    p.append(circ(64, 46, 21, "none"))
    p.append(circ_fill(56, 44, 3, OUTLINE))
    p.append(circ_fill(72, 44, 3, OUTLINE))
    # nariz
    p.append(circ(64, 56, 6, NEUTRAL_LIGHT, sw=4))
    # chapéu alto pontudo
    p.append(polygon("44,40 64,8 84,40", v))
    p.append(rect(40, 38, 48, 9, 4, vs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 leprechaun
def leprechaun():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", g))
    p.append(rect_fill(30, 100, 68, 12, 6, gs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # barba laranja
    p.append(path_fill("M 46 56 Q 64 64 82 56 L 78 94 Q 64 106 50 94 Z", o))
    p.append(path("M 46 56 Q 64 64 82 56 L 78 94 Q 64 106 50 94 Z", "none", sw=4))
    # rosto
    p.append(circ_fill(64, 48, 20, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 48, 20, 55, NEUTRAL_DARK))
    p.append(circ(64, 48, 20, "none"))
    p.append(circ_fill(56, 46, 3, OUTLINE))
    p.append(circ_fill(72, 46, 3, OUTLINE))
    p.append(circ(64, 58, 6, NEUTRAL_LIGHT, sw=4))
    # cartola verde com fivela dourada
    p.append(rect(44, 12, 40, 26, 6, g))
    p.append(rect(36, 36, 56, 9, 4, gs))
    p.append(rect(58, 20, 12, 10, 2, FAM["amarelo"][0], sw=4))
    # trevo
    p.append(circ_fill(100, 84, 6, g))
    p.append(circ_fill(112, 84, 6, g))
    p.append(circ_fill(106, 74, 6, g))
    p.append(line(106, 90, 106, 100, g))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 29 pixie
def pixie():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas
    p.append(ell(34, 52, 18, 22, cl, sw=4))
    p.append(ell(94, 52, 18, 22, cl, sw=4))
    # cabeça
    p += head_circ(64, 44, 13, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(circ_fill(59, 42, 2, OUTLINE))
    p.append(circ_fill(69, 42, 2, OUTLINE))
    p.append(path("M 60 49 Q 64 52 68 49", "none", sw=4, stroke=OUTLINE))
    # chapéu pontudo ciano
    p.append(polygon("52,38 64,12 76,38", c))
    p.append(circ_fill(64, 12, 4, WHITE))
    p.append(circ(64, 12, 4, OUTLINE, sw=4))
    # vestido
    p.append(path_fill("M 64 58 L 80 94 L 48 94 Z", c))
    p.append(path("M 64 58 L 80 94 L 48 94 Z", "none"))
    # varinha com faísca na ponta
    p.append(line(82, 72, 104, 52, a))
    p.append(sp(108, 48, 8))
    return "".join(p)

# ---------------------------------------------------------------- 30 sprite
def sprite():
    c, cs, cl = FAM["ciano"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas
    p.append(ell(30, 58, 13, 20, cl, sw=4))
    p.append(ell(98, 58, 13, 20, cl, sw=4))
    # antenas com bolinhas de luz
    p.append(line(56, 44, 46, 26, OUTLINE))
    p.append(line(72, 44, 82, 26, OUTLINE))
    p.append(circ_fill(46, 24, 5, a))
    p.append(circ(46, 24, 5, OUTLINE, sw=4))
    p.append(circ_fill(82, 24, 5, a))
    p.append(circ(82, 24, 5, OUTLINE, sw=4))
    # corpo redondo luminoso
    p += head_circ(64, 64, 22, c, cs, cl)
    # olhos grandes
    p.append(circ(56, 60, 7, WHITE, sw=4))
    p.append(circ_fill(56, 60, 3, OUTLINE))
    p.append(circ(72, 60, 7, WHITE, sw=4))
    p.append(circ_fill(72, 60, 3, OUTLINE))
    p.append(path("M 58 72 Q 64 76 70 72", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 nymph
def nymph():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # cabelo longo azul
    p.append(rect(42, 46, 9, 44, 4, bs, sw=4))
    p.append(rect(77, 46, 9, 44, 4, bs, sw=4))
    # rosto
    p += head_circ(64, 48, 21, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(path("M 43 48 A 21 21 0 0 1 85 48 Q 64 38 43 48 Z", bs, sw=4))
    p.append(eye(56, 46, 4))
    p.append(eye(72, 46, 4))
    p.append(path("M 58 56 Q 64 60 70 56", "none", sw=4, stroke=OUTLINE))
    # coroa de flores
    for cx, cy, col in ((46, 32, r), (56, 26, a), (64, 24, r), (72, 26, a), (82, 32, r)):
        p.append(circ_fill(cx, cy, 5, col))
        p.append(circ(cx, cy, 5, OUTLINE, sw=4))
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", b))
    p.append(rect_fill(30, 100, 68, 12, 6, bs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # gota d'água
    p.append(path_fill("M 104 82 Q 112 94 104 100 Q 96 94 104 82 Z", FAM["ciano"][0]))
    p.append(path("M 104 82 Q 112 94 104 100 Q 96 94 104 82 Z", "none", sw=4))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 32 dryad
def dryad():
    g, gs, gl = FAM["verde"]
    p = []
    # cabelo verde (casca/folhas)
    p.append(rect(42, 46, 9, 44, 4, gs, sw=4))
    p.append(rect(77, 46, 9, 44, 4, gs, sw=4))
    # rosto
    p += head_circ(64, 48, 21, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(path("M 43 48 A 21 21 0 0 1 85 48 Q 64 38 43 48 Z", gs, sw=4))
    p.append(eye(56, 46, 4))
    p.append(eye(72, 46, 4))
    p.append(path("M 58 56 Q 64 60 70 56", "none", sw=4, stroke=OUTLINE))
    # coroa de folhas
    p.append(polygon("64,28 56,10 72,10", gl, sw=4))
    p.append(polygon("52,30 40,18 56,36", gl, sw=4))
    p.append(polygon("76,30 88,18 72,36", gl, sw=4))
    # ombros com folhas
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", g))
    p.append(rect_fill(30, 100, 68, 12, 6, gs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    p.append(polygon("36,96 30,84 44,88", gl, sw=4))
    p.append(polygon("92,96 98,84 84,88", gl, sw=4))
    # galho na mão
    p.append(line(96, 72, 112, 52, FAM["laranja"][1], sw=5))
    p.append(circ_fill(110, 52, 5, g))
    p.append(circ_fill(102, 62, 5, gl))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 33 siren
def siren():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    p = []
    # cabelo longo ciano
    p.append(rect(44, 40, 9, 40, 4, cs, sw=4))
    p.append(rect(75, 40, 9, 40, 4, cs, sw=4))
    # rosto
    p += head_circ(64, 40, 19, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(path("M 45 40 A 19 19 0 0 1 83 40 Q 64 30 45 40 Z", cs, sw=4))
    # concha no cabelo
    p.append(circ(64, 22, 6, r, sw=4))
    p.append(eye(57, 38, 4))
    p.append(eye(71, 38, 4))
    p.append(path("M 58 48 Q 64 52 70 48", "none", sw=4, stroke=OUTLINE))
    # cauda de peixe
    p.append(path_fill("M 44 76 Q 64 66 84 76 L 100 104 L 88 98 L 82 112 L 70 100 L 64 112 L 58 100 L 46 112 L 40 98 L 28 104 Z", c))
    p.append(line(48, 84, 80, 84, cs, sw=4))
    p.append(line(52, 94, 76, 94, cs, sw=4))
    p.append(path("M 44 76 Q 64 66 84 76 L 100 104 L 88 98 L 82 112 L 70 100 L 64 112 L 58 100 L 46 112 L 40 98 L 28 104 Z", "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 selkie
def selkie():
    p = []
    # corpo de foca
    p.append(ell(64, 92, 34, 18, NEUTRAL_MID))
    # nadadeiras
    p.append(ell(36, 96, 12, 7, NEUTRAL_DARK, sw=4))
    p.append(ell(92, 96, 12, 7, NEUTRAL_DARK, sw=4))
    # cauda
    p.append(path_fill("M 96 92 L 112 80 L 110 94 L 112 108 L 96 100 Z", NEUTRAL_DARK))
    p.append(path("M 96 92 L 112 80 L 110 94 L 112 108 L 96 100 Z", "none", sw=4))
    # cabeça
    p += head_circ(64, 44, 22, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    # bigodes
    p.append(line(44, 50, 28, 46, OUTLINE))
    p.append(line(44, 56, 28, 58, OUTLINE))
    p.append(line(84, 50, 100, 46, OUTLINE))
    p.append(line(84, 56, 100, 58, OUTLINE))
    # nariz + olhos
    p.append(circ(64, 52, 5, NEUTRAL_DARK, sw=4))
    p.append(eye(55, 40, 4))
    p.append(eye(73, 40, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 banshee
def banshee():
    r, rs, rl = FAM["roxo"]
    p = []
    # véu/cabelo roxo com barra ondulada
    p.append(path_fill("M 30 112 Q 38 100 46 112 Q 54 100 64 112 Q 74 100 82 112 Q 90 100 98 112 L 98 60 Q 98 28 64 24 Q 30 28 30 60 Z", r))
    p.append(path("M 30 112 Q 38 100 46 112 Q 54 100 64 112 Q 74 100 82 112 Q 90 100 98 112 L 98 60 Q 98 28 64 24 Q 30 28 30 60 Z", "none"))
    p.append(light_line(40, 44, 50, 34, rl, sw=6))
    # rosto pálido
    p.append(ell(64, 52, 18, 20, NEUTRAL_LIGHT, sw=4))
    # olhos inclinados
    p.append(line(52, 44, 60, 48, OUTLINE))
    p.append(line(76, 44, 68, 48, OUTLINE))
    # boca aberta (grito)
    p.append(ell(64, 64, 6, 8, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 ghost
def ghost():
    p = []
    # lençol com barra ondulada
    p.append(path_fill("M 32 112 L 32 62 A 32 32 0 0 1 96 62 L 96 112 L 84 100 L 72 112 L 60 100 L 48 112 L 36 100 Z", WHITE))
    p.append(path_fill("M 32 112 L 32 94 Q 64 106 96 94 L 96 112 L 84 100 L 72 112 L 60 100 L 48 112 L 36 100 Z", NEUTRAL_MID))
    p.append(path("M 32 112 L 32 62 A 32 32 0 0 1 96 62 L 96 112 L 84 100 L 72 112 L 60 100 L 48 112 L 36 100 Z", "none"))
    p.append(light_line(42, 40, 52, 30, WHITE, sw=7))
    # olhos + boca
    p.append(ell(52, 58, 5, 7, OUTLINE, sw=4))
    p.append(ell(76, 58, 5, 7, OUTLINE, sw=4))
    p.append(ell(64, 76, 6, 8, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 vampire
def vampire():
    v, vs, vl = FAM["vermelho"]
    p = []
    # capa com gola alta
    p.append(path_fill("M 28 112 L 28 72 Q 64 52 100 72 L 100 112 Z", v))
    p.append(path("M 28 112 L 28 72 Q 64 52 100 72 L 100 112 Z", "none"))
    p.append(polygon("36,74 26,46 50,66", vs))
    p.append(polygon("92,74 102,46 78,66", vs))
    # rosto pálido
    p += head_circ(64, 48, 20, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    # cabelo penteado
    p.append(path("M 44 48 A 20 20 0 0 1 84 48 Q 64 36 44 48 Z", OUTLINE, sw=4))
    # olhos vermelhos
    p.append(circ_fill(56, 46, 4, v))
    p.append(circ_fill(72, 46, 4, v))
    # presas
    p.append(polygon("58,58 62,58 60,66", WHITE, sw=4))
    p.append(polygon("66,58 70,58 68,66", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 werewolf
def werewolf():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # lua cheia atrás
    p.append(circ(98, 28, 14, a, sw=4))
    p.append(circ_fill(94, 24, 3, a_s))
    p.append(circ_fill(102, 32, 3, a_s))
    # orelhas
    p.append(polygon("42,46 34,24 56,38", NEUTRAL_DARK))
    p.append(polygon("78,46 86,24 64,38", NEUTRAL_DARK))
    # tufo de pelo
    p.append(polygon("46,44 40,28 54,38", NEUTRAL_DARK, sw=4))
    p.append(polygon("60,40 60,22 70,38", NEUTRAL_DARK, sw=4))
    p.append(polygon("74,44 80,28 66,38", NEUTRAL_DARK, sw=4))
    # cabeça
    p += head_ell(60, 66, 30, 28, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    # focinho
    p.append(ell(60, 80, 18, 12, NEUTRAL_LIGHT, sw=4))
    p.append(circ_fill(60, 76, 4, OUTLINE))
    p.append(polygon("52,88 56,88 54,94", WHITE, sw=4))
    p.append(polygon("64,88 68,88 66,94", WHITE, sw=4))
    # olhos amarelos
    p.append(circ(50, 60, 5, a, sw=4))
    p.append(circ_fill(50, 60, 2, OUTLINE))
    p.append(circ(70, 60, 5, a, sw=4))
    p.append(circ_fill(70, 60, 2, OUTLINE))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 39 zombie
def zombie():
    g, gs, gl = FAM["verde"]
    p = []
    # ombros rasgados
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", gs))
    p.append(path_fill("M 22 112 L 34 96 L 44 108 L 56 94 L 68 108 L 80 96 L 92 108 L 106 100 L 106 112 Z", g))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # cabeça verde
    p += head_circ(64, 48, 22, g, gs, gl)
    # pontos na testa
    p.append(line(50, 32, 60, 32, OUTLINE))
    p.append(line(52, 28, 52, 36, OUTLINE))
    p.append(line(56, 28, 56, 36, OUTLINE))
    # um olho X, outro aberto
    p.append(line(50, 44, 58, 52, OUTLINE))
    p.append(line(58, 44, 50, 52, OUTLINE))
    p.append(circ(72, 48, 6, WHITE, sw=4))
    p.append(circ_fill(72, 48, 3, OUTLINE))
    # boca costurada
    p.append(line(54, 62, 74, 62, OUTLINE))
    p.append(line(58, 58, 58, 66, OUTLINE))
    p.append(line(64, 58, 64, 66, OUTLINE))
    p.append(line(70, 58, 70, 66, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 lich
def lich():
    r, rs, rl = FAM["roxo"]
    g, gs, gl = FAM["verde"]
    p = []
    # capuz roxo
    p.append(path_fill("M 34 112 Q 28 50 64 22 Q 100 50 94 112 Z", r))
    p.append(light_line(42, 44, 50, 32, rl, sw=6))
    p.append(path("M 34 112 Q 28 50 64 22 Q 100 50 94 112 Z", "none"))
    # caveira
    p.append(circ_fill(64, 50, 20, WHITE))
    p.append(shadow_cap_circle(64, 50, 20, 58, NEUTRAL_DARK))
    p.append(circ(64, 50, 20, "none"))
    p.append(rect(52, 62, 24, 14, 4, WHITE))
    # órbitas com brilho verde
    p.append(circ_fill(56, 48, 5, OUTLINE))
    p.append(circ_fill(72, 48, 5, OUTLINE))
    p.append(circ_fill(56, 48, 2, gl))
    p.append(circ_fill(72, 48, 2, gl))
    # nariz triangular + dentes
    p.append(polygon("64,56 60,64 68,64", OUTLINE, sw=4))
    p.append(line(58, 66, 58, 74, OUTLINE))
    p.append(line(64, 66, 64, 74, OUTLINE))
    p.append(line(70, 66, 70, 74, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 golem
def golem():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # ombros de pedra
    p.append(rect(20, 78, 36, 34, 8, NEUTRAL_MID))
    p.append(rect(72, 78, 36, 34, 8, NEUTRAL_MID))
    p.append(rect(44, 72, 40, 40, 8, NEUTRAL_DARK))
    p.append(line(56, 82, 56, 102, OUTLINE, sw=4))
    p.append(line(72, 82, 72, 102, OUTLINE, sw=4))
    # cabeça de pedra angular
    p.append(polygon("44,30 84,30 88,58 64,70 40,58", NEUTRAL_DARK))
    # rachaduras
    p.append(line(52, 36, 58, 48, OUTLINE))
    p.append(line(76, 38, 70, 50, OUTLINE))
    # olhos brilhantes amarelos
    p.append(circ_fill(54, 46, 5, a))
    p.append(circ_fill(74, 46, 5, a))
    # boca
    p.append(line(54, 60, 74, 60, OUTLINE))
    # musgo
    p.append(circ_fill(84, 32, 5, g))
    p.append(circ_fill(78, 28, 4, gl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 genie
def genie():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # cauda de fumaça
    p.append(path_fill("M 44 76 Q 36 92 46 100 Q 56 108 48 116 L 80 116 Q 72 108 82 100 Q 92 92 84 76 Z", c))
    p.append(path("M 44 76 Q 36 92 46 100 Q 56 108 48 116 L 80 116 Q 72 108 82 100 Q 92 92 84 76 Z", "none"))
    # redemoinho de fumaça
    p.append(path("M 56 84 Q 50 94 58 100 Q 64 106 58 112", "none", sw=4, stroke=cl))
    # lâmpada mágica
    p.append(path_fill("M 96 102 L 114 102 L 110 112 L 100 112 Z", a))
    p.append(path("M 96 102 L 114 102 L 110 112 L 100 112 Z", "none", sw=4))
    p.append(line(96, 104, 88, 100, a, sw=4))
    # rosto
    p += head_circ(64, 52, 19, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(eye(57, 50, 4))
    p.append(eye(71, 50, 4))
    p.append(path("M 58 60 Q 64 64 70 60", "none", sw=4, stroke=OUTLINE))
    # brinco
    p.append(circ_fill(84, 56, 3, a))
    # turbante azul com joia e pena
    p.append(ell(64, 36, 22, 12, b))
    p.append(circ(64, 28, 5, r, sw=4))
    p.append(path_fill("M 66 24 Q 72 8 82 10 Q 76 20 70 26 Z", r))
    p.append(path("M 66 24 Q 72 8 82 10 Q 76 20 70 26 Z", "none", sw=4))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 43 djinn
def djinn():
    r, rs, rl = FAM["roxo"]
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # cauda de chama
    p.append(path_fill("M 44 78 Q 36 92 48 100 L 44 114 Q 64 106 84 114 L 80 100 Q 92 92 84 78 Z", o))
    p.append(path_fill("M 54 84 Q 50 94 58 98 L 56 108 Q 64 104 72 108 L 70 98 Q 78 94 74 84 Z", v))
    p.append(path("M 44 78 Q 36 92 48 100 L 44 114 Q 64 106 84 114 L 80 100 Q 92 92 84 78 Z", "none"))
    # rosto
    p += head_circ(64, 52, 19, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(eye(57, 50, 4))
    p.append(eye(71, 50, 4))
    # barba escura
    p.append(path_fill("M 50 60 Q 64 68 78 60 L 74 78 Q 64 86 54 78 Z", OUTLINE))
    # turbante roxo com joia
    p.append(ell(64, 36, 22, 12, r))
    p.append(circ(64, 28, 5, a, sw=4))
    # cimitarra
    p.append(double_path("M 96 62 Q 112 76 104 96", a, w=6, ow=12))
    p.append(line(96, 62, 90, 54, OUTLINE, sw=5))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 44 ifrit
def ifrit():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # corpo de fogo
    p.append(path_fill("M 40 82 Q 30 98 44 106 L 40 116 L 88 116 L 84 106 Q 98 98 88 82 Z", v))
    p.append(path("M 40 82 Q 30 98 44 106 L 40 116 L 88 116 L 84 106 Q 98 98 88 82 Z", "none"))
    # cabeça
    p += head_circ(64, 58, 20, v, vs, vl)
    # chifrinhos
    p.append(polygon("48,42 42,28 56,38", a, sw=4))
    p.append(polygon("80,42 86,28 72,38", a, sw=4))
    # cabelo de chama
    p.append(path_fill("M 44 54 Q 34 30 52 18 Q 50 32 60 26 Q 58 14 64 10 Q 70 18 68 28 Q 78 22 76 36 Q 88 30 84 54 Z", o))
    p.append(path("M 44 54 Q 34 30 52 18 Q 50 32 60 26 Q 58 14 64 10 Q 70 18 68 28 Q 78 22 76 36 Q 88 30 84 54 Z", "none"))
    p.append(path_fill("M 56 50 Q 54 34 64 28 Q 66 38 72 50 Z", a))
    # olhos amarelos + sorriso
    p.append(circ_fill(56, 56, 5, a))
    p.append(circ_fill(72, 56, 5, a))
    p.append(path("M 56 66 Q 64 72 72 66", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 valkyrie
def valkyrie():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # lança
    p.append(line(104, 22, 104, 112, FAM["laranja"][1], sw=5))
    p.append(polygon("104,20 98,34 110,34", NEUTRAL_MID))
    # tranças
    p.append(rect(38, 50, 9, 44, 4, a_s, sw=4))
    p.append(rect(81, 50, 9, 44, 4, a_s, sw=4))
    # rosto
    p += head_circ(64, 52, 19, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(eye(57, 50, 4))
    p.append(eye(71, 50, 4))
    p.append(path("M 58 60 Q 64 64 70 60", "none", sw=4, stroke=OUTLINE))
    # elmo alado
    p.append(path_fill("M 42 42 A 22 22 0 0 1 86 42 Z", a))
    p.append(path("M 42 42 A 22 22 0 0 1 86 42 Z", "none"))
    p.append(path_fill("M 42 36 Q 22 26 16 10 Q 34 16 44 28 Z", WHITE))
    p.append(path("M 42 36 Q 22 26 16 10 Q 34 16 44 28 Z", "none", sw=4))
    p.append(path_fill("M 86 36 Q 106 26 112 10 Q 94 16 84 28 Z", WHITE))
    p.append(path("M 86 36 Q 106 26 112 10 Q 94 16 84 28 Z", "none", sw=4))
    # ombros
    p.append(path_fill("M 24 112 A 40 40 0 0 1 104 112 Z", b))
    p.append(path("M 24 112 A 40 40 0 0 1 104 112 Z", "none"))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 46 angel
def angel():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas brancas atrás
    p.append(path_fill("M 44 82 Q 14 62 18 30 Q 38 44 50 60 Q 48 74 44 82 Z", WHITE))
    p.append(path("M 44 82 Q 14 62 18 30 Q 38 44 50 60 Q 48 74 44 82 Z", "none"))
    p.append(path_fill("M 84 82 Q 114 62 110 30 Q 90 44 78 60 Q 80 74 84 82 Z", WHITE))
    p.append(path("M 84 82 Q 114 62 110 30 Q 90 44 78 60 Q 80 74 84 82 Z", "none"))
    p.append(line(30, 48, 42, 60, NEUTRAL_MID))
    p.append(line(98, 48, 86, 60, NEUTRAL_MID))
    # auréola
    p.append(ell(64, 20, 16, 6, a, sw=4))
    # rosto
    p += head_circ(64, 48, 20, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    p.append(path("M 44 48 A 20 20 0 0 1 84 48 Q 64 38 44 48 Z", FAM["amarelo"][0], sw=4))
    p.append(eye(56, 46, 4))
    p.append(eye(72, 46, 4))
    p.append(path("M 58 56 Q 64 60 70 56", "none", sw=4, stroke=OUTLINE))
    # túnica
    p.append(path_fill("M 40 112 L 48 72 L 80 72 L 88 112 Z", WHITE))
    p.append(light_line(54, 82, 54, 100, NEUTRAL_LIGHT, sw=6))
    p.append(path("M 40 112 L 48 72 L 80 72 L 88 112 Z", "none"))
    p.append(sp(108, 104, 8))
    return "".join(p)

# ---------------------------------------------------------------- 47 demon
def demon():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifres grandes curvados
    p.append(path_fill("M 46 42 Q 28 30 30 12 Q 46 20 52 36 Z", a))
    p.append(path("M 46 42 Q 28 30 30 12 Q 46 20 52 36 Z", "none"))
    p.append(path_fill("M 82 42 Q 100 30 98 12 Q 82 20 76 36 Z", a))
    p.append(path("M 82 42 Q 100 30 98 12 Q 82 20 76 36 Z", "none"))
    # cabeça
    p += head_circ(64, 56, 24, v, vs, vl)
    # olhos amarelos
    p.append(circ_fill(54, 52, 5, a))
    p.append(circ_fill(74, 52, 5, a))
    # sorriso com presas
    p.append(path("M 52 66 Q 64 74 76 66", "none", sw=4, stroke=OUTLINE))
    p.append(polygon("56,66 60,66 58,72", WHITE, sw=4))
    p.append(polygon("68,66 72,66 70,72", WHITE, sw=4))
    # ombros
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", vs))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    # cauda com ponta de flecha
    p.append(path("M 84 84 Q 104 88 106 104", "none", sw=8, stroke=v))
    p.append(polygon("106,102 98,114 114,114", v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 devil
def devil():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # chifrinhos
    p.append(polygon("48,36 42,18 58,32", a))
    p.append(polygon("80,36 86,18 70,32", a))
    # orelhas pontudas
    p.append(polygon("42,52 28,44 42,60", v))
    p.append(polygon("86,52 100,44 86,60", v))
    # cabeça
    p += head_circ(64, 54, 23, v, vs, vl)
    # olhos
    p.append(eye(55, 50))
    p.append(eye(73, 50))
    # cavanhaque
    p.append(path_fill("M 54 64 Q 64 70 74 64 L 70 82 Q 64 88 58 82 Z", OUTLINE))
    # tridente
    p.append(line(100, 54, 100, 106, FAM["laranja"][1], sw=5))
    p.append(line(92, 54, 92, 40, OUTLINE))
    p.append(line(100, 54, 100, 38, OUTLINE))
    p.append(line(108, 54, 108, 40, OUTLINE))
    p.append(line(92, 54, 108, 54, OUTLINE))
    p.append(sp(16, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 49 imp
def imp():
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asas de morcego
    p.append(path_fill("M 48 70 Q 28 58 16 42 Q 30 46 36 56 Q 40 48 46 52 Q 44 62 48 70 Z", rs))
    p.append(path("M 48 70 Q 28 58 16 42 Q 30 46 36 56 Q 40 48 46 52 Q 44 62 48 70 Z", "none", sw=4))
    p.append(path_fill("M 80 70 Q 100 58 112 42 Q 98 46 92 56 Q 88 48 82 52 Q 84 62 80 70 Z", rs))
    p.append(path("M 80 70 Q 100 58 112 42 Q 98 46 92 56 Q 88 48 82 52 Q 84 62 80 70 Z", "none", sw=4))
    # chifrinhos
    p.append(polygon("52,44 46,30 58,40", a, sw=4))
    p.append(polygon("76,44 82,30 70,40", a, sw=4))
    # cabeça pequena
    p += head_circ(64, 58, 18, r, rs, rl)
    # olhos amarelos + sorriso largo
    p.append(circ_fill(57, 54, 4, a))
    p.append(circ_fill(71, 54, 4, a))
    p.append(path("M 54 66 Q 64 72 74 66", "none", sw=4, stroke=OUTLINE))
    # cauda
    p.append(path("M 80 76 Q 96 80 98 94", "none", sw=6, stroke=r))
    p.append(polygon("98,92 92,102 104,102", r, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 cherub
def cherub():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # asinhas
    p.append(ell(40, 54, 11, 15, WHITE, sw=4))
    p.append(ell(88, 54, 11, 15, WHITE, sw=4))
    # auréola pequena
    p.append(ell(64, 20, 12, 4, a, sw=4))
    # cabeça de bebê
    p += head_circ(64, 46, 19, NEUTRAL_LIGHT, NEUTRAL_DARK, WHITE)
    # cachinhos dourados
    p.append(circ(56, 28, 5, a, sw=4))
    p.append(circ(66, 26, 5, a, sw=4))
    p.append(circ(74, 30, 5, a, sw=4))
    p.append(circ_fill(58, 44, 3, OUTLINE))
    p.append(circ_fill(70, 44, 3, OUTLINE))
    p.append(path("M 59 53 Q 64 57 69 53", "none", sw=4, stroke=OUTLINE))
    # corpinho
    p.append(path_fill("M 48 112 Q 48 70 64 66 Q 80 70 80 112 Z", r))
    p.append(path("M 48 112 Q 48 70 64 66 Q 80 70 80 112 Z", "none"))
    # arco e flecha
    p.append(path("M 92 76 Q 106 88 92 100", "none", sw=5, stroke=FAM["laranja"][1]))
    p.append(line(92, 76, 92, 100, OUTLINE))
    p.append(line(84, 88, 102, 88, a, sw=4))
    p.append(polygon("102,88 96,84 96,92", OUTLINE, sw=4))
    p.append(sp(16, 16, 8))
    return "".join(p)

FANTASY = [
    ("dragon", dragon), ("unicorn", unicorn), ("griffin", griffin),
    ("phoenix", phoenix), ("kraken", kraken), ("hydra", hydra),
    ("cerberus", cerberus), ("minotaur", minotaur), ("centaur", centaur),
    ("faun", faun), ("satyr", satyr), ("cyclops", cyclops),
    ("medusa", medusa), ("sphinx", sphinx), ("pegasus", pegasus),
    ("chimera", chimera), ("basilisk", basilisk), ("wyvern", wyvern),
    ("fairy", fairy), ("elf", elf), ("dwarf", dwarf), ("orc", orc),
    ("goblin", goblin), ("troll", troll), ("ogre", ogre), ("giant", giant),
    ("gnome", gnome), ("leprechaun", leprechaun), ("pixie", pixie),
    ("sprite", sprite), ("nymph", nymph), ("dryad", dryad),
    ("siren", siren), ("selkie", selkie), ("banshee", banshee),
    ("ghost", ghost), ("vampire", vampire), ("werewolf", werewolf),
    ("zombie", zombie), ("lich", lich), ("golem", golem), ("genie", genie),
    ("djinn", djinn), ("ifrit", ifrit), ("valkyrie", valkyrie),
    ("angel", angel), ("demon", demon), ("devil", devil), ("imp", imp),
    ("cherub", cherub),
]

if __name__ == "__main__":
    n = 0
    for name, fn in FANTASY:
        if save(name, fn()):
            n += 1
    print(f"fantasy: {n} novos gravados, {len(FANTASY) - n} já existiam")
