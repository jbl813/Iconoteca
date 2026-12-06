#!/usr/bin/env python3
"""ICONOTECA — CONSTRUCAO CIVIL, parte A (25 icones, Expansao 2).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada funcao retorna o inner SVG; save() grava source/svg/<nome>.svg.
NOMES COM COLISAO (ja existem de outra expansao): safety-goggles,
toolbox, wrench, screwdriver, pliers, saw, drill, bolt, nut -> gravados
com sufixo -construction. Os outros 16 usam o nome exato.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

EXISTING = {"safety-goggles", "toolbox", "wrench", "screwdriver",
            "pliers", "saw", "drill", "bolt", "nut"}

def save(name, inner):
    fname = name + "-construction" if name in EXISTING else name
    p = os.path.join(OUT, fname + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, fname))
    print(fname, os.path.getsize(p), "bytes")
    return fname

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ------------------------------------------------------------- 1 hard-hat
def hard_hat():
    y, ys, yl = FAM["amarelo"]
    p = []
    # cupula
    p.append(path_fill("M 22 76 A 42 40 0 0 1 106 76 Z", y))
    # sombra: faixa inferior da cupula (entre as cordas y=66 e y=76)
    p.append(path_fill("M 23.3 66 A 42 40 0 0 0 22 76 L 106 76 A 42 40 0 0 0 104.7 66 Z", ys))
    # luz: risca superior esquerda
    p.append(light_line(38, 52, 50, 38, yl, sw=8))
    # contorno da cupula redesenhado
    p.append(path("M 22 76 A 42 40 0 0 1 106 76 Z", "none"))
    # nervura central
    p.append(path_fill("M 56 74 L 56 42 Q 64 32 72 42 L 72 74 Z", yl))
    p.append(path("M 56 74 L 56 42 Q 64 32 72 42 L 72 74 Z", "none", sw=4))
    # aba
    p.append(rect(10, 74, 108, 12, 6, ys))
    p.append(line(22, 80, 34, 80, OUTLINE))
    p.append(line(94, 80, 106, 80, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------- 2 safety-vest
def safety_vest():
    o, os_, ol = FAM["laranja"]
    p = []
    # corpo com decote em V
    p.append(path_fill("M 30 14 L 56 14 L 64 38 L 72 14 L 98 14 L 114 28 L 114 110 L 14 110 L 14 28 Z", o))
    # sombra inferior
    p.append(path_fill("M 14 90 L 114 90 L 114 110 L 14 110 Z", os_))
    # luz superior esquerda
    p.append(light_line(22, 26, 22, 46, ol, sw=8))
    # contorno redesenhado
    p.append(path("M 30 14 L 56 14 L 64 38 L 72 14 L 98 14 L 114 28 L 114 110 L 14 110 L 14 28 Z", "none"))
    # faixas refletivas
    p.append(rect(18, 56, 92, 12, 6, NEUTRAL_LIGHT))
    p.append(rect(18, 74, 92, 12, 6, NEUTRAL_MID))
    # ziper abaixo do decote
    p.append(line(64, 40, 64, 54, OUTLINE))
    p.append(sp(108, 16))
    return "".join(p)

# --------------------------------------------------- 3 safety-goggles
def safety_goggles():
    c, cs, cl = FAM["ciano"]
    p = []
    # lentes
    p.append(rect(14, 46, 44, 36, 12, c))
    p.append(rect(70, 46, 44, 36, 12, c))
    # sombra inferior das lentes
    p.append(rect_fill(14, 66, 44, 16, 6, cs))
    p.append(rect_fill(70, 66, 44, 16, 6, cs))
    # luz
    p.append(light_line(22, 54, 32, 50, cl, sw=8))
    p.append(light_line(78, 54, 88, 50, cl, sw=8))
    # contorno das lentes
    p.append(rect(14, 46, 44, 36, 12, "none"))
    p.append(rect(70, 46, 44, 36, 12, "none"))
    # ponte
    p.append(line(58, 60, 70, 60, OUTLINE, sw=6))
    # hastes
    p.append(line(14, 62, 6, 58, OUTLINE, sw=6))
    p.append(line(114, 62, 122, 58, OUTLINE, sw=6))
    # brilho interno
    p.append(line(24, 72, 40, 72, WHITE, sw=4))
    p.append(line(80, 72, 96, 72, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------- 4 work-gloves
def work_gloves():
    y, ys, yl = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # dedos (3) atras da palma
    p.append(rect(34, 26, 15, 34, 7, y))
    p.append(rect(53, 20, 15, 40, 7, y))
    p.append(rect(72, 26, 15, 34, 7, y))
    # polegar a esquerda
    p.append(path_fill("M 30 62 Q 14 66 16 84 Q 18 98 30 96 L 30 62 Z", y))
    p.append(path("M 30 62 Q 14 66 16 84 Q 18 98 30 96 L 30 62 Z", "none", sw=4))
    # palma
    p.append(rect(30, 52, 68, 48, 12, y))
    # sombra inferior da palma
    p.append(rect_fill(30, 84, 68, 16, 6, ys))
    # luz
    p.append(light_line(38, 60, 48, 54, yl, sw=8))
    # contorno palma e dedos
    p.append(rect(30, 52, 68, 48, 12, "none"))
    p.append(rect(34, 26, 15, 34, 7, "none", sw=4))
    p.append(rect(53, 20, 15, 40, 7, "none", sw=4))
    p.append(rect(72, 26, 15, 34, 7, "none", sw=4))
    # separacao dos dedos
    p.append(line(49, 30, 49, 52, OUTLINE))
    p.append(line(68, 30, 68, 52, OUTLINE))
    # punho
    p.append(rect(26, 94, 76, 18, 6, b))
    p.append(line(38, 100, 90, 100, bl, sw=4))
    p.append(sp())
    return "".join(p)

# ----------------------------------------------------------- 5 work-boots
def work_boots():
    o, os_, ol = FAM["laranja"]
    p = []
    # corpo da bota (cano + pe)
    p.append(path_fill("M 32 108 L 32 40 Q 32 28 44 28 L 54 28 Q 62 28 64 36 L 68 62 Q 70 74 82 74 L 98 74 Q 108 74 108 84 L 108 96 Q 108 108 96 108 Z", o))
    # sombra inferior
    p.append(path_fill("M 32 88 L 32 108 L 96 108 Q 108 108 108 96 L 108 88 Z", os_))
    # luz no cano
    p.append(light_line(40, 36, 40, 56, ol, sw=8))
    # contorno redesenhado
    p.append(path("M 32 108 L 32 40 Q 32 28 44 28 L 54 28 Q 62 28 64 36 L 68 62 Q 70 74 82 74 L 98 74 Q 108 74 108 84 L 108 96 Q 108 108 96 108 Z", "none"))
    # sola
    p.append(rect(20, 104, 100, 10, 5, OUTLINE))
    # biqueira
    p.append(path("M 88 78 Q 104 78 104 92", "none", sw=4, stroke=OUTLINE))
    # cadarcos
    p.append(line(42, 44, 54, 44, OUTLINE))
    p.append(line(42, 54, 54, 54, OUTLINE))
    p.append(line(42, 64, 54, 64, OUTLINE))
    p.append(sp(110, 16))
    return "".join(p)

# ------------------------------------------------------------ 6 tool-belt
def tool_belt():
    o, os_, ol = FAM["laranja"]
    r, rs, rl = FAM["vermelho"]
    p = []
    # ferramentas enfiadas atras do cinto (cabos longos visiveis acima)
    p.append(double_line(30, 38, 30, 84, NEUTRAL_MID, w=6, ow=12))
    p.append(rect(24, 26, 12, 12, 3, r))
    p.append(double_line(94, 40, 94, 84, NEUTRAL_MID, w=6, ow=12))
    p.append(rect(84, 26, 20, 10, 3, NEUTRAL_MID))
    # cinto (mais fino, para os cabos aparecerem)
    p.append(rect(12, 52, 104, 16, 8, o))
    # sombra do cinto
    p.append(rect_fill(12, 60, 104, 8, 4, os_))
    # luz
    p.append(light_line(20, 57, 36, 57, ol, sw=8))
    # contorno do cinto
    p.append(rect(12, 52, 104, 16, 8, "none"))
    # fivela
    p.append(rect(54, 54, 20, 12, 4, NEUTRAL_LIGHT))
    # bolsos
    p.append(rect(20, 80, 30, 28, 6, os_))
    p.append(rect(78, 80, 30, 28, 6, os_))
    p.append(rect(20, 80, 30, 28, 6, "none", sw=4))
    p.append(rect(78, 80, 30, 28, 6, "none", sw=4))
    # costura dos bolsos
    p.append(line(28, 88, 42, 88, WHITE, sw=4))
    p.append(line(86, 88, 100, 88, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------------ 7 toolbox
def toolbox():
    r, rs, rl = FAM["vermelho"]
    p = []
    # corpo
    p.append(rect(12, 56, 104, 48, 8, r))
    # sombra inferior
    p.append(rect_fill(12, 84, 104, 20, 6, rs))
    # luz
    p.append(light_line(20, 62, 38, 62, rl, sw=8))
    # tampa
    p.append(rect(12, 44, 104, 16, 6, rs))
    # contorno corpo e tampa
    p.append(rect(12, 56, 104, 48, 8, "none"))
    p.append(rect(12, 44, 104, 16, 6, "none", sw=4))
    # alca
    p.append(double_path("M 48 46 Q 48 26 64 26 Q 80 26 80 46", NEUTRAL_LIGHT, w=8, ow=14))
    # fecho
    p.append(rect(58, 56, 12, 14, 3, NEUTRAL_LIGHT))
    p.append(rect(58, 56, 12, 14, 3, "none", sw=4))
    # cantos inferiores
    p.append(line(24, 96, 40, 96, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# --------------------------------------------------------- 8 claw-hammer
def claw_hammer():
    y, ys, yl = FAM["amarelo"]
    p = []
    # cabo diagonal
    p.append(double_line(64, 44, 102, 102, y, w=12, ow=20))
    # punho
    p.append(line(92, 88, 104, 102, OUTLINE, sw=6))
    # cabeca (bloco horizontal)
    p.append(polygon("18,22 56,14 62,36 24,44", NEUTRAL_MID))
    # garra (lado esquerdo, em V)
    p.append(polygon("18,22 4,14 10,32 20,38", NEUTRAL_MID))
    # sombra da cabeca
    p.append(polygon("24,36 62,28 62,36 24,44", NEUTRAL_DARK))
    # luz na cabeca
    p.append(light_line(26, 22, 48, 17, WHITE, sw=6))
    # face do martelo
    p.append(line(56, 14, 62, 36, OUTLINE))
    p.append(sp(110, 16))
    return "".join(p)

# -------------------------------------------------------------- 9 mallet
def mallet():
    o, os_, ol = FAM["laranja"]
    y, ys, yl = FAM["amarelo"]
    p = []
    # cabo vertical
    p.append(double_line(64, 58, 64, 104, y, w=12, ow=20))
    # cabeca
    p.append(rect(14, 22, 100, 36, 12, o))
    # sombra inferior da cabeca
    p.append(rect_fill(14, 42, 100, 16, 6, os_))
    # luz
    p.append(light_line(22, 30, 42, 30, ol, sw=8))
    # contorno da cabeca
    p.append(rect(14, 22, 100, 36, 12, "none"))
    # aros da cabeca
    p.append(line(30, 24, 30, 56, OUTLINE))
    p.append(line(98, 24, 98, 56, OUTLINE))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------------- 10 wrench
def wrench():
    p = []
    # boca aberta: arco em C (centro 88,40 r=18, abertura a direita)
    p.append(double_path("M 99.6 26.2 A 18 18 0 1 0 99.6 53.8", NEUTRAL_MID, w=12, ow=20))
    # cabo diagonal
    p.append(double_line(76, 54, 28, 100, NEUTRAL_MID, w=12, ow=20))
    # detalhe: furo na ponta do cabo
    p.append(circ_fill(30, 98, 4, OUTLINE))
    p.append(sp(112, 16))
    return "".join(p)

# -------------------------------------------------- 11 wrench-adjustable
def wrench_adjustable():
    p = []
    # garra fixa (esquerda) e movel (direita)
    p.append(rect(40, 12, 14, 30, 4, NEUTRAL_MID))
    p.append(rect(74, 12, 14, 30, 4, NEUTRAL_MID))
    # corpo da cabeca
    p.append(rect(40, 34, 48, 16, 6, NEUTRAL_MID))
    # sombra da cabeca
    p.append(rect_fill(40, 42, 48, 8, 4, NEUTRAL_DARK))
    # parafuso sem-fim
    p.append(circ(64, 46, 6, NEUTRAL_DARK, sw=4))
    # contorno cabeca
    p.append(rect(40, 12, 14, 30, 4, "none", sw=4))
    p.append(rect(74, 12, 14, 30, 4, "none", sw=4))
    p.append(rect(40, 34, 48, 16, 6, "none", sw=4))
    # cabo
    p.append(rect(54, 50, 20, 58, 8, NEUTRAL_MID))
    # sombra do cabo
    p.append(rect_fill(54, 92, 20, 16, 6, NEUTRAL_DARK))
    # luz no cabo
    p.append(light_line(60, 56, 60, 84, WHITE, sw=6))
    # contorno do cabo
    p.append(rect(54, 50, 20, 58, 8, "none"))
    # furo na ponta
    p.append(circ_fill(64, 100, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------- 12 screwdriver
def screwdriver():
    r, rs, rl = FAM["vermelho"]
    p = []
    # haste diagonal
    p.append(double_line(50, 42, 92, 86, NEUTRAL_MID, w=8, ow=16))
    # ponta chata
    p.append(polygon("92,86 106,100 100,106 86,92", NEUTRAL_DARK))
    # cabo (poligono diagonal)
    p.append(polygon("14,24 40,10 56,32 30,48", r))
    # sombra do cabo
    p.append(polygon("22,38 50,26 56,32 30,48", rs))
    # luz do cabo
    p.append(light_line(20, 22, 36, 16, rl, sw=6))
    # contorno do cabo
    p.append(polygon("14,24 40,10 56,32 30,48", "none"))
    # ranhuras do cabo
    p.append(line(28, 22, 42, 38, OUTLINE))
    p.append(line(22, 28, 36, 44, OUTLINE))
    p.append(sp(110, 16))
    return "".join(p)

# --------------------------------------------------- 13 screwdriver-flat
def screwdriver_flat():
    r, rs, rl = FAM["vermelho"]
    p = []
    # cabo vertical
    p.append(rect(44, 10, 40, 38, 12, r))
    # sombra do cabo
    p.append(rect_fill(44, 34, 40, 14, 6, rs))
    # luz do cabo
    p.append(light_line(50, 18, 62, 18, rl, sw=8))
    # contorno do cabo
    p.append(rect(44, 10, 40, 38, 12, "none"))
    # ranhuras do cabo
    p.append(line(56, 14, 56, 44, OUTLINE))
    p.append(line(72, 14, 72, 44, OUTLINE))
    # haste
    p.append(double_line(64, 48, 64, 94, NEUTRAL_MID, w=8, ow=16))
    # ponta chata (lamina)
    p.append(polygon("56,94 72,94 68,112 60,112", NEUTRAL_DARK))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------------- 14 pliers
def pliers():
    r, rs, rl = FAM["vermelho"]
    p = []
    # mandibulas (grandes, abertas em V)
    p.append(polygon("64,68 46,14 34,18 52,68", NEUTRAL_MID))
    p.append(polygon("64,68 82,14 94,18 76,68", NEUTRAL_MID))
    # sombra das mandibulas
    p.append(polygon("58,54 50,34 58,34 62,54", NEUTRAL_DARK))
    p.append(polygon("70,54 78,34 70,34 66,54", NEUTRAL_DARK))
    # cabos (pouco cruzados, quase verticais)
    p.append(double_line(58, 74, 38, 108, r, w=12, ow=20))
    p.append(double_line(70, 74, 90, 108, r, w=12, ow=20))
    # pivo
    p.append(circ(64, 68, 9, NEUTRAL_DARK))
    p.append(circ_fill(64, 68, 3, OUTLINE))
    # dentes das mandibulas
    p.append(line(48, 32, 56, 34, OUTLINE))
    p.append(line(80, 32, 72, 34, OUTLINE))
    p.append(sp(110, 16))
    return "".join(p)

# ----------------------------------------------------------------- 15 saw
def saw():
    o, os_, ol = FAM["laranja"]
    p = []
    # lamina com dentes (gerados): topo reto, base serrilhada
    pts = [(14, 86), (84, 18)]
    # dentes ao longo da borda inferior, de (92,28) ate (24,96)
    import math as _m
    x0, y0, x1, y1 = 92, 28, 24, 96
    n = 9
    for i in range(n + 1):
        t = i / n
        bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        # normal para fora da lamina (baixo-direita, perpendicular a borda)
        nx, ny = 0.707, 0.707
        if i % 2 == 0:
            pts.append((round(bx, 1), round(by, 1)))
        else:
            pts.append((round(bx + nx * 10, 1), round(by + ny * 10, 1)))
    pts.append((14, 86))
    poly = " ".join(f"{x},{y}" for x, y in pts)
    p.append(polygon(poly, NEUTRAL_MID))
    # luz junto a borda superior
    p.append(light_line(26, 78, 52, 52, WHITE, sw=6))
    # cabo (poligono no canto superior direito, maior)
    p.append(polygon("84,18 108,8 114,32 92,42", o))
    p.append(polygon("84,18 108,8 114,32 92,42", "none", sw=4))
    # furo do cabo
    p.append(circ(100, 24, 5, "none", sw=4))
    p.append(sp(14, 16))
    return "".join(p)

# -------------------------------------------------------- 16 saw-circular
def saw_circular():
    y, ys, yl = FAM["amarelo"]
    p = []
    # dentes ao redor da lamina (triangulos gerados)
    import math as _m
    cx, cy, r = 64, 74, 38
    teeth = []
    for i in range(16):
        a = _m.radians(i * 22.5)
        a2 = _m.radians(i * 22.5 + 11)
        a3 = _m.radians(i * 22.5 + 22.5)
        x1, y1 = round(cx + r * _m.cos(a), 1), round(cy + r * _m.sin(a), 1)
        x2, y2 = round(cx + (r + 7) * _m.cos(a2), 1), round(cy + (r + 7) * _m.sin(a2), 1)
        x3, y3 = round(cx + r * _m.cos(a3), 1), round(cy + r * _m.sin(a3), 1)
        teeth.append(polygon(f"{x1},{y1} {x2},{y2} {x3},{y3}", NEUTRAL_DARK, sw=4))
    p.extend(teeth)
    # lamina
    p.append(circ(cx, cy, r, NEUTRAL_MID))
    # sombra inferior da lamina
    p.append(shadow_cap_circle(cx, cy, r, cy + r * 0.45, NEUTRAL_DARK))
    # luz
    p.append(light_line(40, 52, 52, 42, WHITE, sw=6))
    # contorno da lamina
    p.append(circ(cx, cy, r, "none"))
    # eixo central
    p.append(circ(cx, cy, 8, NEUTRAL_DARK))
    p.append(circ_fill(cx, cy, 3, OUTLINE))
    # protecao (meio-anel superior)
    p.append(path_fill(f"M {cx-r} {cy} A {r} {r} 0 0 1 {cx+r} {cy} L {cx+r-12} {cy} A {r-12} {r-12} 0 0 0 {cx-r+12} {cy} Z", y))
    p.append(path(f"M {cx-r} {cy} A {r} {r} 0 0 1 {cx+r} {cy}", "none"))
    # cabo da protecao
    p.append(rect(56, 22, 16, 16, 4, ys))
    p.append(sp(112, 18))
    return "".join(p)

# ---------------------------------------------------------------- 17 drill
def drill():
    y, ys, yl = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # corpo
    p.append(rect(18, 34, 66, 30, 10, y))
    # sombra do corpo
    p.append(rect_fill(18, 50, 66, 14, 6, ys))
    # luz do corpo
    p.append(light_line(26, 40, 42, 40, yl, sw=8))
    # contorno do corpo
    p.append(rect(18, 34, 66, 30, 10, "none"))
    # mandril
    p.append(rect(84, 40, 14, 18, 4, NEUTRAL_MID))
    p.append(rect(84, 40, 14, 18, 4, "none", sw=4))
    # broca
    p.append(double_line(98, 49, 118, 49, NEUTRAL_DARK, w=6, ow=12))
    # empunhadura
    p.append(rect(28, 64, 18, 38, 6, b))
    p.append(rect(28, 64, 18, 38, 6, "none", sw=4))
    # gatilho
    p.append(rect(46, 64, 8, 12, 3, OUTLINE))
    # base da bateria
    p.append(rect(20, 98, 34, 12, 4, bs))
    p.append(rect(20, 98, 34, 12, 4, "none", sw=4))
    # ventilacao do corpo
    p.append(line(28, 56, 44, 56, OUTLINE))
    p.append(line(56, 56, 72, 56, OUTLINE))
    p.append(sp(110, 16))
    return "".join(p)

# ------------------------------------------------------------ 18 drill-bit
def drill_bit():
    p = []
    # haste diagonal
    p.append(double_line(24, 104, 90, 38, NEUTRAL_MID, w=10, ow=18))
    # espirais (ranhuras cruzadas)
    p.append(line(36, 98, 46, 88, OUTLINE))
    p.append(line(52, 82, 62, 72, OUTLINE))
    p.append(line(68, 66, 78, 56, OUTLINE))
    # ponta (triangulo)
    p.append(polygon("90,38 112,16 104,30 94,42", NEUTRAL_DARK))
    p.append(polygon("90,38 112,16 104,30 94,42", "none", sw=4))
    # encaixe (base)
    p.append(rect(12, 100, 18, 16, 4, NEUTRAL_DARK))
    p.append(rect(12, 100, 18, 16, 4, "none", sw=4))
    p.append(sp(110, 16))
    return "".join(p)

# ----------------------------------------------------------------- 19 nails
def nails():
    p = []
    # prego 1 (inclinado p/ esquerda)
    p.append(double_line(22, 104, 50, 48, NEUTRAL_MID, w=8, ow=16))
    p.append(circ(52, 42, 9, NEUTRAL_MID))
    # prego 2 (vertical, mais alto)
    p.append(double_line(64, 106, 64, 40, NEUTRAL_MID, w=8, ow=16))
    p.append(circ(64, 32, 9, NEUTRAL_MID))
    # prego 3 (inclinado p/ direita)
    p.append(double_line(106, 104, 78, 48, NEUTRAL_MID, w=8, ow=16))
    p.append(circ(76, 42, 9, NEUTRAL_MID))
    # brilho nas cabecas
    p.append(circ_fill(49, 39, 2, WHITE))
    p.append(circ_fill(61, 29, 2, WHITE))
    p.append(circ_fill(73, 39, 2, WHITE))
    p.append(sp(112, 16))
    return "".join(p)

# ---------------------------------------------------------------- 20 screws
def screws():
    p = []
    # parafuso 1 (esquerda, medio)
    p.append(rect(26, 20, 20, 12, 4, NEUTRAL_MID))
    p.append(rect(26, 20, 20, 12, 4, "none", sw=4))
    p.append(line(30, 26, 42, 26, OUTLINE))
    p.append(rect(31, 32, 10, 62, 4, NEUTRAL_MID))
    p.append(rect(31, 32, 10, 62, 4, "none", sw=4))
    # parafuso 2 (centro, alto)
    p.append(rect(54, 12, 20, 12, 4, NEUTRAL_MID))
    p.append(rect(54, 12, 20, 12, 4, "none", sw=4))
    p.append(line(58, 18, 70, 18, OUTLINE))
    p.append(rect(59, 24, 10, 78, 4, NEUTRAL_MID))
    p.append(rect(59, 24, 10, 78, 4, "none", sw=4))
    # parafuso 3 (direita, baixo)
    p.append(rect(82, 28, 20, 12, 4, NEUTRAL_MID))
    p.append(rect(82, 28, 20, 12, 4, "none", sw=4))
    p.append(line(86, 34, 98, 34, OUTLINE))
    p.append(rect(87, 40, 10, 54, 4, NEUTRAL_MID))
    p.append(rect(87, 40, 10, 54, 4, "none", sw=4))
    # roscas (linhas inclinadas nas hastes)
    for y0 in (44, 56, 68, 80):
        p.append(line(31, y0, 41, y0 + 6, OUTLINE))
    for y0 in (36, 48, 60, 72, 84):
        p.append(line(59, y0, 69, y0 + 6, OUTLINE))
    for y0 in (52, 64, 76):
        p.append(line(87, y0, 97, y0 + 6, OUTLINE))
    # pontas
    p.append(polygon("31,94 41,94 36,106", NEUTRAL_DARK))
    p.append(polygon("59,102 69,102 64,114", NEUTRAL_DARK))
    p.append(polygon("87,94 97,94 92,106", NEUTRAL_DARK))
    p.append(sp(112, 16))
    return "".join(p)

# ------------------------------------------------------------------ 21 bolt
def bolt():
    import math as _m
    p = []
    # cabeca hexagonal
    pts = [(round(64 + 22 * _m.cos(_m.radians(-90 + i * 60)), 1),
            round(34 + 22 * _m.sin(_m.radians(-90 + i * 60)), 1)) for i in range(6)]
    hexp = " ".join(f"{x},{y}" for x, y in pts)
    p.append(polygon(hexp, NEUTRAL_MID))
    # faceta superior da cabeca
    p.append(polygon(f"{pts[0][0]},{pts[0][1]} {pts[1][0]},{pts[1][1]} {pts[2][0]},{pts[2][1]} 64,34", NEUTRAL_LIGHT))
    # haste
    p.append(rect(54, 52, 20, 52, 4, NEUTRAL_DARK))
    p.append(rect(54, 52, 20, 52, 4, "none", sw=4))
    # roscas
    for y0 in (62, 72, 82, 92):
        p.append(line(54, y0, 74, y0, OUTLINE))
    # ponta chanfrada
    p.append(polygon("54,104 74,104 68,114 60,114", NEUTRAL_MID))
    p.append(polygon("54,104 74,104 68,114 60,114", "none", sw=4))
    p.append(sp(110, 16))
    return "".join(p)

# ------------------------------------------------------------------- 22 nut
def nut():
    import math as _m
    p = []
    # porca hexagonal
    pts = [(round(64 + 44 * _m.cos(_m.radians(-90 + i * 60)), 1),
            round(64 + 44 * _m.sin(_m.radians(-90 + i * 60)), 1)) for i in range(6)]
    hexp = " ".join(f"{x},{y}" for x, y in pts)
    p.append(polygon(hexp, NEUTRAL_MID))
    # sombra inferior (metade de baixo mais escura)
    p.append(polygon(f"{pts[2][0]},{pts[2][1]} {pts[3][0]},{pts[3][1]} {pts[4][0]},{pts[4][1]} 64,64", NEUTRAL_DARK))
    # luz no topo
    p.append(light_line(40, 34, 56, 26, WHITE, sw=8))
    # furo hexagonal interno (sem preenchimento: ve-se o fundo)
    inner = [(round(64 + 20 * _m.cos(_m.radians(-90 + i * 60)), 1),
              round(64 + 20 * _m.sin(_m.radians(-90 + i * 60)), 1)) for i in range(6)]
    innerp = " ".join(f"{x},{y}" for x, y in inner)
    p.append(polygon(innerp, "none", sw=4))
    # contorno externo
    p.append(polygon(hexp, "none"))
    p.append(sp(112, 16))
    return "".join(p)

# ----------------------------------------------------------------- 23 brick
def brick():
    r, rs, rl = FAM["vermelho"]
    p = []
    p.append(rect(14, 44, 100, 40, 6, r))
    # sombra inferior
    p.append(rect_fill(14, 66, 100, 18, 6, rs))
    # luz superior esquerda
    p.append(light_line(22, 52, 42, 52, rl, sw=8))
    # contorno
    p.append(rect(14, 44, 100, 40, 6, "none"))
    # textura: pequenos pontos
    p.append(circ_fill(34, 58, 3, rs))
    p.append(circ_fill(88, 60, 3, rs))
    p.append(circ_fill(64, 74, 3, rs))
    p.append(sp())
    return "".join(p)

# ----------------------------------------------------------------- 24 bricks
def bricks():
    r, rs, rl = FAM["vermelho"]
    p = []
    # base: dois tijolos
    p.append(rect(14, 70, 46, 34, 6, r))
    p.append(rect(68, 70, 46, 34, 6, r))
    # topo: um tijolo centrado
    p.append(rect(41, 32, 46, 34, 6, r))
    # sombras inferiores
    p.append(rect_fill(14, 90, 46, 14, 6, rs))
    p.append(rect_fill(68, 90, 46, 14, 6, rs))
    p.append(rect_fill(41, 52, 46, 14, 6, rs))
    # luzes
    p.append(light_line(20, 76, 34, 76, rl, sw=6))
    p.append(light_line(74, 76, 88, 76, rl, sw=6))
    p.append(light_line(47, 38, 61, 38, rl, sw=6))
    # contornos
    p.append(rect(14, 70, 46, 34, 6, "none", sw=4))
    p.append(rect(68, 70, 46, 34, 6, "none", sw=4))
    p.append(rect(41, 32, 46, 34, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------------- 25 brick-wall
def brick_wall():
    r, rs, rl = FAM["vermelho"]
    p = []
    # base do muro
    p.append(rect(12, 24, 104, 80, 6, r))
    # sombra inferior
    p.append(rect_fill(12, 84, 104, 20, 6, rs))
    # luz superior esquerda
    p.append(light_line(20, 32, 40, 32, rl, sw=8))
    # juntas de argamassa (horizontais)
    for y0 in (44, 64, 84):
        p.append(line(12, y0, 116, y0, NEUTRAL_LIGHT, sw=4))
    # juntas verticais (desencontradas por fileira)
    for x0 in (38, 64, 90):
        p.append(line(x0, 24, x0, 44, NEUTRAL_LIGHT, sw=4))
    for x0 in (25, 51, 77, 103):
        p.append(line(x0, 44, x0, 64, NEUTRAL_LIGHT, sw=4))
    for x0 in (38, 64, 90):
        p.append(line(x0, 64, x0, 84, NEUTRAL_LIGHT, sw=4))
    for x0 in (25, 51, 77, 103):
        p.append(line(x0, 84, x0, 104, NEUTRAL_LIGHT, sw=4))
    # contorno
    p.append(rect(12, 24, 104, 80, 6, "none"))
    p.append(sp(112, 14))
    return "".join(p)

CONSTRUCTION_A = [
    ("hard-hat", hard_hat),
    ("safety-vest", safety_vest),
    ("safety-goggles", safety_goggles),
    ("work-gloves", work_gloves),
    ("work-boots", work_boots),
    ("tool-belt", tool_belt),
    ("toolbox", toolbox),
    ("claw-hammer", claw_hammer),
    ("mallet", mallet),
    ("wrench", wrench),
    ("wrench-adjustable", wrench_adjustable),
    ("screwdriver", screwdriver),
    ("screwdriver-flat", screwdriver_flat),
    ("pliers", pliers),
    ("saw", saw),
    ("saw-circular", saw_circular),
    ("drill", drill),
    ("drill-bit", drill_bit),
    ("nails", nails),
    ("screws", screws),
    ("bolt", bolt),
    ("nut", nut),
    ("brick", brick),
    ("bricks", bricks),
    ("brick-wall", brick_wall),
]

if __name__ == "__main__":
    for name, fn in CONSTRUCTION_A:
        save(name, fn())
    print(f"{len(CONSTRUCTION_A)} icones gravados")
