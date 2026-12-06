#!/usr/bin/env python3
"""ICONOTECA — Expansão 2, ENERGIA E SUSTENTABILIDADE, metade B (25 ícones).
Estilo Lineal Color (kit do Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada, objeto apertado 100-112, 1 faísca amarela por ícone.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
ATENÇÃO: radiation.svg e compost-bin.svg já existem (outra expansão) ->
este lote grava os seus como radiation-energy.svg e compost-bin-energy.svg
e nunca sobrescreve arquivos alheios.
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

# Colisões conhecidas (verificadas antes do lote): radiation.svg e
# compost-bin.svg já existiam, de outra expansão — nunca sobrescrever.
# Os demais 23 nomes não existiam; são gravados com o nome exato e
# regravações deste script sobrescrevem apenas os seus próprios arquivos.
COLLISIONS = {"radiation": "radiation-energy", "compost-bin": "compost-bin-energy"}

def save(name, inner):
    out = COLLISIONS.get(name, name)
    if out != name:
        print(f"COLISAO: {name}.svg ja existe (outra expansao); gravando {out}.svg")
    p = os.path.join(OUT, out + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, out))
    print(out, os.path.getsize(p), "bytes")
    return out

def sp(cx=110, cy=18, s=7):
    return spark(cx, cy, s)

def ell(cx, cy, rx, ry, fill, sw=6, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def wedge(cx, cy, r0, r1, a0, a1):
    """Setor anelar (pá do símbolo de radiação), ângulos em graus."""
    def pt(r, a):
        t = math.radians(a)
        return (round(cx + r * math.cos(t), 1), round(cy + r * math.sin(t), 1))
    x0, y0 = pt(r1, a0)
    x1, y1 = pt(r1, a1)
    x2, y2 = pt(r0, a1)
    x3, y3 = pt(r0, a0)
    return (f"M {x0} {y0} A {r1} {r1} 0 0 1 {x1} {y1} "
            f"L {x2} {y2} A {r0} {r0} 0 0 0 {x3} {y3} Z")

def bolt_pts(cx, cy, s):
    """Polígono de um raio centrado em (cx,cy), meia-altura s."""
    p = [(-0.15, -1), (0.45, -1), (0.05, -0.05), (0.4, -0.05),
         (-0.35, 1), (-0.05, 0.1), (-0.4, 0.1)]
    return " ".join(f"{round(cx + dx * s, 1)},{round(cy + dy * s, 1)}" for dx, dy in p)

def drop_d(cx, top, r):
    """Gota: ponta em (cx,top), meia-largura r, base circular."""
    cyb = top + 1.6 * r
    return (f"M {cx} {top} "
            f"C {round(cx + 0.75 * r, 1)} {round(top + 0.9 * r, 1)} "
            f"{cx + r} {round(top + 1.1 * r, 1)} {cx + r} {round(cyb, 1)} "
            f"A {r} {r} 0 1 1 {cx - r} {round(cyb, 1)} "
            f"C {cx - r} {round(top + 1.1 * r, 1)} "
            f"{round(cx - 0.75 * r, 1)} {round(top + 0.9 * r, 1)} {cx} {top} Z")

def leaf_d(cx, cy, w, h):
    """Folha vertical simples centrada em (cx,cy), largura w, altura h."""
    return (f"M {cx} {cy - h / 2} Q {cx + w / 2} {cy - h / 4} {cx + w / 2} {cy + h / 6} "
            f"Q {cx + w / 4} {cy + h / 2} {cx} {cy + h / 2} "
            f"Q {cx - w / 4} {cy + h / 2} {cx - w / 2} {cy + h / 6} "
            f"Q {cx - w / 2} {cy - h / 4} {cx} {cy - h / 2} Z")

# ---------------------------------------------------------------- 1 radiation
def radiation():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(64, 64, 50, a))
    p.append(shadow_cap_circle(64, 64, 50, 86, a_s))
    p.append(light_line(30, 38, 44, 28, a_l, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # três pás do trevo
    for (a0, a1) in ((-120, -60), (0, 60), (120, 180)):
        p.append(path_fill(wedge(64, 64, 15, 42, a0, a1), OUTLINE))
    p.append(circ_fill(64, 64, 12, OUTLINE))
    p.append(circ_fill(64, 64, 4, a_l))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 recycling
def recycling():
    g, gs, gl = FAM["verde"]
    p = []
    # triângulo de setas perseguidoras
    p.append(double_line(22, 34, 88, 34, g, w=12, ow=22))
    p.append(polygon("88,22 114,34 88,46", g))
    p.append(double_line(100, 48, 76, 106, g, w=12, ow=22))
    p.append(polygon("72,115 84,109 68,103", g))
    p.append(double_line(60, 106, 34, 48, g, w=12, ow=22))
    p.append(polygon("30,39 42,44 26,52", g))
    # folhinha no centro
    p.append(path_fill(leaf_d(64, 68, 26, 30), gs))
    p.append(path(leaf_d(64, 68, 26, 30), "none", sw=4))
    p.append(line(64, 58, 64, 80, gl, sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 3 recycle-bin
def recycle_bin():
    g, gs, gl = FAM["verde"]
    p = []
    # corpo trapezoidal
    p.append(path_fill("M 22 48 L 106 48 L 98 114 L 30 114 Z", g))
    p.append(path_fill("M 30 96 L 98 96 L 96 114 L 32 114 Z", gs))
    p.append(light_line(32, 58, 42, 52, gl, sw=8))
    p.append(path("M 22 48 L 106 48 L 98 114 L 30 114 Z", "none"))
    # nervuras + triângulo branco na frente
    p.append(line(50, 56, 48, 106, gs, sw=4))
    p.append(line(78, 56, 80, 106, gs, sw=4))
    p.append(path("M 50 76 L 78 76 L 64 96 Z", "none", sw=4, stroke=WHITE))
    # tampa + alça
    p.append(rect_fill(14, 32, 100, 14, 7, gs))
    p.append(rect(14, 32, 100, 14, 7, "none"))
    p.append(rect_fill(52, 22, 24, 10, 5, g))
    p.append(rect(52, 22, 24, 10, 5, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 4 recycle-symbol
def recycle_symbol():
    g, gs, gl = FAM["verde"]
    p = []
    # disco claro de fundo
    p.append(circ_fill(64, 64, 50, gl))
    p.append(shadow_cap_circle(64, 64, 50, 86, g))
    p.append(light_line(32, 38, 46, 28, WHITE, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # símbolo: setas em verde escuro
    p.append(line(36, 48, 88, 48, gs, sw=10))
    p.append(polygon("88,38 108,48 88,58", gs, sw=4))
    p.append(line(94, 58, 74, 96, gs, sw=10))
    p.append(polygon("70,104 81,100 67,92", gs, sw=4))
    p.append(line(60, 96, 40, 58, gs, sw=10))
    p.append(polygon("36,50 47,54 33,62", gs, sw=4))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 compost
def compost():
    g, gs, gl = FAM["verde"]
    p = []
    # monte de composto
    p.append(path_fill("M 14 110 Q 14 62 64 62 Q 114 62 114 110 Z", g))
    p.append(path_fill("M 20 92 Q 64 82 108 92 L 108 110 L 20 110 Z", gs))
    p.append(light_line(30, 76, 44, 68, gl, sw=8))
    p.append(path("M 14 110 Q 14 62 64 62 Q 114 62 114 110 Z", "none"))
    # broto no topo
    p.append(line(64, 62, 64, 38, gs, sw=6))
    p.append(path_fill("M 64 44 Q 44 34 38 18 Q 56 20 64 34 Z", gs))
    p.append(path("M 64 44 Q 44 34 38 18 Q 56 20 64 34 Z", "none", sw=4))
    p.append(path_fill("M 64 40 Q 84 30 90 14 Q 72 16 64 30 Z", g))
    p.append(path("M 64 40 Q 84 30 90 14 Q 72 16 64 30 Z", "none", sw=4))
    # textura + casca de ovo
    p.append(circ_fill(40, 98, 5, gl))
    p.append(circ_fill(60, 102, 5, gl))
    p.append(path_fill("M 88 80 Q 96 80 96 88 Q 96 94 88 94 Q 80 94 80 88 Q 80 80 88 80 Z", WHITE))
    p.append(path("M 88 80 Q 96 80 96 88 Q 96 94 88 94 Q 80 94 80 88 Q 80 80 88 80 Z", "none", sw=4))
    p.append(sp(110, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 6 compost-bin
def compost_bin():
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # broto saindo por trás da tampa
    p.append(line(40, 46, 36, 28, gs, sw=5))
    p.append(path_fill("M 36 30 Q 24 24 22 14 Q 34 14 38 24 Z", g))
    p.append(path("M 36 30 Q 24 24 22 14 Q 34 14 38 24 Z", "none", sw=4))
    # corpo
    p.append(path_fill("M 26 50 L 102 50 L 94 114 L 34 114 Z", o))
    p.append(path_fill("M 34 96 L 94 96 L 92 114 L 36 114 Z", os_))
    p.append(light_line(36, 60, 46, 54, ol, sw=8))
    p.append(path("M 26 50 L 102 50 L 94 114 L 34 114 Z", "none"))
    # nervuras + folha na frente
    p.append(line(48, 58, 46, 106, os_, sw=4))
    p.append(line(80, 58, 82, 106, os_, sw=4))
    p.append(path_fill("M 64 66 Q 80 70 78 88 Q 62 90 56 78 Q 58 68 64 66 Z", g))
    p.append(path("M 64 66 Q 80 70 78 88 Q 62 90 56 78 Q 58 68 64 66 Z", "none", sw=4))
    p.append(line(64, 72, 72, 84, gl, sw=4))
    # tampa entreaberta (inclinada)
    p.append(polygon("20,44 104,32 108,44 24,56", os_))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 7 leaf-energy
def leaf_energy():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # folha grande na diagonal
    p.append(path_fill("M 12 114 Q 10 28 112 14 Q 116 106 12 114 Z", g))
    p.append(path_fill("M 12 114 Q 70 108 104 60 Q 108 104 12 114 Z", gs))
    p.append(light_line(28, 46, 46, 32, gl, sw=8))
    p.append(path("M 12 114 Q 10 28 112 14 Q 116 106 12 114 Z", "none"))
    p.append(line(20, 106, 104, 22, gs, sw=4))
    # raio amarelo no centro
    p.append(polygon(bolt_pts(64, 64, 28), a, sw=5))
    p.append(sp(16, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 8 eco
def eco():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    # folha vertical
    p.append(path_fill("M 64 14 Q 108 40 104 84 Q 64 108 22 84 Q 16 40 64 14 Z", g))
    p.append(path_fill("M 22 84 Q 64 100 104 84 Q 100 104 64 108 Q 26 104 22 84 Z", gs))
    p.append(light_line(40, 36, 54, 26, gl, sw=8))
    p.append(path("M 64 14 Q 108 40 104 84 Q 64 108 22 84 Q 16 40 64 14 Z", "none"))
    p.append(line(64, 24, 64, 100, gs, sw=4))
    # globo aninhado na base
    p.append(circ_fill(88, 88, 22, b))
    p.append(shadow_cap_circle(88, 88, 22, 100, bs))
    p.append(light_line(76, 76, 82, 70, bl, sw=6))
    p.append(circ(88, 88, 22, "none", sw=4))
    p.append(path_fill("M 78 78 Q 86 74 92 80 Q 88 88 80 86 Q 76 82 78 78 Z", g))
    p.append(path_fill("M 88 92 Q 94 90 96 96 Q 90 100 86 96 Z", g))
    p.append(path("M 88 66 A 22 22 0 0 1 88 110", "none", sw=4, stroke=OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 9 eco-house
def eco_house():
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # chaminé atrás do telhado
    p.append(rect_fill(82, 22, 12, 16, 4, os_))
    p.append(rect(82, 22, 12, 16, 4, "none", sw=4))
    # corpo da casa
    p.append(path_fill("M 24 60 L 64 22 L 104 60 L 104 112 L 24 112 Z", g))
    p.append(path_fill("M 24 94 L 104 94 L 104 112 L 24 112 Z", gs))
    p.append(light_line(34, 44, 46, 34, gl, sw=8))
    p.append(path("M 24 60 L 64 22 L 104 60 L 104 112 L 24 112 Z", "none"))
    # faixa do telhado
    p.append(path_fill("M 24 60 L 64 22 L 104 60 L 96 66 L 64 34 L 32 66 Z", o))
    p.append(path("M 24 60 L 64 22 L 104 60 L 96 66 L 64 34 L 32 66 Z", "none", sw=4))
    # painel solar na água esquerda do telhado
    p.append(polygon("32,50 50,32 58,40 40,58", b, sw=4))
    p.append(line(41, 41, 49, 49, bl, sw=4))
    # porta + janelas (folha na janela esquerda)
    p.append(rect_fill(56, 84, 16, 28, 6, gs))
    p.append(rect(56, 84, 16, 28, 6, "none", sw=4))
    p.append(rect_fill(36, 70, 16, 16, 4, WHITE))
    p.append(rect(36, 70, 16, 16, 4, "none", sw=4))
    p.append(path_fill(leaf_d(44, 78, 10, 12), g))
    p.append(rect_fill(76, 70, 16, 16, 4, FAM["ciano"][2]))
    p.append(rect(76, 70, 16, 16, 4, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 10 eco-car
def eco_car():
    g, gs, gl = FAM["verde"]
    p = []
    # folha brotando do teto
    p.append(line(64, 38, 64, 26, gs, sw=5))
    p.append(path_fill("M 64 28 Q 50 22 46 12 Q 60 12 66 22 Z", gs))
    p.append(path("M 64 28 Q 50 22 46 12 Q 60 12 66 22 Z", "none", sw=4))
    p.append(path_fill("M 64 26 Q 78 20 82 12 Q 68 12 62 22 Z", g))
    p.append(path("M 64 26 Q 78 20 82 12 Q 68 12 62 22 Z", "none", sw=4))
    # carroceria
    body = ("M 18 84 Q 18 66 36 62 L 46 44 Q 50 38 58 38 L 78 38 "
            "Q 86 38 90 44 L 100 60 Q 112 64 112 78 L 112 88 Q 112 94 104 94 "
            "L 24 94 Q 18 94 18 84 Z")
    p.append(path_fill(body, g))
    p.append(path_fill("M 18 86 L 112 86 L 112 90 Q 112 94 104 94 L 24 94 Q 18 94 18 86 Z", gs))
    p.append(light_line(30, 58, 44, 50, gl, sw=8))
    p.append(path(body, "none"))
    # janelas
    p.append(polygon("54,46 62,46 62,58 50,58", FAM["ciano"][2], sw=4))
    p.append(polygon("68,46 80,46 88,58 68,58", FAM["ciano"][2], sw=4))
    # folha na porta
    p.append(path_fill("M 66 68 Q 74 70 72 78 Q 64 78 62 72 Z", gs))
    # rodas
    p.append(circ_fill(40, 94, 12, OUTLINE))
    p.append(circ_fill(40, 94, 5, NEUTRAL_MID))
    p.append(circ_fill(90, 94, 12, OUTLINE))
    p.append(circ_fill(90, 94, 5, NEUTRAL_MID))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 11 eco-bulb
def eco_bulb():
    g, gs, gl = FAM["verde"]
    p = []
    # bulbo de vidro verde
    p.append(circ_fill(64, 56, 42, g))
    p.append(shadow_cap_circle(64, 56, 42, 78, gs))
    p.append(light_line(38, 34, 50, 26, gl, sw=8))
    p.append(circ(64, 56, 42, "none"))
    # folha dentro do bulbo
    p.append(line(64, 86, 64, 66, gs, sw=4))
    p.append(path_fill("M 64 70 Q 50 64 46 52 Q 58 52 64 62 Z", gs))
    p.append(path("M 64 70 Q 50 64 46 52 Q 58 52 64 62 Z", "none", sw=4))
    p.append(path_fill("M 64 66 Q 78 60 82 48 Q 70 48 64 58 Z", gl))
    p.append(path("M 64 66 Q 78 60 82 48 Q 70 48 64 58 Z", "none", sw=4))
    # pescoço + base
    p.append(rect_fill(52, 92, 24, 10, 5, g))
    p.append(rect(52, 92, 24, 10, 5, "none", sw=4))
    p.append(rect_fill(50, 102, 28, 10, 4, NEUTRAL_MID))
    p.append(rect(50, 102, 28, 10, 4, "none", sw=4))
    p.append(rect_fill(56, 110, 16, 6, 3, NEUTRAL_DARK))
    p.append(rect(56, 110, 16, 6, 3, "none", sw=4))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 sprout
def sprout():
    g, gs, gl = FAM["verde"]
    p = []
    # solo
    p.append(path_fill("M 14 112 L 14 102 Q 64 82 114 102 L 114 112 Z", gs))
    p.append(path("M 14 112 L 14 102 Q 64 82 114 102 L 114 112 Z", "none"))
    p.append(circ_fill(40, 104, 4, gl))
    p.append(circ_fill(88, 104, 4, gl))
    # haste + 3 folhas
    p.append(line(64, 92, 64, 52, gs, sw=6))
    p.append(path_fill("M 64 56 Q 40 48 32 26 Q 54 26 64 44 Z", g))
    p.append(path("M 64 56 Q 40 48 32 26 Q 54 26 64 44 Z", "none"))
    p.append(path_fill("M 64 52 Q 88 44 96 22 Q 74 22 64 40 Z", gs))
    p.append(path("M 64 52 Q 88 44 96 22 Q 74 22 64 40 Z", "none"))
    p.append(path_fill("M 64 48 Q 56 34 64 20 Q 72 34 64 48 Z", gl))
    p.append(path("M 64 48 Q 56 34 64 20 Q 72 34 64 48 Z", "none", sw=4))
    p.append(line(60, 50, 44, 34, gl, sw=4))
    p.append(line(68, 46, 84, 30, g, sw=4))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 sprout-hand
def sprout_hand():
    g, gs, gl = FAM["verde"]
    skin, skin_s, skin_l = FAM["laranja"][2], FAM["laranja"][0], "#FFFFFF"
    p = []
    # broto (atrás dos dedos)
    p.append(line(64, 48, 64, 26, gs, sw=5))
    p.append(path_fill("M 64 30 Q 50 24 46 14 Q 60 14 66 22 Z", gs))
    p.append(path("M 64 30 Q 50 24 46 14 Q 60 14 66 22 Z", "none", sw=4))
    p.append(path_fill("M 64 28 Q 78 22 82 12 Q 68 12 62 20 Z", g))
    p.append(path("M 64 28 Q 78 22 82 12 Q 68 12 62 20 Z", "none", sw=4))
    # dedos
    for (x, y, h) in ((28, 52, 26), (42, 46, 32), (56, 46, 32), (70, 52, 26)):
        p.append(rect_fill(x, y, 12, h, 6, skin))
        p.append(rect(x, y, 12, h, 6, "none", sw=4))
    # palma
    p.append(rect_fill(24, 70, 80, 38, 10, skin))
    p.append(path("M 24 76 L 24 98 Q 24 108 36 108 L 92 108 Q 104 108 104 98 L 104 76",
                  "none", sw=6, stroke=OUTLINE))
    p.append(line(24, 78, 104, 78, FAM["laranja"][0], sw=4))
    # polegar à esquerda
    p.append(path_fill("M 24 86 Q 14 84 14 74 Q 14 66 22 68 L 28 74 Z", skin))
    p.append(path("M 24 86 Q 14 84 14 74 Q 14 66 22 68 L 28 74 Z", "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 14 earth-day
def earth_day():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    a = FAM["amarelo"][0]
    p = []
    # folhinhas no topo do globo
    p.append(line(64, 34, 64, 24, gs, sw=4))
    p.append(path_fill("M 64 34 Q 52 28 46 16 Q 58 16 66 26 Z", g))
    p.append(path("M 64 34 Q 52 28 46 16 Q 58 16 66 26 Z", "none", sw=4))
    p.append(path_fill("M 64 32 Q 76 26 82 14 Q 70 14 62 24 Z", gs))
    p.append(path("M 64 32 Q 76 26 82 14 Q 70 14 62 24 Z", "none", sw=4))
    # globo
    p.append(circ_fill(64, 70, 38, b))
    p.append(shadow_cap_circle(64, 70, 38, 88, bs))
    p.append(light_line(38, 48, 50, 38, bl, sw=8))
    p.append(circ(64, 70, 38, "none"))
    p.append(path_fill("M 42 60 Q 52 52 62 60 Q 58 72 46 70 Q 42 66 42 60 Z", g))
    p.append(path_fill("M 66 82 Q 78 76 88 84 Q 84 96 72 94 Q 66 88 66 82 Z", g))
    p.append(path("M 64 32 A 38 38 0 0 1 64 108", "none", sw=4, stroke=OUTLINE))
    p.append(line(26, 70, 102, 70, OUTLINE, sw=4))
    # pontinhos laterais
    p.append(circ_fill(20, 68, 5, a))
    p.append(circ(20, 68, 5, "none", sw=4))
    p.append(circ_fill(108, 68, 5, a))
    p.append(circ(108, 68, 5, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 15 globe-leaf
def globe_leaf():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    # globo
    p.append(circ_fill(64, 64, 46, b))
    p.append(shadow_cap_circle(64, 64, 46, 84, bs))
    p.append(light_line(34, 38, 46, 30, bl, sw=8))
    p.append(circ(64, 64, 46, "none"))
    # continente no alto
    p.append(path_fill("M 38 46 Q 48 40 56 46 Q 52 56 42 54 Q 36 50 38 46 Z", g))
    # folha grande atravessando o globo
    p.append(path_fill("M 26 84 Q 30 40 78 28 Q 102 30 104 52 Q 100 88 60 96 Q 36 94 26 84 Z", g))
    p.append(path_fill("M 26 84 Q 60 92 100 60 Q 102 86 60 96 Q 36 94 26 84 Z", gs))
    p.append(path("M 26 84 Q 30 40 78 28 Q 102 30 104 52 Q 100 88 60 96 Q 36 94 26 84 Z", "none"))
    p.append(line(34, 78, 96, 40, gl, sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 16 water-save
def water_save():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    # torneira: cano vertical + bica curva
    p.append(rect_fill(50, 20, 18, 26, 6, NEUTRAL_MID))
    p.append(rect(50, 20, 18, 26, 6, "none"))
    p.append(double_path("M 59 28 L 86 28 Q 96 28 96 38 L 96 48", NEUTRAL_MID, w=12, ow=22))
    # alavanca no topo
    p.append(rect_fill(44, 12, 30, 9, 4, cs))
    p.append(rect(44, 12, 30, 9, 4, "none", sw=4))
    # folhinha no cano
    p.append(path_fill("M 50 34 Q 38 30 34 20 Q 46 20 50 28 Z", g))
    p.append(path("M 50 34 Q 38 30 34 20 Q 46 20 50 28 Z", "none", sw=4))
    # gota caindo da bica
    p.append(path(drop_d(96, 54, 9), c, sw=4))
    # bacia embaixo
    p.append(path_fill("M 34 96 L 94 96 L 88 114 L 40 114 Z", cl))
    p.append(path("M 34 96 L 94 96 L 88 114 L 40 114 Z", "none"))
    p.append(line(42, 102, 86, 102, cs, sw=4))
    p.append(sp(16, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 17 water-drop-save
def water_drop_save():
    c, cs, cl = FAM["ciano"]
    p = []
    d = drop_d(64, 12, 40)
    p.append(path_fill(d, c))
    # sombra: calota inferior da gota
    p.append(path_fill("M 24 76 A 40 40 0 0 0 104 76 Z", cs))
    p.append(light_line(40, 44, 52, 34, cl, sw=8))
    p.append(path(d, "none"))
    # check branco com contorno
    p.append(polyline("46,74 60,88 84,60", OUTLINE, 18))
    p.append(polyline("46,74 60,88 84,60", WHITE, 10))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 rain-barrel
def rain_barrel():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    p = []
    # gotas de chuva acima
    for (x, top) in ((36, 20), (64, 12), (92, 20)):
        p.append(path(drop_d(x, top, 7), c, sw=4))
    # barril
    p.append(rect_fill(24, 44, 80, 66, 10, b))
    p.append(rect_fill(24, 94, 80, 16, 10, bs))
    p.append(light_line(34, 56, 44, 50, bl, sw=8))
    p.append(rect(24, 44, 80, 66, 10, "none"))
    # aro superior + faixas
    p.append(ell(64, 44, 40, 10, bs, sw=4))
    p.append(line(24, 66, 104, 66, bs, sw=4))
    p.append(line(24, 88, 104, 88, bs, sw=4))
    # torneirinha
    p.append(rect_fill(56, 94, 18, 8, 4, NEUTRAL_MID))
    p.append(rect(56, 94, 18, 8, 4, "none", sw=4))
    p.append(circ_fill(76, 98, 4, OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 19 rain-collect
def rain_collect():
    c, cs, cl = FAM["ciano"]
    p = []
    # nuvem
    cloud = ("M 22 56 Q 14 56 14 46 Q 14 32 28 30 Q 32 16 48 16 "
             "Q 56 8 68 14 Q 84 10 90 24 Q 104 26 104 40 Q 104 56 90 56 Z")
    p.append(path_fill(cloud, WHITE))
    p.append(path_fill("M 26 50 Q 64 56 102 50 L 102 56 L 26 56 Z", NEUTRAL_MID))
    p.append(path(cloud, "none"))
    # gotas caindo
    for (x, top) in ((40, 72), (64, 80), (88, 72)):
        p.append(path(drop_d(x, top, 7), c, sw=4))
    # recipiente coletor
    p.append(path_fill("M 34 96 L 94 96 L 86 116 L 42 116 Z", cl))
    p.append(path("M 34 96 L 94 96 L 86 116 L 42 116 Z", "none"))
    p.append(line(30, 96, 98, 96, OUTLINE, sw=8))
    p.append(line(30, 96, 98, 96, c, sw=4))
    p.append(line(40, 104, 88, 104, cs, sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 20 led-bulb
def led_bulb():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # raios laterais
    p.append(double_line(12, 52, 20, 52, a, w=4, ow=8))
    p.append(double_line(108, 52, 116, 52, a, w=4, ow=8))
    # bulbo de vidro branco
    p.append(circ_fill(64, 52, 38, WHITE))
    p.append(shadow_cap_circle(64, 52, 38, 70, NEUTRAL_MID))
    p.append(light_line(38, 34, 50, 26, FAM["azul"][2], sw=8))
    p.append(circ(64, 52, 38, "none"))
    # 3 LEDs + fios
    for x in (44, 59, 74):
        p.append(rect_fill(x, 44, 10, 10, 3, a))
        p.append(rect(x, 44, 10, 10, 3, "none", sw=4))
    p.append(line(49, 54, 49, 82, OUTLINE, sw=4))
    p.append(line(64, 54, 64, 82, OUTLINE, sw=4))
    p.append(line(79, 54, 79, 82, OUTLINE, sw=4))
    # base
    p.append(rect_fill(52, 84, 24, 10, 5, NEUTRAL_MID))
    p.append(rect(52, 84, 24, 10, 5, "none", sw=4))
    p.append(rect_fill(50, 94, 28, 10, 4, NEUTRAL_DARK))
    p.append(rect(50, 94, 28, 10, 4, "none", sw=4))
    p.append(rect_fill(56, 104, 16, 8, 4, NEUTRAL_MID))
    p.append(rect(56, 104, 16, 8, 4, "none", sw=4))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 energy-star
def energy_star():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d, _pts = star5_path(64, 62, 50, 22)
    p.append(path_fill(d, a))
    p.append(path_fill("M 64 62 L 93 102 L 35 102 Z", a_s))
    p.append(light_line(36, 34, 48, 26, a_l, sw=8))
    p.append(path(d, "none"))
    # raio escuro no centro
    p.append(path_fill(bolt_pts(64, 62, 20), OUTLINE))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 22 thermostat
def thermostat():
    p = []
    # mostrador redondo
    p.append(circ_fill(64, 64, 48, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 64, 48, 86, NEUTRAL_MID))
    p.append(light_line(34, 38, 46, 30, WHITE, sw=8))
    p.append(circ(64, 64, 48, "none"))
    # marcas do dial
    for ang in (-150, -120, -90, -60, -30):
        t = math.radians(ang)
        x1 = round(64 + 40 * math.cos(t), 1)
        y1 = round(64 + 40 * math.sin(t), 1)
        x2 = round(64 + 32 * math.cos(t), 1)
        y2 = round(64 + 32 * math.sin(t), 1)
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    # agulha + centro
    p.append(double_line(64, 64, 84, 44, FAM["vermelho"][0], w=6, ow=12))
    p.append(circ_fill(64, 64, 8, OUTLINE))
    p.append(circ_fill(64, 64, 3, WHITE))
    # visorzinho embaixo
    p.append(rect_fill(50, 82, 28, 12, 4, FAM["ciano"][0]))
    p.append(rect(50, 82, 28, 12, 4, "none", sw=4))
    p.append(line(56, 88, 72, 88, WHITE, sw=4))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 thermostat-home
def thermostat_home():
    g, gs, gl = FAM["verde"]
    p = []
    house = "M 24 60 L 64 22 L 104 60 L 104 112 L 24 112 Z"
    p.append(path_fill(house, NEUTRAL_LIGHT))
    p.append(path_fill("M 24 94 L 104 94 L 104 112 L 24 112 Z", NEUTRAL_MID))
    p.append(light_line(34, 44, 46, 34, WHITE, sw=8))
    p.append(path(house, "none"))
    # faixa do telhado
    p.append(path_fill("M 24 60 L 64 22 L 104 60 L 96 66 L 64 34 L 32 66 Z", FAM["laranja"][0]))
    p.append(path("M 24 60 L 64 22 L 104 60 L 96 66 L 64 34 L 32 66 Z", "none", sw=4))
    # termômetro no centro
    p.append(rect_fill(58, 52, 12, 40, 6, WHITE))
    p.append(rect(58, 52, 12, 40, 6, "none", sw=4))
    p.append(rect_fill(61, 66, 6, 24, 3, FAM["vermelho"][0]))
    p.append(circ_fill(64, 98, 11, FAM["vermelho"][0]))
    p.append(circ(64, 98, 11, "none", sw=4))
    for y in (60, 70, 80):
        p.append(line(70, y, 76, y, OUTLINE, sw=4))
    # janelinhas laterais
    p.append(rect_fill(32, 76, 12, 12, 3, FAM["ciano"][2]))
    p.append(rect(32, 76, 12, 12, 3, "none", sw=4))
    p.append(rect_fill(84, 76, 12, 12, 3, FAM["ciano"][2]))
    p.append(rect(84, 76, 12, 12, 3, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 24 smart-meter
def smart_meter():
    p = []
    # caixa do medidor
    p.append(rect_fill(20, 20, 88, 92, 10, NEUTRAL_LIGHT))
    p.append(rect_fill(20, 94, 88, 18, 10, NEUTRAL_MID))
    p.append(light_line(30, 32, 42, 26, WHITE, sw=8))
    p.append(rect(20, 20, 88, 92, 10, "none"))
    # antena no canto
    p.append(line(92, 20, 100, 12, OUTLINE, sw=4))
    p.append(circ_fill(100, 12, 3, OUTLINE))
    # tela escura com raio + barras
    p.append(rect_fill(30, 32, 68, 26, 6, NEUTRAL_DARK))
    p.append(rect(30, 32, 68, 26, 6, "none", sw=4))
    p.append(path_fill(bolt_pts(46, 45, 9), FAM["amarelo"][0]))
    for (x, y, h) in ((62, 40, 12), (72, 36, 16), (82, 44, 8)):
        p.append(rect_fill(x, y, 6, h, 2, FAM["verde"][0]))
    # dial + botões
    p.append(circ_fill(64, 76, 14, WHITE))
    p.append(circ(64, 76, 14, "none", sw=4))
    p.append(line(64, 76, 74, 68, FAM["vermelho"][0], sw=4))
    p.append(rect_fill(34, 100, 14, 6, 3, FAM["ciano"][0]))
    p.append(rect(34, 100, 14, 6, 3, "none", sw=4))
    p.append(rect_fill(80, 100, 14, 6, 3, FAM["amarelo"][0]))
    p.append(rect(80, 100, 14, 6, 3, "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- 25 carbon-footprint
def carbon_footprint():
    g, gs, gl = FAM["verde"]
    p = []
    # fumacinha (nuvemzinha) à esquerda
    p.append(circ_fill(16, 26, 5, NEUTRAL_MID))
    p.append(circ(16, 26, 5, "none", sw=4))
    p.append(circ_fill(25, 21, 6, NEUTRAL_MID))
    p.append(circ(25, 21, 6, "none", sw=4))
    p.append(circ_fill(32, 27, 5, NEUTRAL_MID))
    p.append(circ(32, 27, 5, "none", sw=4))
    # dedos do pé
    for (x, y) in ((44, 26), (58, 20), (72, 20), (86, 26)):
        p.append(circ_fill(x, y, 7, NEUTRAL_DARK))
        p.append(circ(x, y, 7, "none", sw=4))
    # sola (bola larga em cima, calcanhar estreito)
    sole = ("M 58 36 Q 84 36 86 58 Q 88 76 78 86 Q 74 96 72 104 "
            "Q 68 112 60 110 Q 52 106 54 96 Q 48 88 44 78 Q 38 60 44 46 Q 48 36 58 36 Z")
    p.append(path_fill(sole, NEUTRAL_DARK))
    p.append(path_fill("M 48 84 Q 62 92 78 84 Q 76 98 70 106 Q 64 111 58 108 Q 50 100 48 84 Z",
                       NEUTRAL_MID))
    p.append(light_line(48, 48, 58, 42, NEUTRAL_LIGHT, sw=8))
    p.append(path(sole, "none"))
    # folhinha no calcanhar
    p.append(path_fill("M 62 86 Q 76 90 74 104 Q 60 104 58 92 Z", g))
    p.append(path("M 62 86 Q 76 90 74 104 Q 60 104 58 92 Z", "none", sw=4))
    p.append(sp(112, 16, 6))
    return "".join(p)

ICONS = [
    ("radiation", radiation), ("recycling", recycling), ("recycle-bin", recycle_bin),
    ("recycle-symbol", recycle_symbol), ("compost", compost), ("compost-bin", compost_bin),
    ("leaf-energy", leaf_energy), ("eco", eco), ("eco-house", eco_house),
    ("eco-car", eco_car), ("eco-bulb", eco_bulb), ("sprout", sprout),
    ("sprout-hand", sprout_hand), ("earth-day", earth_day), ("globe-leaf", globe_leaf),
    ("water-save", water_save), ("water-drop-save", water_drop_save),
    ("rain-barrel", rain_barrel), ("rain-collect", rain_collect),
    ("led-bulb", led_bulb), ("energy-star", energy_star), ("thermostat", thermostat),
    ("thermostat-home", thermostat_home), ("smart-meter", smart_meter),
    ("carbon-footprint", carbon_footprint),
]

if __name__ == "__main__":
    assert len(ICONS) == 25, len(ICONS)
    written = []
    for name, fn in ICONS:
        written.append(save(name, fn()))
    print("gravados:", len(written))
    print("arquivos:", ", ".join(written))
