#!/usr/bin/env python3
"""ICONOTECA — Expansão 2, lote SETAS E DIRECIONAIS (primeira metade, 25).
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado
100-112, conteúdo em 8-120, centrado em (64,64).
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Traço principal das setas: double_path/double_line do kit (contorno
escuro + cor), ponta bem marcada. Círculo/quadrado: base colorida com
a seta branca dentro.
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def _is_ours(path, name):
    """Arquivo gerado por este módulo (formato kit.svg_wrap)?"""
    try:
        with open(path, encoding="utf-8") as f:
            head = f.read(120)
        return head.startswith(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">'
            f"<title>{name}</title>")
    except OSError:
        return False

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p) and not _is_ours(p, name):
        # Arquivo pré-existente que não é nosso: não sobrescrever.
        p = os.path.join(OUT, name + "-arrows.svg")
        print("COLISAO:", name, "->", os.path.basename(p))
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def rot(x, y, deg):
    """Rotaciona (x,y) em torno de (64,64). deg>0 = sentido horário."""
    a = math.radians(deg)
    dx, dy = x - 64, y - 64
    return (round(64 + dx * math.cos(a) - dy * math.sin(a), 1),
            round(64 + dx * math.sin(a) + dy * math.cos(a), 1))

def P(p):
    return f"{p[0]} {p[1]}"

def sp(cx=108, cy=20, s=7):
    return spark(cx, cy, s)

def inner_arrow(deg, color, w, ow):
    """Seta de traço grosso (haste + ponta) apontando para cima,
    rotacionada por deg. Retorna o double_path."""
    sh0, sh1 = rot(64, 90, deg), rot(64, 50, deg)
    h = [rot(48, 64, deg), rot(64, 48, deg), rot(80, 64, deg)]
    d = f"M {P(sh0)} L {P(sh1)} M {P(h[0])} L {P(h[1])} L {P(h[2])}"
    return double_path(d, color, w=w, ow=ow)

# ------------------------------------------------------- seta simples (7)
def arrow_single(deg, fam, long=False):
    """long=True nas diagonais: haste/ponta um pouco maiores, para a
    projeção a 45° manter a bbox perto de 100."""
    o, os_, ol = FAM[fam]
    tip = 22 if long else 30
    tail = 112 if long else 106
    hb = 54 if long else 56
    hw = 38 if long else 40
    sh0, sh1 = rot(64, tail, deg), rot(64, tip + 4, deg)
    h = [rot(hw, hb, deg), rot(64, tip, deg), rot(128 - hw, hb, deg)]
    d = f"M {P(sh0)} L {P(sh1)} M {P(h[0])} L {P(h[1])} L {P(h[2])}"
    p = []
    p.append(double_path(d, o, w=16, ow=26))
    # sombra: trecho inferior da haste, tom escuro da família
    p.append(line(*rot(64, 84, deg), *rot(64, 102, deg), os_, sw=16))
    # luz: braço esquerdo da ponta, tom claro
    la = (47, 43, 55, 33) if long else (48, 47, 56, 39)
    p.append(line(*rot(la[0], la[1], deg), *rot(la[2], la[3], deg), ol, sw=8))
    p.append(sp())
    return "".join(p)

def arrow_up():          return arrow_single(0, "azul")
def arrow_down():        return arrow_single(180, "azul")
def arrow_left():        return arrow_single(-90, "azul")
def arrow_up_right():    return arrow_single(45, "verde", long=True)
def arrow_up_left():     return arrow_single(-45, "verde", long=True)
def arrow_down_right():  return arrow_single(135, "verde", long=True)
def arrow_down_left():   return arrow_single(-135, "verde", long=True)

# --------------------------------------------------------- seta dupla (4)
def arrow_double(deg, fam):
    o, os_, ol = FAM[fam]
    sh0, sh1 = rot(64, 106, deg), rot(64, 40, deg)
    c1 = [rot(42, 52, deg), rot(64, 30, deg), rot(86, 52, deg)]
    c2 = [rot(42, 80, deg), rot(64, 58, deg), rot(86, 80, deg)]
    d = (f"M {P(sh0)} L {P(sh1)} "
         f"M {P(c1[0])} L {P(c1[1])} L {P(c1[2])} "
         f"M {P(c2[0])} L {P(c2[1])} L {P(c2[2])}")
    p = []
    p.append(double_path(d, o, w=14, ow=24))
    p.append(line(*rot(64, 86, deg), *rot(64, 102, deg), os_, sw=14))
    p.append(line(*rot(50, 44, deg), *rot(56, 38, deg), ol, sw=8))
    p.append(sp())
    return "".join(p)

def arrow_double_up():    return arrow_double(0, "roxo")
def arrow_double_down():  return arrow_double(180, "roxo")
def arrow_double_left():  return arrow_double(-90, "roxo")
def arrow_double_right(): return arrow_double(90, "roxo")

# ------------------------------------------------- círculo / quadrado (8)
def arrow_circle(deg, fam):
    o, os_, ol = FAM[fam]
    p = []
    # base sem traço
    p.append(circ_fill(64, 64, 52, o))
    # sombra: calota inferior
    p.append(shadow_cap_circle(64, 64, 52, 87, os_))
    # luz: canto superior esquerdo
    p.append(light_line(34, 44, 46, 32, ol, sw=8))
    # contorno redesenhado
    p.append(circ(64, 64, 52, "none"))
    # seta branca dentro
    p.append(inner_arrow(deg, WHITE, w=12, ow=22))
    p.append(sp())
    return "".join(p)

def arrow_circle_up():    return arrow_circle(0, "laranja")
def arrow_circle_down():  return arrow_circle(180, "laranja")
def arrow_circle_left():  return arrow_circle(-90, "laranja")
def arrow_circle_right(): return arrow_circle(90, "laranja")

def arrow_square(deg, fam):
    o, os_, ol = FAM[fam]
    p = []
    p.append(rect_fill(12, 12, 104, 104, 20, o))
    # sombra: faixa inferior, cantos arredondados como a base
    p.append(path_fill("M 12 88 H 116 V 96 A 20 20 0 0 1 96 116 "
                       "H 32 A 20 20 0 0 1 12 96 Z", os_))
    # luz: canto superior esquerdo
    p.append(light_line(30, 26, 48, 26, ol, sw=8))
    # contorno redesenhado
    p.append(rect(12, 12, 104, 104, 20, "none"))
    p.append(inner_arrow(deg, WHITE, w=12, ow=22))
    p.append(sp())
    return "".join(p)

def arrow_square_up():    return arrow_square(0, "vermelho")
def arrow_square_down():  return arrow_square(180, "vermelho")
def arrow_square_left():  return arrow_square(-90, "vermelho")
def arrow_square_right(): return arrow_square(90, "vermelho")

# ---------------------------------------------------------- seta curva (4)
def arrow_curved(deg, fam):
    """Curva de 90°: entra pela esquerda embaixo, sai para cima,
    ponta para cima; rotacionada por deg."""
    o, os_, ol = FAM[fam]
    m = rot(24, 96, deg)
    c = rot(88, 96, deg)
    e = rot(88, 34, deg)
    h = [rot(74, 50, deg), rot(88, 32, deg), rot(102, 50, deg)]
    d = (f"M {P(m)} Q {P(c)} {P(e)} "
         f"M {P(h[0])} L {P(h[1])} L {P(h[2])}")
    p = []
    p.append(double_path(d, o, w=16, ow=26))
    # sombra: trecho inicial da curva, tom escuro
    sm = rot(28, 96, deg)
    sc = rot(44, 95, deg)
    se = rot(56, 90, deg)
    p.append(path(f"M {P(sm)} Q {P(sc)} {P(se)}", "none", sw=16, stroke=os_))
    # luz: trecho vertical final
    p.append(line(*rot(88, 46, deg), *rot(88, 62, deg), ol, sw=8))
    p.append(sp())
    return "".join(p)

def arrow_curved_up():    return arrow_curved(0, "ciano")
def arrow_curved_down():  return arrow_curved(180, "ciano")
def arrow_curved_left():  return arrow_curved(-90, "ciano")
def arrow_curved_right(): return arrow_curved(90, "ciano")

# ------------------------------------------------------------ meia-volta (2)
def arrow_u_turn():
    """Desce pela direita, volta em U embaixo, sobe pela esquerda
    com a ponta para cima."""
    o, os_, ol = FAM["rosa"]
    p = []
    p.append(double_path(
        "M 92 26 L 92 72 A 28 28 0 0 1 36 72 L 36 48 "
        "M 22 60 L 36 44 L 50 60", o, w=16, ow=26))
    p.append(line(92, 52, 92, 70, os_, sw=16))
    p.append(line(36, 64, 36, 80, ol, sw=8))
    p.append(sp())
    return "".join(p)

def arrow_u_turn_left():
    """Espelho de arrow-u-turn: desce pela esquerda, volta em U,
    sobe pela direita com a ponta para cima."""
    o, os_, ol = FAM["rosa"]
    p = []
    p.append(double_path(
        "M 36 26 L 36 72 A 28 28 0 0 0 92 72 L 92 48 "
        "M 106 60 L 92 44 L 78 60", o, w=16, ow=26))
    p.append(line(36, 52, 36, 70, os_, sw=16))
    p.append(line(92, 64, 92, 80, ol, sw=8))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------------------ lista
ICONS = [
    ("arrow-up", arrow_up),
    ("arrow-down", arrow_down),
    ("arrow-left", arrow_left),
    ("arrow-up-right", arrow_up_right),
    ("arrow-up-left", arrow_up_left),
    ("arrow-down-right", arrow_down_right),
    ("arrow-down-left", arrow_down_left),
    ("arrow-double-up", arrow_double_up),
    ("arrow-double-down", arrow_double_down),
    ("arrow-double-left", arrow_double_left),
    ("arrow-double-right", arrow_double_right),
    ("arrow-circle-up", arrow_circle_up),
    ("arrow-circle-down", arrow_circle_down),
    ("arrow-circle-left", arrow_circle_left),
    ("arrow-circle-right", arrow_circle_right),
    ("arrow-square-up", arrow_square_up),
    ("arrow-square-down", arrow_square_down),
    ("arrow-square-left", arrow_square_left),
    ("arrow-square-right", arrow_square_right),
    ("arrow-curved-up", arrow_curved_up),
    ("arrow-curved-down", arrow_curved_down),
    ("arrow-curved-left", arrow_curved_left),
    ("arrow-curved-right", arrow_curved_right),
    ("arrow-u-turn", arrow_u_turn),
    ("arrow-u-turn-left", arrow_u_turn_left),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
    print(f"{len(ICONS)} ícones gravados em {OUT}")
