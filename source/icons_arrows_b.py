#!/usr/bin/env python3
"""ICONOTECA — 25 icones-fonte de SETAS E DIRECIONAIS, lote B (Expansao 2).
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4-6, paleta fechada, objeto apertado.
Traco principal: double_line/double_path do kit (contorno escuro + cor),
ponta triangular bem marcada, filetes de luz/sombra na haste, 1 faisca.
Cada funcao retorna o inner SVG; save() grava source/svg/<nome>.svg.
"""
import math, os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        # Arquivos com estes 25 nomes foram criados por este proprio lote
        # (verificado no inicio: nenhum existia). Regravar e registrar.
        print("ATUALIZANDO (mesmo lote):", name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def _unit(ang):
    a = math.radians(ang)
    return math.cos(a), math.sin(a)

def _fmt(pts):
    return " ".join(f"{round(x)},{round(y)}" for x, y in pts)

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def head(tip, ang, fam, L=24, W=12):
    """Ponta triangular: base colorida, contorno, filete claro central."""
    base_c, dark, light = fam
    dx, dy = _unit(ang)
    bx, by = tip[0] - L * dx, tip[1] - L * dy
    px, py = -dy * W, dx * W
    pts = [tip, (bx + px, by + py), (bx - px, by - py)]
    p = [polygon(_fmt(pts), base_c)]
    # filete de luz dentro da ponta (base -> ponta)
    p.append(line(round(bx + 0.15 * (tip[0] - bx)), round(by + 0.15 * (tip[1] - by)),
                  round(bx + 0.45 * (tip[0] - bx)), round(by + 0.45 * (tip[1] - by)),
                  light, sw=6))
    return "".join(p)

def shaft_line(x1, y1, x2, y2, fam, w=14):
    """Haste reta dupla + filete claro (lado superior-esquerdo) e
    filete escuro (lado inferior-direito)."""
    base_c, dark, light = fam
    p = [double_line(x1, y1, x2, y2, base_c, w=w)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    if ln > 24:
        ux, uy = dx / ln, dy / ln
        px, py = -uy, ux
        sx, sy = x1 + 8 * ux, y1 + 8 * uy
        ex, ey = x2 - 4 * ux, y2 - 4 * uy
        # luz a -3.5 do eixo, sombra a +3.5
        p.append(line(round(sx - 3.5 * px), round(sy - 3.5 * py),
                      round(ex - 3.5 * px), round(ey - 3.5 * py), light, sw=6))
        p.append(line(round(sx + 3.5 * px), round(sy + 3.5 * py),
                      round(ex + 3.5 * px), round(ey + 3.5 * py), dark, sw=6))
    return "".join(p)

def arrow(x1, y1, tip, ang, fam, w=14, L=24, W=12):
    """Seta reta: haste dupla de (x1,y1) ate a base da ponta + ponta."""
    dx, dy = _unit(ang)
    ex, ey = tip[0] - (L - 2) * dx, tip[1] - (L - 2) * dy
    return shaft_line(x1, y1, round(ex), round(ey), fam, w=w) + head(tip, ang, fam, L, W)

def curve(d, tip, ang, fam, w=14, L=24, W=12):
    """Seta curva: traco duplo ao longo de d (termina na base da ponta)."""
    return double_path(d, fam[0], w=w) + head(tip, ang, fam, L, W)

def box(x, y, w, h, rx=10):
    """Caixa clara com faixa de sombra inferior, luz interna e contorno."""
    return (rect_fill(x, y, w, h, rx, NEUTRAL_LIGHT)
            + path_fill(f"M {x} {y + h // 2} H {x + w} V {y + h - rx} "
                        f"Q {x + w} {y + h} {x + w - rx} {y + h} "
                        f"H {x + rx} Q {x} {y + h} {x} {y + h - rx} Z", NEUTRAL_MID)
            + light_line(x + 10, y + 12, x + 30, y + 12, WHITE, sw=7)
            + rect(x, y, w, h, rx, "none"))

AZ, VD, LJ, RX, CI, RS, VM, AM = (FAM["azul"], FAM["verde"], FAM["laranja"],
    FAM["roxo"], FAM["ciano"], FAM["rosa"], FAM["vermelho"], FAM["amarelo"])

# ---------------------------------------------------------------- 1 exchange
def arrow_exchange():
    p = []
    p.append(arrow(22, 42, (114, 42), 0, AZ, L=24, W=13))
    p.append(arrow(106, 86, (14, 86), 180, VD, L=24, W=13))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 swap-vertical
def arrow_swap_vertical():
    p = []
    p.append(arrow(44, 104, (44, 14), -90, AZ, L=24, W=13))
    p.append(arrow(84, 24, (84, 114), 90, LJ, L=24, W=13))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 expand
def arrow_expand():
    p = []
    p.append(arrow(56, 56, (14, 14), -135, AZ, L=22, W=12))
    p.append(arrow(72, 56, (114, 14), -45, AZ, L=22, W=12))
    p.append(arrow(56, 72, (14, 114), 135, AZ, L=22, W=12))
    p.append(arrow(72, 72, (114, 114), 45, AZ, L=22, W=12))
    p.append(sp(64, 13, 6))
    return "".join(p)

# ---------------------------------------------------------------- 4 collapse
def arrow_collapse():
    p = []
    p.append(arrow(18, 18, (52, 52), 45, VD, L=22, W=12))
    p.append(arrow(110, 18, (76, 52), 135, VD, L=22, W=12))
    p.append(arrow(18, 110, (52, 76), -45, VD, L=22, W=12))
    p.append(arrow(110, 110, (76, 76), -135, VD, L=22, W=12))
    p.append(sp(64, 13, 6))
    return "".join(p)

# ---------------------------------------------------------------- 5 maximize
def arrow_maximize():
    p = []
    p.append(arrow(24, 104, (112, 16), -45, AZ, L=26, W=13))
    p.append(sp(18, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 6 minimize
def arrow_minimize():
    p = []
    p.append(arrow(104, 24, (16, 112), 135, LJ, L=26, W=13))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 7 bent
def arrow_bent():
    p = []
    p.append(curve("M 24 100 H 80 Q 104 100 104 76 V 40", (104, 16), -90, AZ, L=24, W=13))
    p.append(sp(18, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 bent-down
def arrow_bent_down():
    p = []
    p.append(curve("M 24 28 H 80 Q 104 28 104 52 V 88", (104, 112), 90, VD, L=24, W=13))
    p.append(sp(18, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 out
def arrow_out():
    p = []
    p.append(box(14, 30, 62, 62))
    p.append(arrow(52, 76, (112, 16), -45, RX, L=24, W=12))
    p.append(sp(110, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 in
def arrow_in():
    p = []
    p.append(box(52, 14, 62, 62))
    p.append(arrow(18, 110, (72, 56), -45, CI, L=24, W=12))
    p.append(sp(18, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 rotate
def arrow_rotate():
    p = []
    # arco de 300 graus, r=44 (borda externa 8-120 com ow=24)
    p.append(curve("M 108 64 A 44 44 0 1 1 86 26", (98, 33), 30, AZ, L=22, W=11))
    p.append(sp(64, 64, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 rotate-left
def arrow_rotate_left():
    p = []
    p.append(curve("M 20 64 A 44 44 0 1 0 42 26", (30, 33), 150, VD, L=22, W=11))
    p.append(sp(64, 64, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 refresh-cw
def arrow_refresh_cw():
    p = []
    # dois semicirculos com ponta em cada extremidade (sentido horario)
    p.append(curve("M 20 64 A 44 44 0 0 1 108 64", (108, 78), 90, CI, L=22, W=10))
    p.append(curve("M 108 64 A 44 44 0 0 1 20 64", (20, 50), -90, CI, L=22, W=10))
    p.append(circ_fill(64, 64, 7, CI[1]))
    p.append(circ(64, 64, 7, "none", sw=4))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 14 refresh-ccw
def arrow_refresh_ccw():
    p = []
    # dois semicirculos com ponta em cada extremidade (anti-horario)
    p.append(curve("M 108 64 A 44 44 0 0 0 20 64", (20, 78), 90, RS, L=22, W=10))
    p.append(curve("M 20 64 A 44 44 0 0 0 108 64", (108, 50), -90, RS, L=22, W=10))
    p.append(circ_fill(64, 64, 7, RS[1]))
    p.append(circ(64, 64, 7, "none", sw=4))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 15 up-down
def arrow_up_down():
    p = []
    p.append(shaft_line(64, 36, 64, 92, AZ))
    p.append(head((64, 14), -90, AZ, L=24, W=12))
    p.append(head((64, 114), 90, AZ, L=24, W=12))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 16 left-right
def arrow_left_right():
    p = []
    p.append(shaft_line(36, 64, 92, 64, VD))
    p.append(head((14, 64), 180, VD, L=24, W=12))
    p.append(head((114, 64), 0, VD, L=24, W=12))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 north
def arrow_north():
    p = []
    p.append(arrow(64, 98, (64, 14), -90, AZ, L=26, W=13))
    p.append(line(44, 106, 84, 106, OUTLINE, sw=6))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 south
def arrow_south():
    p = []
    p.append(arrow(64, 30, (64, 114), 90, VD, L=26, W=13))
    p.append(line(44, 22, 84, 22, OUTLINE, sw=6))
    p.append(sp(110, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 east
def arrow_east():
    p = []
    p.append(arrow(30, 64, (114, 64), 0, LJ, L=26, W=13))
    p.append(line(22, 44, 22, 84, OUTLINE, sw=6))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 west
def arrow_west():
    p = []
    p.append(arrow(98, 64, (14, 64), 180, RX, L=26, W=13))
    p.append(line(106, 44, 106, 84, OUTLINE, sw=6))
    p.append(sp(18, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 northeast
def arrow_northeast():
    p = []
    p.append(arrow(26, 102, (112, 16), -45, CI, L=26, W=13))
    p.append(sp(16, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 northwest
def arrow_northwest():
    p = []
    p.append(arrow(102, 102, (16, 16), -135, RS, L=26, W=13))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 southeast
def arrow_southeast():
    p = []
    p.append(arrow(26, 26, (112, 112), 45, VM, L=26, W=13))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 southwest
def arrow_southwest():
    p = []
    p.append(arrow(102, 26, (16, 112), 135, AM, L=26, W=13))
    p.append(sp(112, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 zigzag
def arrow_zigzag():
    p = []
    p.append(curve("M 20 84 L 50 60 L 80 84 L 100 64", (112, 53), -42, AZ, L=24, W=12))
    p.append(sp(112, 110, 6))
    return "".join(p)

ARROWS_B = [
    ("arrow-exchange", arrow_exchange),
    ("arrow-swap-vertical", arrow_swap_vertical),
    ("arrow-expand", arrow_expand),
    ("arrow-collapse", arrow_collapse),
    ("arrow-maximize", arrow_maximize),
    ("arrow-minimize", arrow_minimize),
    ("arrow-bent", arrow_bent),
    ("arrow-bent-down", arrow_bent_down),
    ("arrow-out", arrow_out),
    ("arrow-in", arrow_in),
    ("arrow-rotate", arrow_rotate),
    ("arrow-rotate-left", arrow_rotate_left),
    ("arrow-refresh-cw", arrow_refresh_cw),
    ("arrow-refresh-ccw", arrow_refresh_ccw),
    ("arrow-up-down", arrow_up_down),
    ("arrow-left-right", arrow_left_right),
    ("arrow-north", arrow_north),
    ("arrow-south", arrow_south),
    ("arrow-east", arrow_east),
    ("arrow-west", arrow_west),
    ("arrow-northeast", arrow_northeast),
    ("arrow-northwest", arrow_northwest),
    ("arrow-southeast", arrow_southeast),
    ("arrow-southwest", arrow_southwest),
    ("arrow-zigzag", arrow_zigzag),
]

if __name__ == "__main__":
    assert len(ARROWS_B) == 25, len(ARROWS_B)
    for name, fn in ARROWS_B:
        save(name, fn())
