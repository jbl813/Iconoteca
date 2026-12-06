#!/usr/bin/env python3
"""ICONOTECA — Expansão 2, lote CONSTRUÇÃO CIVIL (2ª metade, 25 ícones).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
ATENÇÃO: ladder, trowel, paint-roller, fence e gate já existiam em
source/svg/ (outra expansão) — os nossos vão com sufixo -construction.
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

def sp(cx=110, cy=18, s=7):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 cement
def cement():
    p = []
    # monte de cimento (pó cinza)
    p.append(path_fill("M 14 102 Q 20 58 44 44 Q 52 26 64 26 Q 78 26 84 46 Q 106 58 114 102 Z", NEUTRAL_MID))
    p.append(path_fill("M 30 88 Q 64 78 100 88 L 114 102 L 14 102 Z", NEUTRAL_DARK))
    p.append(light_line(34, 60, 46, 44, NEUTRAL_LIGHT, sw=8))
    p.append(path("M 14 102 Q 20 58 44 44 Q 52 26 64 26 Q 78 26 84 46 Q 106 58 114 102 Z", "none"))
    # textura: grãos e riscos
    p.append(circ_fill(44, 78, 4, NEUTRAL_DARK))
    p.append(circ_fill(84, 74, 4, NEUTRAL_DARK))
    p.append(circ_fill(64, 88, 4, NEUTRAL_DARK))
    p.append(line(36, 60, 48, 60, OUTLINE))
    p.append(line(80, 64, 92, 64, OUTLINE))
    # nuvem de pó
    p.append(circ_fill(100, 34, 6, NEUTRAL_LIGHT))
    p.append(circ(100, 34, 6, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 2 cement-bag
def cement_bag():
    p = []
    # saco de cimento com dobra no topo
    p.append(rect_fill(24, 36, 80, 74, 10, NEUTRAL_MID))
    p.append(rect_fill(24, 84, 80, 26, 10, NEUTRAL_DARK))
    p.append(light_line(34, 48, 44, 42, NEUTRAL_LIGHT, sw=8))
    p.append(rect(24, 36, 80, 74, 10, "none"))
    # dobra do topo
    p.append(path_fill("M 24 44 L 104 44 L 96 26 L 32 26 Z", NEUTRAL_DARK))
    p.append(path("M 24 44 L 104 44 L 96 26 L 32 26 Z", "none", sw=4))
    p.append(line(32, 26, 96, 26, OUTLINE))
    # costuras e etiqueta (sem letras)
    p.append(line(24, 60, 104, 60, OUTLINE))
    p.append(rect_fill(48, 66, 32, 12, 4, FAM["amarelo"][0]))
    p.append(rect(48, 66, 32, 12, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 concrete
def concrete():
    p = []
    # laje de concreto despejado, com respingos
    p.append(rect_fill(14, 48, 100, 42, 8, NEUTRAL_MID))
    p.append(rect_fill(14, 74, 100, 16, 8, NEUTRAL_DARK))
    p.append(light_line(24, 58, 40, 54, NEUTRAL_LIGHT, sw=8))
    p.append(rect(14, 48, 100, 42, 8, "none"))
    # rachadura + pedrinhas
    p.append(path("M 40 48 L 52 62 L 46 74 L 58 90", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(84, 62, 4, NEUTRAL_DARK))
    p.append(circ_fill(96, 78, 4, NEUTRAL_DARK))
    p.append(circ_fill(28, 78, 4, NEUTRAL_DARK))
    p.append(circ_fill(70, 56, 3, NEUTRAL_DARK))
    # poça de concreto fresco em cima
    p.append(path_fill("M 30 48 Q 46 30 64 38 Q 82 30 98 48 Z", NEUTRAL_LIGHT))
    p.append(path("M 30 48 Q 46 30 64 38 Q 82 30 98 48 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 concrete-block
def concrete_block():
    p = []
    # bloco de concreto com dois vazios
    p.append(rect_fill(14, 36, 100, 56, 6, NEUTRAL_MID))
    p.append(rect_fill(14, 74, 100, 18, 6, NEUTRAL_DARK))
    p.append(light_line(24, 46, 40, 42, NEUTRAL_LIGHT, sw=8))
    p.append(rect(14, 36, 100, 56, 6, "none"))
    # dois furos retangulares
    p.append(rect_fill(30, 48, 22, 32, 4, NEUTRAL_DARK))
    p.append(rect(30, 48, 22, 32, 4, "none", sw=4))
    p.append(rect_fill(76, 48, 22, 32, 4, NEUTRAL_DARK))
    p.append(rect(76, 48, 22, 32, 4, "none", sw=4))
    # junta de argamassa no meio
    p.append(line(64, 36, 64, 92, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 wood-plank
def wood_plank():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(12, 46, 104, 34, 6, o))
    p.append(rect_fill(12, 66, 104, 14, 6, os_))
    p.append(light_line(22, 56, 40, 52, ol, sw=8))
    p.append(rect(12, 46, 104, 34, 6, "none"))
    # veios da madeira
    p.append(path("M 24 58 Q 44 54 64 58 Q 84 62 104 58", "none", sw=4, stroke=os_))
    p.append(path("M 24 72 Q 48 68 72 72 Q 92 76 106 72", "none", sw=4, stroke=os_))
    # pregos nas pontas
    p.append(circ_fill(24, 63, 4, OUTLINE))
    p.append(circ_fill(104, 63, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 wood-beam
def wood_beam():
    o, os_, ol = FAM["laranja"]
    p = []
    # viga vertical com topo cortado
    p.append(rect_fill(42, 10, 44, 108, 6, o))
    p.append(rect_fill(42, 88, 44, 30, 6, os_))
    p.append(light_line(50, 24, 54, 44, ol, sw=8))
    p.append(rect(42, 10, 44, 108, 6, "none"))
    # topo (corte transversal) mais claro
    p.append(rect_fill(42, 10, 44, 18, 6, ol))
    p.append(rect(42, 10, 44, 18, 6, "none", sw=4))
    # anéis do corte + veios verticais
    p.append(circ_fill(64, 19, 4, os_))
    p.append(line(54, 40, 54, 104, os_, sw=4))
    p.append(line(74, 40, 74, 104, os_, sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 7 steel-beam
def steel_beam():
    p = []
    # viga I de aço, vista de frente
    d = ("M 14 20 L 114 20 L 114 38 L 82 38 L 82 90 L 114 90 L 114 108 "
         "L 14 108 L 14 90 L 46 90 L 46 38 L 14 38 Z")
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path_fill("M 14 90 L 114 90 L 114 108 L 14 108 Z", NEUTRAL_MID))
    p.append(light_line(24, 28, 44, 28, NEUTRAL_LIGHT, sw=8))
    p.append(path(d, "none"))
    # parafusos nas mesas
    for x in (26, 102):
        p.append(circ_fill(x, 29, 4, OUTLINE))
        p.append(circ_fill(x, 99, 4, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 8 ladder-construction
def ladder_construction():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # escada inclinada (longarinas amarelas + degraus)
    p.append(double_line(34, 112, 58, 16, a, w=10, ow=20))
    p.append(double_line(72, 112, 96, 16, a, w=10, ow=20))
    # degraus: interpolação entre as longarinas
    for t in (0.15, 0.32, 0.49, 0.66, 0.83):
        x1 = round(34 + (58 - 34) * t); y1 = round(112 + (16 - 112) * t)
        x2 = round(72 + (96 - 72) * t); y2 = round(112 + (16 - 112) * t)
        p.append(double_line(x1, y1, x2, y2, a, w=7, ow=15))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 9 step-ladder
def step_ladder():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # escada em A: duas pernas + degraus horizontais + topo
    p.append(double_line(30, 112, 60, 18, a, w=10, ow=20))
    p.append(double_line(98, 112, 68, 18, a, w=10, ow=20))
    # degraus (entre as pernas)
    for (x1, y1, x2, y2) in [(38, 88, 90, 88), (44, 64, 84, 64), (50, 40, 78, 40)]:
        p.append(double_line(x1, y1, x2, y2, a, w=7, ow=15))
    # plataforma do topo
    p.append(rect_fill(52, 12, 24, 12, 4, a_s))
    p.append(rect(52, 12, 24, 12, 4, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 10 scaffold
def scaffold():
    o, os_, ol = FAM["laranja"]
    p = []
    # andaime: dois postes, três tábuas, travessas em X
    p.append(double_line(26, 14, 26, 114, NEUTRAL_DARK, w=9, ow=19))
    p.append(double_line(102, 14, 102, 114, NEUTRAL_DARK, w=9, ow=19))
    # travessas diagonais
    p.append(line(26, 40, 102, 76, OUTLINE, sw=5))
    p.append(line(102, 40, 26, 76, OUTLINE, sw=5))
    p.append(line(26, 78, 102, 112, OUTLINE, sw=5))
    # tábuas horizontais (3 níveis)
    for y in (34, 70, 106):
        p.append(rect_fill(14, y, 100, 12, 4, o))
        p.append(rect_fill(14, y + 8, 100, 4, 2, os_))
        p.append(rect(14, y, 100, 12, 4, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 11 scaffold-plank
def scaffold_plank():
    o, os_, ol = FAM["laranja"]
    p = []
    # tábua de andaime com ganchos metálicos nas pontas
    p.append(rect_fill(10, 54, 108, 18, 6, o))
    p.append(rect_fill(10, 66, 108, 6, 3, os_))
    p.append(light_line(20, 60, 38, 58, ol, sw=8))
    p.append(rect(10, 54, 108, 18, 6, "none"))
    # veios
    p.append(path("M 30 62 Q 54 58 78 62 Q 96 64 106 62", "none", sw=4, stroke=os_))
    # braçadeiras metálicas nas pontas
    for x in (14, 100):
        p.append(rect_fill(x, 50, 14, 26, 4, NEUTRAL_DARK))
        p.append(rect(x, 50, 14, 26, 4, "none", sw=4))
        p.append(circ_fill(x + 7, 63, 3, OUTLINE))
    # suportes abaixo
    p.append(double_line(34, 72, 34, 106, NEUTRAL_DARK, w=8, ow=16))
    p.append(double_line(94, 72, 94, 106, NEUTRAL_DARK, w=8, ow=16))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 12 measuring-tape
def measuring_tape():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # trena: caixa amarela + fita estendida com marcas
    p.append(rect_fill(66, 56, 48, 14, 4, WHITE))
    p.append(rect_fill(66, 56, 48, 5, 2, NEUTRAL_LIGHT))
    p.append(rect(66, 56, 48, 14, 4, "none", sw=4))
    # marcas da fita
    for x in (76, 86, 96, 106):
        p.append(line(x, 56, x, 64, OUTLINE))
    p.append(line(71, 56, 71, 61, OUTLINE))
    p.append(line(81, 56, 81, 61, OUTLINE))
    p.append(line(91, 56, 91, 61, OUTLINE))
    p.append(line(101, 56, 101, 61, OUTLINE))
    # gancho na ponta
    p.append(rect_fill(110, 52, 8, 22, 3, NEUTRAL_DARK))
    p.append(rect(110, 52, 8, 22, 3, "none", sw=4))
    # caixa da trena
    p.append(rect_fill(12, 40, 56, 48, 12, a))
    p.append(rect_fill(12, 72, 56, 16, 12, a_s))
    p.append(light_line(22, 50, 32, 46, a_l, sw=8))
    p.append(rect(12, 40, 56, 48, 12, "none"))
    # janela + botão
    p.append(circ_fill(40, 64, 9, WHITE))
    p.append(circ(40, 64, 9, "none", sw=4))
    p.append(circ_fill(40, 64, 3, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 13 level
def level():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # nível de bolha comprido, com dois visores
    p.append(rect_fill(12, 50, 104, 28, 8, a))
    p.append(rect_fill(12, 66, 104, 12, 8, a_s))
    p.append(light_line(22, 58, 40, 56, a_l, sw=8))
    p.append(rect(12, 50, 104, 28, 8, "none"))
    # visor central (bolha) e visor lateral (vertical)
    p.append(rect_fill(52, 56, 24, 16, 8, WHITE))
    p.append(rect(52, 56, 24, 16, 8, "none", sw=4))
    p.append(circ_fill(64, 64, 5, FAM["verde"][0]))
    p.append(circ(64, 64, 5, "none", sw=4))
    p.append(rect_fill(20, 56, 12, 16, 6, WHITE))
    p.append(rect(20, 56, 12, 16, 6, "none", sw=4))
    p.append(circ_fill(26, 64, 4, FAM["verde"][0]))
    p.append(rect_fill(96, 56, 12, 16, 6, WHITE))
    p.append(rect(96, 56, 12, 16, 6, "none", sw=4))
    p.append(circ_fill(102, 64, 4, FAM["verde"][0]))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 14 spirit-level
def spirit_level():
    g, gs, gl = FAM["verde"]
    p = []
    # nível de bolha redondo (olho de boi)
    p.append(circ_fill(64, 64, 48, g))
    p.append(shadow_cap_circle(64, 64, 48, 86, gs))
    p.append(light_line(36, 40, 48, 30, gl, sw=8))
    p.append(circ(64, 64, 48, "none"))
    # anel interno
    p.append(circ_fill(64, 64, 30, gl))
    p.append(circ(64, 64, 30, "none", sw=4))
    # bolha central + miras
    p.append(circ_fill(64, 64, 10, WHITE))
    p.append(circ(64, 64, 10, "none", sw=4))
    p.append(line(64, 26, 64, 34, OUTLINE))
    p.append(line(64, 94, 64, 102, OUTLINE))
    p.append(line(26, 64, 34, 64, OUTLINE))
    p.append(line(94, 64, 102, 64, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 15 trowel-construction
def trowel_construction():
    p = []
    # colher de pedreiro: lâmina triangular de aço + cabo
    p.append(rect_fill(55, 10, 18, 32, 7, NEUTRAL_DARK))
    p.append(rect(55, 10, 18, 32, 7, "none", sw=4))
    p.append(rect_fill(58, 42, 12, 14, 4, FAM["laranja"][0]))
    p.append(rect(58, 42, 12, 14, 4, "none", sw=4))
    # lâmina triangular larga apontando para cima (cabo no vértice)
    p.append(polygon("64,56 12,108 116,108", NEUTRAL_MID))
    p.append(path_fill("M 12 108 L 116 108 L 106 94 L 22 94 Z", NEUTRAL_DARK))
    p.append(light_line(40, 70, 52, 62, WHITE, sw=8))
    p.append(polygon("64,56 12,108 116,108", "none"))
    # nervura central
    p.append(line(64, 62, 64, 100, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 16 paint-roller-construction
def paint_roller_construction():
    b, bs, bl = FAM["azul"]
    p = []
    # rolo de pintura com tinta azul + armação + cabo
    p.append(rect_fill(14, 20, 66, 30, 12, WHITE))
    p.append(rect_fill(14, 36, 66, 14, 12, b))
    p.append(light_line(24, 28, 40, 26, WHITE, sw=8))
    p.append(rect(14, 20, 66, 30, 12, "none"))
    # gotas de tinta caindo do rolo
    p.append(circ_fill(28, 60, 4, b))
    p.append(circ_fill(44, 64, 5, b))
    p.append(circ_fill(62, 58, 4, b))
    # armação (braço em L)
    p.append(double_path("M 80 35 L 96 52 L 96 66", NEUTRAL_DARK, w=8, ow=16))
    # cabo
    p.append(rect_fill(88, 66, 16, 46, 8, NEUTRAL_DARK))
    p.append(rect_fill(88, 96, 16, 16, 8, FAM["laranja"][0]))
    p.append(rect(88, 66, 16, 46, 8, "none"))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 17 paint-bucket
def paint_bucket():
    b, bs, bl = FAM["azul"]
    p = []
    # balde de tinta com alça
    p.append(double_path("M 30 46 C 30 18 98 18 98 46", NEUTRAL_DARK, w=7, ow=15))
    # corpo trapezoidal
    p.append(path_fill("M 28 44 L 100 44 L 92 110 L 36 110 Z", b))
    p.append(path_fill("M 38 96 L 90 96 L 92 110 L 36 110 Z", bs))
    p.append(light_line(38, 56, 46, 52, bl, sw=8))
    p.append(path("M 28 44 L 100 44 L 92 110 L 36 110 Z", "none"))
    # superfície da tinta + borda
    p.append(path_fill("M 28 44 Q 64 56 100 44 L 100 40 L 28 40 Z", bl))
    p.append(path("M 28 44 Q 64 56 100 44", "none", sw=4, stroke=OUTLINE))
    # respingo na lateral
    p.append(path_fill("M 84 60 Q 90 72 84 84 Q 78 72 84 60 Z", bl))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 18 paint-can
def paint_can():
    v, vs, vl = FAM["vermelho"]
    p = []
    # lata de tinta com tampa e rótulo
    p.append(rect_fill(30, 34, 68, 76, 8, NEUTRAL_MID))
    p.append(rect_fill(30, 88, 68, 22, 8, NEUTRAL_DARK))
    p.append(light_line(40, 44, 50, 40, NEUTRAL_LIGHT, sw=8))
    p.append(rect(30, 34, 68, 76, 8, "none"))
    # tampa
    p.append(rect_fill(26, 26, 76, 14, 7, NEUTRAL_LIGHT))
    p.append(rect(26, 26, 76, 14, 7, "none", sw=4))
    # rótulo colorido
    p.append(rect_fill(30, 56, 68, 24, 4, v))
    p.append(rect(30, 56, 68, 24, 4, "none", sw=4))
    p.append(circ_fill(64, 68, 7, WHITE))
    p.append(circ(64, 68, 7, "none", sw=4))
    # gota de tinta escorrendo
    p.append(path_fill("M 88 56 Q 94 70 88 82 Q 82 70 88 56 Z", v))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 19 wallpaper
def wallpaper():
    r, rs, rl = FAM["roxo"]
    p = []
    # rolo de papel de parede com folha desenrolando
    p.append(rect_fill(24, 14, 56, 96, 10, r))
    p.append(rect_fill(24, 84, 56, 26, 10, rs))
    p.append(light_line(32, 24, 42, 20, rl, sw=8))
    p.append(rect(24, 14, 56, 96, 10, "none"))
    # padrão de losangos
    for (x, y) in [(40, 40), (64, 40), (52, 58), (40, 76), (64, 76), (52, 94)]:
        p.append(polygon(f"{x},{y-7} {x+6},{y} {x},{y+7} {x-6},{y}", rl, sw=4))
    # folha desenrolada à direita
    p.append(path_fill("M 80 78 L 112 78 L 112 110 L 80 110 Q 74 94 80 78 Z", rl))
    p.append(path("M 80 78 L 112 78 L 112 110 L 80 110 Q 74 94 80 78 Z", "none", sw=4))
    p.append(polygon("96,86 102,94 96,102 90,94", r, sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 20 door-frame
def door_frame():
    o, os_, ol = FAM["laranja"]
    p = []
    # batente de porta (sem a porta): dois montantes + lintel + soleira
    p.append(rect_fill(26, 14, 14, 100, 4, o))
    p.append(rect_fill(88, 14, 14, 100, 4, o))
    p.append(rect_fill(26, 14, 76, 14, 4, o))
    p.append(rect_fill(26, 100, 14, 14, 4, os_))
    p.append(rect_fill(88, 100, 14, 14, 4, os_))
    p.append(light_line(30, 24, 32, 44, ol, sw=8))
    p.append(rect(26, 14, 14, 100, 4, "none", sw=4))
    p.append(rect(88, 14, 14, 100, 4, "none", sw=4))
    p.append(rect(26, 14, 76, 14, 4, "none", sw=4))
    # soleira
    p.append(rect_fill(20, 108, 88, 10, 4, NEUTRAL_DARK))
    p.append(rect(20, 108, 88, 10, 4, "none", sw=4))
    # dobradiças no montante esquerdo
    for y in (40, 84):
        p.append(rect_fill(38, y, 6, 12, 2, NEUTRAL_DARK))
        p.append(rect(38, y, 6, 12, 2, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 21 window-frame
def window_frame():
    c, cs, cl = FAM["ciano"]
    p = []
    # janela com vidro e travessas
    p.append(rect_fill(20, 16, 88, 96, 6, cl))
    p.append(rect_fill(20, 88, 88, 24, 6, cs))
    p.append(light_line(30, 26, 44, 22, WHITE, sw=8))
    p.append(rect(20, 16, 88, 96, 6, "none"))
    # moldura: travessa vertical e horizontal
    p.append(rect_fill(58, 16, 12, 96, 4, NEUTRAL_LIGHT))
    p.append(rect(58, 16, 12, 96, 4, "none", sw=4))
    p.append(rect_fill(20, 58, 88, 12, 4, NEUTRAL_LIGHT))
    p.append(rect(20, 58, 88, 12, 4, "none", sw=4))
    # reflexo no vidro
    p.append(line(34, 84, 48, 34, WHITE, sw=5))
    p.append(line(44, 88, 58, 38, WHITE, sw=5))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 22 roof
def roof():
    v, vs, vl = FAM["vermelho"]
    p = []
    # telhado com telhas
    p.append(polygon("12,76 64,16 116,76", v))
    p.append(path_fill("M 12 76 L 116 76 L 108 64 L 20 64 Z", vs))
    p.append(light_line(44, 40, 54, 30, vl, sw=8))
    p.append(polygon("12,76 64,16 116,76", "none"))
    # fileiras de telhas
    p.append(line(30, 58, 98, 58, OUTLINE))
    p.append(line(44, 42, 84, 42, OUTLINE))
    p.append(line(40, 42, 36, 58, OUTLINE))
    p.append(line(64, 42, 64, 58, OUTLINE))
    p.append(line(88, 42, 92, 58, OUTLINE))
    p.append(line(28, 58, 24, 76, OUTLINE))
    p.append(line(52, 58, 50, 76, OUTLINE))
    p.append(line(76, 58, 78, 76, OUTLINE))
    p.append(line(100, 58, 104, 76, OUTLINE))
    # beiral
    p.append(rect_fill(10, 76, 108, 12, 4, NEUTRAL_DARK))
    p.append(rect(10, 76, 108, 12, 4, "none", sw=4))
    # cumeeira
    p.append(circ_fill(64, 18, 5, vl))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 23 chimney
def chimney():
    v, vs, vl = FAM["vermelho"]
    p = []
    # chaminé de tijolos com tampa e fumaça
    p.append(circ_fill(56, 14, 5, NEUTRAL_MID))
    p.append(circ(56, 14, 5, "none", sw=4))
    p.append(circ_fill(70, 12, 4, NEUTRAL_MID))
    p.append(circ(70, 12, 4, "none", sw=4))
    # corpo
    p.append(rect_fill(44, 30, 40, 84, 4, v))
    p.append(rect_fill(44, 92, 40, 22, 4, vs))
    p.append(light_line(50, 40, 56, 36, vl, sw=8))
    p.append(rect(44, 30, 40, 84, 4, "none"))
    # juntas de tijolo
    for y in (48, 66, 84):
        p.append(line(44, y, 84, y, OUTLINE))
    p.append(line(64, 30, 64, 48, OUTLINE))
    p.append(line(54, 48, 54, 66, OUTLINE))
    p.append(line(74, 48, 74, 66, OUTLINE))
    p.append(line(64, 66, 64, 84, OUTLINE))
    # tampa
    p.append(rect_fill(36, 20, 56, 12, 4, NEUTRAL_DARK))
    p.append(rect(36, 20, 56, 12, 4, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 24 fence-construction
def fence_construction():
    o, os_, ol = FAM["laranja"]
    p = []
    # cerca de obra: tábuas horizontais + postes + diagonal
    p.append(double_line(24, 20, 24, 112, NEUTRAL_DARK, w=9, ow=19))
    p.append(double_line(104, 20, 104, 112, NEUTRAL_DARK, w=9, ow=19))
    # diagonal de reforço
    p.append(line(24, 84, 104, 36, OUTLINE, sw=5))
    # três tábuas horizontais
    for y in (28, 56, 84):
        p.append(rect_fill(12, y, 104, 14, 4, o))
        p.append(rect_fill(12, y + 10, 104, 4, 2, os_))
        p.append(rect(12, y, 104, 14, 4, "none", sw=4))
    # parafusos nos postes
    for (x, y) in [(24, 35), (24, 63), (24, 91), (104, 35), (104, 63), (104, 91)]:
        p.append(circ_fill(x, y, 3, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 25 gate-construction
def gate_construction():
    p = []
    # portão de metal: moldura, barras verticais, diagonal, trinco
    p.append(rect_fill(16, 22, 96, 86, 6, NEUTRAL_LIGHT))
    p.append(rect_fill(16, 88, 96, 20, 6, NEUTRAL_MID))
    p.append(light_line(26, 32, 40, 28, WHITE, sw=8))
    p.append(rect(16, 22, 96, 86, 6, "none"))
    # barras verticais
    for x in (40, 64, 88):
        p.append(line(x, 22, x, 108, OUTLINE, sw=5))
    # diagonal
    p.append(line(16, 108, 112, 22, OUTLINE, sw=5))
    # dobradiças + trinco
    p.append(circ_fill(16, 40, 5, NEUTRAL_DARK))
    p.append(circ_fill(16, 90, 5, NEUTRAL_DARK))
    p.append(rect_fill(104, 58, 12, 10, 3, FAM["amarelo"][0]))
    p.append(rect(104, 58, 12, 10, 3, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

CONSTRUCTION_B = [
    ("cement", cement), ("cement-bag", cement_bag), ("concrete", concrete),
    ("concrete-block", concrete_block), ("wood-plank", wood_plank),
    ("wood-beam", wood_beam), ("steel-beam", steel_beam),
    ("ladder-construction", ladder_construction),
    ("step-ladder", step_ladder), ("scaffold", scaffold),
    ("scaffold-plank", scaffold_plank), ("measuring-tape", measuring_tape),
    ("level", level), ("spirit-level", spirit_level),
    ("trowel-construction", trowel_construction),
    ("paint-roller-construction", paint_roller_construction),
    ("paint-bucket", paint_bucket), ("paint-can", paint_can),
    ("wallpaper", wallpaper), ("door-frame", door_frame),
    ("window-frame", window_frame), ("roof", roof), ("chimney", chimney),
    ("fence-construction", fence_construction),
    ("gate-construction", gate_construction),
]

if __name__ == "__main__":
    assert len(CONSTRUCTION_B) == 25, len(CONSTRUCTION_B)
    for name, fn in CONSTRUCTION_B:
        save(name, fn())
