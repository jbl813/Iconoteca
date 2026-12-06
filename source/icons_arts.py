#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de ARTES E ARTESANATO (Expansao 2, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada funcao retorna o inner SVG; save() grava source/svg/<nome>.svg.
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

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def rect_shadow(x, y, w, h, rx, color):
    """Faixa de sombra na metade inferior de um retangulo arredondado."""
    return path_fill(
        f"M {x} {y+h*0.55} H {x+w} V {y+h-rx} A {rx} {rx} 0 0 1 {x+w-rx} {y+h} "
        f"H {x+rx} A {rx} {rx} 0 0 1 {x} {y+h-rx} Z", color)

def panel(x, y, w, h, rx, base, sh, li):
    """Retangulo: base, sombra inferior, luz, contorno."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_shadow(x, y, w, h, rx, sh),
            light_line(round(x + w * 0.18), round(y + h * 0.24),
                       round(x + w * 0.40), round(y + h * 0.12), li, sw=8),
            rect(x, y, w, h, rx, "none")]

def plate(cx, cy, rx, ry, base, sh, li):
    """Elipse: base, sombra inferior, luz, contorno."""
    return [path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", base),
            path_fill(f"M {cx-rx*0.72} {cy+ry*0.45} A {rx*0.72} {ry*0.32} 0 0 0 {cx+rx*0.72} {cy+ry*0.45} Z", sh),
            light_line(round(cx - rx * 0.55), round(cy - ry * 0.45),
                       round(cx - rx * 0.2), round(cy - ry * 0.7), li, sw=8),
            path(f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} A {rx} {ry} 0 1 0 {cx-rx} {cy} Z", "none")]

def ball(cx, cy, r, base, sh, li):
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, sh),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), li, sw=8),
            circ(cx, cy, r, "none")]

# ---------------------------------------------------------------- 1 canvas
def canvas():
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(20, 24, 88, 76, 6, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # pincelada azul + sol amarelo (pintura na tela)
    p.append(double_path("M 32 82 Q 52 58 78 66", b, w=10, ow=20))
    p.append(circ_fill(86, 40, 8, FAM["amarelo"][0]))
    p.append(circ(86, 40, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 canvas-frame
def canvas_frame():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(16, 20, 96, 88, 8, o, os_, ol)
    p += panel(28, 32, 72, 64, 4, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # paisagem na tela: sol + colina
    p.append(circ_fill(48, 48, 7, FAM["amarelo"][0]))
    p.append(circ(48, 48, 7, "none", sw=4))
    p.append(path_fill("M 28 84 Q 52 62 76 80 Q 88 88 100 84 L 100 96 L 28 96 Z", b))
    p.append(path("M 28 84 Q 52 62 76 80 Q 88 88 100 84", "none", sw=4, stroke=OUTLINE))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 easel
def easel():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # pernas do cavalete
    p.append(double_line(46, 70, 30, 116, os_, w=10, ow=20))
    p.append(double_line(82, 70, 98, 116, os_, w=10, ow=20))
    p.append(double_line(64, 70, 64, 116, os_, w=10, ow=20))
    # tabua com pintura
    p += panel(34, 14, 60, 54, 6, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(double_path("M 42 52 Q 56 38 72 46", b, w=8, ow=16))
    p.append(circ_fill(80, 30, 6, FAM["amarelo"][0]))
    p.append(circ(80, 30, 6, "none", sw=4))
    # bandeja
    p.append(rect_fill(30, 66, 68, 10, 5, o))
    p.append(rect(30, 66, 68, 10, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 paint-tube
def paint_tube():
    v, vs, vl = FAM["vermelho"]
    p = []
    # tampa
    p.append(rect_fill(12, 54, 14, 20, 5, vs))
    p.append(rect(12, 54, 14, 20, 5, "none", sw=4))
    # corpo
    p += panel(26, 46, 58, 36, 10, v, vs, vl)
    # rotulo branco
    p.append(rect_fill(38, 56, 26, 16, 4, WHITE))
    p.append(rect(38, 56, 26, 16, 4, "none", sw=4))
    # ponta amassada + gota de tinta
    p.append(polygon("84,46 106,52 106,76 84,82", vs))
    p.append(circ_fill(110, 64, 6, v))
    p.append(circ(110, 64, 6, "none", sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 paint-palette
def paint_palette():
    p = []
    p += plate(64, 68, 46, 36, FAM["laranja"][2], FAM["laranja"][1], FAM["laranja"][0])
    # buraco do polegar
    p.append(circ_fill(90, 80, 9, WHITE))
    p.append(circ(90, 80, 9, "none", sw=4))
    # bolhas de tinta
    for (x, y, c) in [(36, 52, FAM["azul"][0]), (56, 44, FAM["vermelho"][0]),
                      (76, 46, FAM["amarelo"][0]), (88, 62, FAM["verde"][0]),
                      (40, 78, FAM["rosa"][0])]:
        p.append(circ_fill(x, y, 8, c))
        p.append(circ(x, y, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 watercolor
def watercolor():
    p = []
    p += panel(18, 38, 92, 54, 10, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # tres pastilhas de aquarela
    for (x, c) in [(26, FAM["azul"][0]), (52, FAM["rosa"][0]), (78, FAM["amarelo"][0])]:
        p.append(rect_fill(x, 48, 24, 20, 5, c))
        p.append(rect(x, 48, 24, 20, 5, "none", sw=4))
    # aguada azul ondulada
    p.append(double_path("M 28 80 Q 42 72 56 80 Q 70 88 84 80", FAM["azul"][0], w=7, ow=15))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 watercolor-brush
def watercolor_brush():
    b, bs, bl = FAM["ciano"]
    p = []
    # cabo
    p.append(double_line(24, 104, 64, 64, FAM["laranja"][0], w=12, ow=22))
    # virola
    p.append(polygon("60,68 72,56 82,66 70,78", NEUTRAL_MID))
    # cerda molhada + gota
    p.append(path_fill("M 70,58 Q 92,42 104,20 Q 92,34 80,50 Q 70,58 70,58 Z", b))
    p.append(path("M 70,58 Q 92,42 104,20 Q 92,34 80,50 Q 70,58 70,58 Z", "none", sw=4))
    p.append(circ_fill(106, 18, 5, bl))
    p.append(circ(106, 18, 5, "none", sw=4))
    p.append(sp(16, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 oil-paint
def oil_paint():
    g, gs, gl = FAM["verde"]
    p = []
    # tubo vertical (ponta amassada em cima)
    p.append(polygon("44,20 84,20 78,30 50,30", gs))
    p += panel(44, 28, 40, 56, 10, g, gs, gl)
    # rotulo branco
    p.append(rect_fill(50, 46, 28, 16, 4, WHITE))
    p.append(rect(50, 46, 28, 16, 4, "none", sw=4))
    # tampa embaixo
    p.append(rect_fill(50, 84, 28, 20, 6, gs))
    p.append(rect(50, 84, 28, 20, 6, "none", sw=4))
    # redemoinho de tinta
    p.append(circ_fill(96, 96, 11, FAM["amarelo"][0]))
    p.append(circ(96, 96, 11, "none", sw=4))
    p.append(path("M 88 96 A 8 8 0 1 1 100 92", "none", sw=4, stroke=gs))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 spray-paint
def spray_paint():
    r, rs, rl = FAM["roxo"]
    p = []
    # lata
    p += panel(30, 42, 44, 66, 10, r, rs, rl)
    p.append(rect_fill(36, 62, 32, 18, 4, WHITE))
    p.append(rect(36, 62, 32, 18, 4, "none", sw=4))
    # bico + valvula
    p.append(rect_fill(44, 28, 16, 14, 4, rs))
    p.append(rect(44, 28, 16, 14, 4, "none", sw=4))
    p.append(rect_fill(48, 20, 8, 10, 3, OUTLINE))
    # jato de tinta para a direita
    for (x, y, rr) in [(86, 30, 5), (98, 22, 6), (110, 32, 5), (92, 44, 4), (104, 48, 4)]:
        p.append(circ_fill(x, y, rr, FAM["ciano"][0]))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 spray-can
def spray_can():
    b, bs, bl = FAM["azul"]
    p = []
    # tampa + bico
    p.append(rect_fill(46, 16, 36, 20, 6, bs))
    p.append(rect(46, 16, 36, 20, 6, "none", sw=4))
    p.append(rect_fill(58, 10, 12, 8, 3, OUTLINE))
    # corpo
    p += panel(36, 36, 56, 74, 12, b, bs, bl)
    # rotulo
    p.append(rect_fill(42, 62, 44, 22, 5, WHITE))
    p.append(rect(42, 62, 44, 22, 5, "none", sw=4))
    p.append(circ_fill(64, 73, 6, FAM["amarelo"][0]))
    p.append(circ(64, 73, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 pencil-sketch
def pencil_sketch():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # rabisco (montanhas) atras
    p.append(polyline("18,62 34,46 50,62 66,46 82,62", OUTLINE, 4))
    # lapis diagonal
    p.append(double_line(22, 106, 82, 46, a, w=14, ow=24))
    p.append(line(60, 68, 68, 60, OUTLINE))
    # ponta de madeira + grafite
    p.append(polygon("82,46 108,20 100,52", a_l))
    p.append(polygon("98,30 108,20 104,38", OUTLINE, sw=4))
    p.append(sp(112, 90, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 charcoal
def charcoal():
    p = []
    # mancha esfumada escura (com contorno, para ler sobre branco)
    p.append(path_fill("M 18 44 Q 46 28 74 40 Q 78 52 60 58 Q 34 62 18 44 Z", NEUTRAL_DARK))
    p.append(path("M 18 44 Q 46 28 74 40 Q 78 52 60 58 Q 34 62 18 44 Z", "none", sw=4))
    p.append(path_fill("M 78 82 Q 100 72 114 80 Q 100 92 78 82 Z", NEUTRAL_MID))
    p.append(path("M 78 82 Q 100 72 114 80 Q 100 92 78 82 Z", "none", sw=4))
    # bastao de carvao diagonal, ponta quebrada
    p.append(double_line(32, 102, 94, 40, NEUTRAL_DARK, w=16, ow=26))
    p.append(polygon("94,40 108,26 102,44", NEUTRAL_DARK, sw=4))
    # pedaco quebrado
    p.append(rect_fill(80, 92, 24, 12, 6, NEUTRAL_DARK))
    p.append(rect(80, 92, 24, 12, 6, "none", sw=4))
    p.append(sp(16, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 charcoal-pencil
def charcoal_pencil():
    p = []
    # lapis de carvao grosso, diagonal
    p.append(double_line(26, 104, 78, 52, NEUTRAL_DARK, w=18, ow=28))
    # borracha na ponta de tras
    p.append(circ_fill(20, 110, 7, FAM["rosa"][0]))
    p.append(circ(20, 110, 7, "none", sw=4))
    # ponta de madeira + mina
    p.append(polygon("78,52 106,24 98,56", NEUTRAL_LIGHT))
    p.append(polygon("96,34 106,24 102,42", OUTLINE, sw=4))
    # traco grosso de teste
    p.append(line(24, 52, 52, 52, NEUTRAL_DARK, sw=8))
    p.append(sp(112, 88, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 crayon
def crayon():
    v, vs, vl = FAM["vermelho"]
    p = []
    # giz de cera diagonal
    p.append(double_line(24, 104, 78, 50, v, w=16, ow=26))
    # faixa do rotulo
    p.append(line(48, 88, 60, 76, WHITE, sw=6))
    p.append(line(56, 96, 68, 84, WHITE, sw=6))
    # ponta
    p.append(polygon("78,50 106,22 98,54", vl))
    p.append(polygon("96,32 106,22 102,40", vs, sw=4))
    # rabisco
    p.append(line(20, 44, 48, 44, v, sw=6))
    p.append(sp(112, 88, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 crayon-box
def crayon_box():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # gizes saindo da caixa
    for (x, c, tip) in [(32, FAM["azul"][0], FAM["azul"][1]),
                        (52, FAM["vermelho"][0], FAM["vermelho"][1]),
                        (72, FAM["verde"][0], FAM["verde"][1]),
                        (92, FAM["rosa"][0], FAM["rosa"][1])]:
        p.append(rect_fill(x, 34, 12, 26, 4, c))
        p.append(rect(x, 34, 12, 26, 4, "none", sw=4))
        p.append(polygon(f"{x},34 {x+6},20 {x+12},34", tip, sw=4))
    # caixa
    p += panel(22, 54, 84, 54, 8, a, a_s, a_l)
    p.append(line(34, 80, 94, 80, OUTLINE))
    p.append(circ_fill(64, 94, 5, FAM["roxo"][0]))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 16 marker
def marker():
    b, bs, bl = FAM["azul"]
    p = []
    # marcador diagonal sem tampa
    p.append(double_line(24, 104, 82, 46, b, w=18, ow=28))
    # anel da tampa
    p.append(line(58, 76, 70, 64, WHITE, sw=6))
    # ponta de feltro (chanfrada)
    p.append(polygon("82,46 108,20 102,50", bs))
    p.append(polygon("98,30 108,20 104,38", OUTLINE, sw=4))
    # traco de teste
    p.append(line(20, 52, 52, 52, b, sw=10))
    p.append(sp(112, 88, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 marker-pen
def marker_pen():
    g, gs, gl = FAM["verde"]
    p = []
    # tampa com clipe
    p.append(rect_fill(12, 52, 20, 24, 8, gs))
    p.append(rect(12, 52, 20, 24, 8, "none", sw=4))
    p.append(line(20, 52, 20, 74, OUTLINE))
    # corpo
    p += panel(30, 54, 62, 20, 10, g, gs, gl)
    # ponta
    p.append(polygon("92,54 112,60 112,68 92,74", gs))
    p.append(line(92, 54, 112, 60, OUTLINE, sw=4))
    p.append(line(92, 74, 112, 68, OUTLINE, sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 calligraphy
def calligraphy():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # pena caligrafica (nib) grande
    p.append(path_fill("M 64 14 Q 90 42 90 70 Q 90 98 64 108 Q 38 98 38 70 Q 38 42 64 14 Z", a))
    p.append(path("M 64 14 Q 90 42 90 70 Q 90 98 64 108 Q 38 98 38 70 Q 38 42 64 14 Z", "none"))
    # sombra + luz do nib
    p.append(path_fill("M 44 84 Q 64 96 84 84 Q 82 100 64 106 Q 46 100 44 84 Z", a_s))
    p.append(light_line(48, 40, 58, 28, a_l, sw=8))
    # fenda + furo
    p.append(line(64, 44, 64, 96, OUTLINE))
    p.append(circ_fill(64, 36, 5, OUTLINE))
    # floreio
    p.append(double_path("M 18 112 Q 44 98 64 108 Q 84 118 110 104", b, w=6, ow=14))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 calligraphy-pen
def calligraphy_pen():
    r, rs, rl = FAM["roxo"]
    p = []
    # cabo
    p.append(double_line(26, 104, 72, 58, r, w=12, ow=22))
    # pena (nib) dourada
    p.append(polygon("72,58 104,26 98,62", FAM["amarelo"][0]))
    p.append(line(84, 46, 98, 32, OUTLINE))
    p.append(circ_fill(88, 42, 3, OUTLINE))
    # floreio de tinta
    p.append(double_path("M 22 62 Q 44 48 62 60 Q 76 70 96 58", FAM["azul"][0], w=6, ow=14))
    p.append(sp(112, 88, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 ink
def ink():
    b, bs, bl = FAM["azul"]
    p = []
    # gota grande
    p.append(path_fill("M 64 14 Q 98 52 98 78 A 34 34 0 1 1 30 78 Q 30 52 64 14 Z", b))
    p.append(path("M 64 14 Q 98 52 98 78 A 34 34 0 1 1 30 78 Q 30 52 64 14 Z", "none"))
    p.append(path_fill("M 40 84 A 34 34 0 0 0 88 84 Q 64 104 40 84 Z", bs))
    p.append(light_line(46, 52, 56, 40, bl, sw=8))
    # respingos
    p.append(circ_fill(24, 100, 6, b))
    p.append(circ(24, 100, 6, "none", sw=4))
    p.append(circ_fill(104, 96, 5, b))
    p.append(circ(104, 96, 5, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 ink-bottle
def ink_bottle():
    b, bs, bl = FAM["azul"]
    p = []
    # tampa
    p.append(rect_fill(50, 18, 28, 16, 6, bs))
    p.append(rect(50, 18, 28, 16, 6, "none", sw=4))
    # gargalo
    p.append(rect_fill(54, 34, 20, 14, 4, b))
    p.append(rect(54, 34, 20, 14, 4, "none", sw=4))
    # corpo
    p += panel(40, 48, 48, 60, 10, b, bs, bl)
    # rotulo com gota
    p.append(rect_fill(48, 66, 32, 26, 5, WHITE))
    p.append(rect(48, 66, 32, 26, 5, "none", sw=4))
    p.append(path_fill("M 64 72 Q 70 78 70 82 A 6 6 0 1 1 58 82 Q 58 78 64 72 Z", bs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 ink-pen
def ink_pen():
    b, bs, bl = FAM["azul"]
    p = []
    # corpo da caneta-tinteiro
    p.append(double_line(22, 106, 80, 48, b, w=14, ow=24))
    # anel dourado
    p.append(line(62, 72, 70, 64, FAM["amarelo"][0], sw=6))
    # pena dourada
    p.append(polygon("80,48 110,18 102,52", FAM["amarelo"][0]))
    p.append(line(92, 36, 104, 24, OUTLINE))
    p.append(circ_fill(94, 34, 3, OUTLINE))
    # gota de tinta na ponta
    p.append(circ_fill(112, 16, 4, bs))
    p.append(sp(14, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 quill
def quill():
    p = []
    # pena (pluma) branca
    p.append(path_fill("M 38 110 Q 26 58 52 22 Q 90 34 86 78 Q 82 102 64 112 Q 50 116 38 110 Z", WHITE))
    p.append(path("M 38 110 Q 26 58 52 22 Q 90 34 86 78 Q 82 102 64 112 Q 50 116 38 110 Z", "none"))
    # sombra cinza na base
    p.append(path_fill("M 40 96 Q 56 106 70 104 Q 62 112 50 112 Q 42 108 40 96 Z", NEUTRAL_MID))
    p.append(light_line(44, 52, 54, 38, NEUTRAL_LIGHT, sw=8))
    # haste central + barbas
    p.append(line(58, 110, 82, 26, OUTLINE))
    p.append(line(52, 72, 38, 62, OUTLINE))
    p.append(line(56, 88, 42, 80, OUTLINE))
    p.append(line(70, 58, 82, 50, OUTLINE))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 quill-pen
def quill_pen():
    b, bs, bl = FAM["azul"]
    p = []
    # pluma maior, com metade sombreada e barbas
    p.append(path_fill("M 18 66 Q 12 22 46 10 Q 78 18 74 50 Q 70 72 52 78 Q 30 80 18 66 Z", WHITE))
    p.append(path("M 18 66 Q 12 22 46 10 Q 78 18 74 50 Q 70 72 52 78 Q 30 80 18 66 Z", "none"))
    p.append(path_fill("M 24 60 Q 34 70 52 72 Q 40 78 28 72 Q 20 66 24 60 Z", NEUTRAL_MID))
    p.append(light_line(30, 40, 42, 26, NEUTRAL_LIGHT, sw=8))
    # haste central mergulhando no tinteiro
    p.append(line(52, 76, 76, 16, OUTLINE))
    p.append(line(46, 44, 32, 34, OUTLINE))
    p.append(line(50, 58, 36, 50, OUTLINE))
    p.append(line(60, 34, 72, 26, OUTLINE))
    p.append(double_line(52, 76, 84, 74, OUTLINE, w=5, ow=13))
    # tinteiro
    p += panel(72, 76, 38, 32, 8, b, bs, bl)
    p.append(rect_fill(78, 68, 26, 10, 4, bs))
    p.append(rect(78, 68, 26, 10, 4, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 scissors-craft
def scissors_craft():
    r, rs, rl = FAM["rosa"]
    p = []
    # laminas prateadas
    p.append(double_line(64, 62, 106, 20, NEUTRAL_MID, w=8, ow=16))
    p.append(double_line(64, 62, 104, 52, NEUTRAL_MID, w=8, ow=16))
    # cabos ate os aneis
    p.append(double_line(64, 62, 36, 90, r, w=8, ow=16))
    p.append(double_line(64, 62, 48, 102, r, w=8, ow=16))
    # aneis dos dedos
    p.append(circ_fill(28, 94, 11, r))
    p.append(circ(28, 94, 11, "none"))
    p.append(circ_fill(28, 94, 5, WHITE))
    p.append(circ(28, 94, 5, "none", sw=4))
    p.append(circ_fill(50, 108, 11, r))
    p.append(circ(50, 108, 11, "none"))
    p.append(circ_fill(50, 108, 5, WHITE))
    p.append(circ(50, 108, 5, "none", sw=4))
    # parafuso central + detalhe decorativo
    p.append(circ_fill(64, 62, 5, OUTLINE))
    p.append(circ_fill(96, 30, 4, FAM["amarelo"][0]))
    p.append(sp(112, 88, 7))
    return "".join(p)

# ---------------------------------------------------------------- 26 glue
def glue():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    # bico
    p.append(polygon("54,44 74,44 70,20 58,20", o))
    # gota na ponta do bico
    p.append(circ_fill(64, 14, 5, WHITE))
    p.append(circ(64, 14, 5, "none", sw=4))
    # corpo
    p += panel(42, 44, 44, 64, 12, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # rotulo azul
    p.append(rect_fill(48, 62, 32, 24, 5, b))
    p.append(rect(48, 62, 32, 24, 5, "none", sw=4))
    p.append(line(54, 74, 74, 74, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 glue-stick
def glue_stick():
    b, bs, bl = FAM["azul"]
    p = []
    # bastao de cola branco (exposto)
    p.append(rect_fill(52, 12, 24, 18, 8, WHITE))
    p.append(rect(52, 12, 24, 18, 8, "none", sw=4))
    # corpo
    p += panel(46, 28, 36, 64, 10, b, bs, bl)
    # faixa do rotulo
    p.append(rect_fill(52, 52, 24, 16, 4, WHITE))
    p.append(rect(52, 52, 24, 16, 4, "none", sw=4))
    # base giratoria
    p.append(rect_fill(46, 92, 36, 16, 6, bs))
    p.append(rect(46, 92, 36, 16, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 tape
def tape():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # rolo: anel amarelo com miolo branco
    p += ball(56, 64, 40, a_l, a_s, a)
    p.append(circ_fill(56, 64, 16, WHITE))
    p.append(circ(56, 64, 16, "none", sw=4))
    # fita desenrolada para a direita
    p.append(polygon("90,52 116,52 116,66 90,66", a))
    p.append(line(90, 52, 116, 52, OUTLINE, sw=4))
    p.append(line(90, 66, 116, 66, OUTLINE, sw=4))
    # borda serrilhada
    p.append(polygon("116,52 122,59 116,66", a_s, sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 29 tape-roll
def tape_roll():
    c, cs, cl = FAM["ciano"]
    p = []
    # corpo do rolo em pe
    p += panel(32, 42, 64, 56, 8, c, cs, cl)
    # topo: elipse com miolo
    p.append(path_fill(f"M 32 42 A 32 10 0 1 0 96 42 A 32 10 0 1 0 32 42 Z", WHITE))
    p.append(path(f"M 32 42 A 32 10 0 1 0 96 42 A 32 10 0 1 0 32 42 Z", "none", sw=4))
    p.append(path_fill(f"M 52 42 A 12 5 0 1 0 76 42 A 12 5 0 1 0 52 42 Z", NEUTRAL_MID))
    # ponta da fita pendurada
    p.append(polygon("84,98 96,98 96,114 88,110 84,114", cl, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 paper
def paper():
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(30, 16, 68, 96, 6, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # canto dobrado
    p.append(polygon("98,16 98,40 74,16", NEUTRAL_MID))
    p.append(line(98, 40, 74, 16, OUTLINE, sw=4))
    # linhas de texto
    for y in (56, 72, 88):
        p.append(line(42, y, 86, y, b, sw=4))
    p.append(sp(14, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 31 paper-sheet
def paper_sheet():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(26, 20, 76, 88, 6, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # margem vermelha + linhas pautadas
    p.append(line(40, 32, 40, 96, v, sw=4))
    for y in (48, 62, 76, 90):
        p.append(line(48, y, 92, y, b, sw=4))
    # solzinho desenhado no topo
    p.append(circ_fill(86, 34, 6, FAM["amarelo"][0]))
    p.append(circ(86, 34, 6, "none", sw=4))
    p.append(sp(14, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 32 paper-fold
def paper_fold():
    p = []
    # losango dobrado (vinco nas diagonais)
    p.append(polygon("64,12 106,64 64,116 22,64", WHITE))
    p.append(path_fill("M 64 12 L 106 64 L 64 116 L 64 12 Z", NEUTRAL_LIGHT))
    p.append(line(64, 12, 64, 116, OUTLINE))
    p.append(line(22, 64, 106, 64, OUTLINE))
    p.append(line(64, 12, 106, 64, OUTLINE, sw=4))
    p.append(line(64, 116, 22, 64, OUTLINE, sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 origami
def origami():
    r, rs, rl = FAM["roxo"]
    p = []
    # passaro de origami estilizado (duas asas)
    p.append(polygon("28,92 64,18 100,92 64,76", r))
    p.append(polygon("64,18 100,92 64,76", rl, sw=4))
    p.append(polygon("28,92 64,76 64,18", rs, sw=4))
    p.append(line(64, 18, 64, 76, OUTLINE))
    p.append(line(28, 92, 64, 76, OUTLINE, sw=4))
    p.append(line(100, 92, 64, 76, OUTLINE, sw=4))
    # cabeca dobrada
    p.append(polygon("64,18 74,34 60,32", FAM["rosa"][0], sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 34 origami-crane
def origami_crane():
    r, rs, rl = FAM["roxo"]
    p = []
    # corpo maior
    p.append(polygon("32,88 94,88 80,60 46,60", r))
    # asa levantada (tom claro, bem distinta do corpo)
    p.append(polygon("46,60 80,60 60,28", rl))
    # pescoco + cabeca
    p.append(polygon("86,64 104,30 110,38 94,70", r))
    p.append(polygon("104,30 114,34 106,44", FAM["amarelo"][0], sw=4))
    # cauda longa
    p.append(polygon("32,88 12,58 26,90", rs, sw=4))
    # pernas finas
    p.append(line(52, 88, 52, 110, OUTLINE, sw=5))
    p.append(line(74, 88, 74, 110, OUTLINE, sw=5))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 35 paper-cut
def paper_cut():
    v, vs, vl = FAM["vermelho"]
    p = []
    # folha com linha de corte tracejada
    p += panel(24, 20, 72, 80, 6, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(30, 74, 90, 34, OUTLINE, sw=4, dash="8 6"))
    # pedaco cortado caindo
    p.append(polygon("30,100 52,100 44,116 24,114", FAM["rosa"][0], sw=4))
    # tesourinha no topo da linha
    p.append(circ_fill(88, 26, 7, v))
    p.append(circ(88, 26, 7, "none", sw=4))
    p.append(circ_fill(88, 26, 3, WHITE))
    p.append(line(84, 30, 74, 40, OUTLINE, sw=5))
    p.append(line(92, 30, 100, 40, OUTLINE, sw=5))
    p.append(sp(14, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 clay
def clay():
    o, os_, ol = FAM["laranja"]
    p = []
    # torrao de argila
    p.append(path_fill("M 26 94 Q 20 58 52 46 Q 64 38 80 46 Q 106 54 102 84 Q 98 106 64 106 Q 34 106 26 94 Z", o))
    p.append(path("M 26 94 Q 20 58 52 46 Q 64 38 80 46 Q 106 54 102 84 Q 98 106 64 106 Q 34 106 26 94 Z", "none"))
    p.append(path_fill("M 30 92 Q 44 104 64 104 Q 92 104 98 88 Q 84 100 64 100 Q 44 100 30 92 Z", os_))
    p.append(light_line(38, 62, 52, 50, ol, sw=8))
    # rachadura
    p.append(path("M 58 52 L 66 66 L 58 78 L 70 88", "none", sw=4, stroke=os_))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 clay-pot
def clay_pot():
    o, os_, ol = FAM["laranja"]
    p = []
    # boca do pote
    p.append(rect_fill(36, 30, 56, 14, 7, os_))
    p.append(rect(36, 30, 56, 14, 7, "none", sw=4))
    p.append(rect_fill(44, 33, 40, 7, 3, OUTLINE))
    # corpo
    p.append(path_fill("M 40 44 L 88 44 Q 98 72 86 96 Q 78 110 64 110 Q 50 110 42 96 Q 30 72 40 44 Z", o))
    p.append(path("M 40 44 L 88 44 Q 98 72 86 96 Q 78 110 64 110 Q 50 110 42 96 Q 30 72 40 44 Z", "none"))
    p.append(path_fill("M 42 88 Q 52 102 64 102 Q 84 102 88 84 Q 78 98 64 98 Q 50 98 42 88 Z", os_))
    p.append(light_line(46, 56, 54, 48, ol, sw=8))
    # faixa decorativa
    p.append(line(42, 62, 86, 62, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 pottery
def pottery():
    c, cs, cl = FAM["ciano"]
    p = []
    # vaso de ceramica
    p.append(path_fill("M 54 14 L 74 14 L 78 32 Q 98 48 94 74 Q 90 102 64 108 Q 38 102 34 74 Q 30 48 50 32 Z", c))
    p.append(path("M 54 14 L 74 14 L 78 32 Q 98 48 94 74 Q 90 102 64 108 Q 38 102 34 74 Q 30 48 50 32 Z", "none"))
    p.append(path_fill("M 40 88 Q 48 102 64 104 Q 88 102 90 82 Q 80 98 64 98 Q 48 98 40 88 Z", cs))
    p.append(light_line(46, 46, 54, 36, cl, sw=8))
    # faixa decorativa com losangos
    p.append(line(40, 58, 88, 58, OUTLINE))
    p.append(line(40, 72, 88, 72, OUTLINE))
    p.append(polygon("64,60 70,65 64,70 58,65", FAM["amarelo"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 pottery-wheel
def pottery_wheel():
    c, cs, cl = FAM["ciano"]
    p = []
    # pote sobre o torno
    p.append(path_fill("M 50 34 L 78 34 Q 84 50 78 62 Q 74 70 64 70 Q 54 70 50 62 Q 44 50 50 34 Z", c))
    p.append(path("M 50 34 L 78 34 Q 84 50 78 62 Q 74 70 64 70 Q 54 70 50 62 Q 44 50 50 34 Z", "none", sw=4))
    p.append(rect_fill(46, 28, 36, 8, 4, cs))
    p.append(rect(46, 28, 36, 8, 4, "none", sw=4))
    # disco do torno
    p.append(path_fill(f"M 20 78 A 44 12 0 1 0 108 78 A 44 12 0 1 0 20 78 Z", NEUTRAL_DARK))
    p.append(path(f"M 20 78 A 44 12 0 1 0 108 78 A 44 12 0 1 0 20 78 Z", "none", sw=4))
    p.append(path_fill(f"M 44 78 A 20 6 0 1 0 84 78 A 20 6 0 1 0 44 78 Z", NEUTRAL_MID))
    # pe do torno
    p.append(rect_fill(56, 90, 16, 20, 4, NEUTRAL_DARK))
    p.append(rect(56, 90, 16, 20, 4, "none", sw=4))
    # respingos de argila
    p.append(circ_fill(26, 56, 4, c))
    p.append(circ_fill(104, 60, 4, c))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 40 sculpture
def sculpture():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = []
    # pedestal
    p.append(rect_fill(28, 94, 72, 16, 4, NEUTRAL_MID))
    p.append(rect(28, 94, 72, 16, 4, "none", sw=4))
    # base verde + coluna roxa inclinada + esfera amarela deslocada
    p.append(rect_fill(46, 78, 34, 16, 4, g))
    p.append(rect(46, 78, 34, 16, 4, "none", sw=4))
    p.append(polygon("54,78 72,78 80,46 62,46", FAM["roxo"][0]))
    p += ball(78, 32, 14, a, a_s, a_l)
    # bolinha ciano de contrapeso
    p.append(circ_fill(42, 66, 8, FAM["ciano"][0]))
    p.append(circ(42, 66, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 statue
def statue():
    p = []
    # cabeca
    p += ball(64, 32, 12, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    # tunica
    p.append(path_fill("M 52 46 Q 64 40 76 46 L 86 92 L 42 92 Z", NEUTRAL_LIGHT))
    p.append(path("M 52 46 Q 64 40 76 46 L 86 92 L 42 92 Z", "none"))
    p.append(path_fill("M 44 88 L 84 88 L 86 92 L 42 92 Z", NEUTRAL_MID))
    # braco levantado
    p.append(double_line(74, 52, 92, 34, NEUTRAL_LIGHT, w=9, ow=17))
    p.append(circ_fill(94, 32, 5, NEUTRAL_LIGHT))
    p.append(circ(94, 32, 5, "none", sw=4))
    # pedestal
    p.append(rect_fill(34, 92, 60, 16, 4, NEUTRAL_MID))
    p.append(rect(34, 92, 60, 16, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 bust
def bust():
    p = []
    # cabeca
    p += ball(64, 36, 15, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    # ombros
    p.append(path_fill("M 32 92 Q 34 60 64 56 Q 94 60 96 92 Z", NEUTRAL_LIGHT))
    p.append(path("M 32 92 Q 34 60 64 56 Q 94 60 96 92 Z", "none"))
    p.append(path_fill("M 34 84 Q 64 74 94 84 L 96 92 L 32 92 Z", NEUTRAL_MID))
    # pedestal
    p.append(rect_fill(30, 92, 68, 16, 4, NEUTRAL_MID))
    p.append(rect(30, 92, 68, 16, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 mosaic
def mosaic():
    cols = [FAM["azul"][0], FAM["vermelho"][0], FAM["amarelo"][0],
            FAM["verde"][0], FAM["roxo"][0], FAM["rosa"][0],
            FAM["ciano"][0], FAM["laranja"][0], NEUTRAL_MID]
    p = []
    p += panel(22, 22, 84, 84, 8, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    # grade 3x3 de azulejos
    for i, c in enumerate(cols):
        r, cc = divmod(i, 3)
        x, y = 30 + cc * 26, 30 + r * 26
        p.append(rect_fill(x, y, 22, 22, 4, c))
        p.append(rect(x, y, 22, 22, 4, "none", sw=4))
    p.append(sp(112, 12, 7))
    return "".join(p)

# ---------------------------------------------------------------- 44 mosaic-tile
def mosaic_tile():
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(28, 28, 72, 72, 8, b, bs, bl)
    # losango central + cantos
    p.append(polygon("64,42 86,64 64,86 42,64", FAM["amarelo"][0]))
    p.append(circ_fill(64, 64, 6, FAM["rosa"][0]))
    p.append(circ(64, 64, 6, "none", sw=4))
    for (x, y) in [(40, 40), (88, 40), (40, 88), (88, 88)]:
        p.append(rect_fill(x - 5, y - 5, 10, 10, 3, WHITE))
        p.append(rect(x - 5, y - 5, 10, 10, 3, "none", sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 45 embroidery
def embroidery():
    r, rs, rl = FAM["rosa"]
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # bastidor: anel de madeira com tecido
    p.append(circ_fill(64, 64, 42, o))
    p.append(circ(64, 64, 42, "none"))
    p.append(circ_fill(64, 64, 32, WHITE))
    p.append(circ(64, 64, 32, "none", sw=4))
    # flor bordada: 5 petalas + miolo
    for (x, y) in [(64, 46), (81, 59), (75, 79), (53, 79), (47, 59)]:
        p.append(circ_fill(x, y, 8, r))
        p.append(circ(x, y, 8, "none", sw=4))
    p.append(circ_fill(64, 64, 7, FAM["amarelo"][0]))
    p.append(circ(64, 64, 7, "none", sw=4))
    # haste
    p.append(line(64, 86, 64, 96, gs, sw=5))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 embroidery-hoop
def embroidery_hoop():
    o, os_, ol = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # parafuso do bastidor
    p.append(rect_fill(58, 12, 12, 12, 3, os_))
    p.append(rect(58, 12, 12, 12, 3, "none", sw=4))
    # anel com tecido
    p.append(circ_fill(64, 66, 42, o))
    p.append(circ(64, 66, 42, "none"))
    p.append(circ_fill(64, 66, 32, NEUTRAL_LIGHT))
    p.append(circ(64, 66, 32, "none", sw=4))
    # agulha com linha
    p.append(double_line(40, 44, 84, 88, NEUTRAL_MID, w=5, ow=13))
    p.append(double_path("M 84 88 Q 100 100 92 112", v, w=5, ow=13))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 knitting
def knitting():
    r, rs, rl = FAM["rosa"]
    p = []
    # peca tricotada
    p.append(rect_fill(72, 22, 34, 30, 6, FAM["azul"][2]))
    p.append(rect(72, 22, 34, 30, 6, "none", sw=4))
    p.append(polyline("78,30 84,44 90,30 96,44 102,30", FAM["azul"][0], 4))
    # agulhas cruzando ate o novelo
    p.append(double_line(48, 84, 92, 30, FAM["amarelo"][0], w=7, ow=15))
    p.append(double_line(52, 88, 96, 44, FAM["verde"][0], w=7, ow=15))
    # novelo
    p += ball(44, 84, 24, r, rs, rl)
    p.append(path("M 26 76 Q 44 68 62 76", "none", sw=4, stroke=rs))
    p.append(path("M 26 90 Q 44 82 62 90", "none", sw=4, stroke=rs))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 knitting-needles
def knitting_needles():
    p = []
    # duas agulhas cruzadas
    p.append(double_line(28, 106, 96, 22, FAM["azul"][0], w=8, ow=16))
    p.append(double_line(100, 106, 32, 22, FAM["vermelho"][0], w=8, ow=16))
    # pontas das agulhas
    p.append(circ_fill(98, 20, 5, FAM["azul"][1]))
    p.append(circ_fill(30, 20, 5, FAM["vermelho"][1]))
    # laco de la no centro + novelinho
    p.append(path("M 44 84 Q 64 66 84 84", "none", sw=6, stroke=FAM["amarelo"][0]))
    p += ball(64, 100, 14, FAM["amarelo"][0], FAM["amarelo"][1], FAM["amarelo"][2])
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 yarn
def yarn():
    g, gs, gl = FAM["verde"]
    p = []
    # meada oval com fios enrolados
    p += plate(64, 64, 46, 30, g, gs, gl)
    for x in (40, 54, 68, 82):
        p.append(line(x, 38, x, 90, gs, sw=4))
    # amarras nas pontas
    p.append(rect_fill(18, 56, 8, 16, 4, gs))
    p.append(rect(18, 56, 8, 16, 4, "none", sw=4))
    p.append(rect_fill(102, 56, 8, 16, 4, gs))
    p.append(rect(102, 56, 8, 16, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 yarn-ball
def yarn_ball():
    r, rs, rl = FAM["rosa"]
    p = []
    p += ball(62, 60, 38, r, rs, rl)
    # fios curvados sobre o novelo
    p.append(path("M 28 48 Q 62 34 96 48", "none", sw=4, stroke=rs))
    p.append(path("M 26 66 Q 62 52 98 66", "none", sw=4, stroke=rs))
    p.append(path("M 30 82 Q 62 68 94 82", "none", sw=4, stroke=rs))
    # fio solto
    p.append(double_path("M 94 84 Q 108 96 102 110", rs, w=6, ow=14))
    p.append(sp(112, 14, 7))
    return "".join(p)

ARTS = [
    ("canvas", canvas), ("canvas-frame", canvas_frame), ("easel", easel),
    ("paint-tube", paint_tube), ("paint-palette", paint_palette),
    ("watercolor", watercolor), ("watercolor-brush", watercolor_brush),
    ("oil-paint", oil_paint), ("spray-paint", spray_paint),
    ("spray-can", spray_can), ("pencil-sketch", pencil_sketch),
    ("charcoal", charcoal), ("charcoal-pencil", charcoal_pencil),
    ("crayon", crayon), ("crayon-box", crayon_box), ("marker", marker),
    ("marker-pen", marker_pen), ("calligraphy", calligraphy),
    ("calligraphy-pen", calligraphy_pen), ("ink", ink),
    ("ink-bottle", ink_bottle), ("ink-pen", ink_pen), ("quill", quill),
    ("quill-pen", quill_pen), ("scissors-craft", scissors_craft),
    ("glue", glue), ("glue-stick", glue_stick), ("tape", tape),
    ("tape-roll", tape_roll), ("paper", paper), ("paper-sheet", paper_sheet),
    ("paper-fold", paper_fold), ("origami", origami),
    ("origami-crane", origami_crane), ("paper-cut", paper_cut),
    ("clay", clay), ("clay-pot", clay_pot), ("pottery", pottery),
    ("pottery-wheel", pottery_wheel), ("sculpture", sculpture),
    ("statue", statue), ("bust", bust), ("mosaic", mosaic),
    ("mosaic-tile", mosaic_tile), ("embroidery", embroidery),
    ("embroidery-hoop", embroidery_hoop), ("knitting", knitting),
    ("knitting-needles", knitting_needles), ("yarn", yarn),
    ("yarn-ball", yarn_ball),
]

if __name__ == "__main__":
    assert len(ARTS) == 50, len(ARTS)
    for name, fn in ARTS:
        save(name, fn())
