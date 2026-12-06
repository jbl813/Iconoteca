#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de VEÍCULOS DE TRABALHO (source, estilo Lineal Color).
Expansão 2. Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    content = svg_wrap(inner, name)
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            if f.read() == content:
                print(name, "ok (sem alteração)")
                return
        # existe e não é a nossa versão atual: não sobrescreve
        p = os.path.join(OUT, name + "-workvehicles.svg")
        print(f"AVISO {name}: já existia — gravado como {name}-workvehicles.svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def wheel(cx, cy=96, r=11, hub=NEUTRAL_LIGHT):
    return [circ(cx, cy, r, OUTLINE),
            circ(cx, cy, r - 5, hub, sw=4),
            circ_fill(cx, cy, 3, OUTLINE)]

def wheels(xs, cy=96, r=11, hub=NEUTRAL_LIGHT):
    p = []
    for x in xs:
        p += wheel(x, cy, r, hub)
    return p

def track(x, y, w, h=18):
    """Esteira: base escura com contorno + roletes claros."""
    p = [rect_fill(x, y, w, h, 9, NEUTRAL_DARK),
         rect(x, y, w, h, 9, "none")]
    n = max(2, w // 24)
    for i in range(n):
        cx = x + 12 + i * (w - 24) // (n - 1)
        p.append(circ_fill(cx, y + h // 2, 4, NEUTRAL_LIGHT))
        p.append(circ(cx, y + h // 2, 4, "none", sw=4))
    return p

def panel(x, y, w, h, rx, base, dark, light):
    """Painel retangular: base, sombra (faixa inferior), luz, contorno."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x + 4, y + h - 15, w - 8, 11, 5, dark),
            light_line(x + 10, y + 11, x + 26, y + 7, light, sw=8),
            rect(x, y, w, h, rx, "none")]

def win(x, y, w, h, rx=6):
    """Janela de vidro azul-claro com contorno fino."""
    return [rect_fill(x, y, w, h, rx, FAM["ciano"][2]),
            rect(x, y, w, h, rx, "none", sw=4)]

def shell(d, x0, x1, ytop, base, dark, light, lx=None, ly=66, sh_y=74):
    """Carroceria de caminho livre: base, sombra inferior, luz, contorno."""
    lx = x0 + 10 if lx is None else lx
    return [path_fill(d, base),
            rect_fill(x0 + 4, sh_y, x1 - x0 - 8, 10, 5, dark),
            light_line(lx, ly, lx + 18, ly - 4, light, sw=8),
            path(d, "none")]

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 excavator
def excavator():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += track(16, 88, 56)
    p += panel(20, 62, 48, 26, 8, a, a_s, a_l)
    p += panel(44, 38, 26, 26, 6, a, a_s, a_l)
    p += win(50, 42, 14, 16, 4)
    p.append(double_path("M 62 66 L 88 34", a, w=10, ow=20))
    p.append(double_path("M 88 34 L 104 60", a, w=8, ow=18))
    p.append(polygon("96,60 112,64 108,80 94,76", NEUTRAL_DARK))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 bulldozer
def bulldozer():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += track(14, 88, 72)
    p += panel(22, 60, 56, 28, 8, a, a_s, a_l)
    p += panel(44, 36, 30, 26, 6, a, a_s, a_l)
    p += win(50, 40, 18, 16, 5)
    p.append(rect_fill(30, 48, 8, 12, 3, NEUTRAL_DARK))
    p.append(rect(30, 48, 8, 12, 3, "none", sw=4))
    p.append(line(74, 70, 88, 72, OUTLINE, sw=6))
    p.append(line(74, 80, 88, 80, OUTLINE, sw=6))
    p.append(polygon("86,58 114,66 114,92 86,86", NEUTRAL_MID))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 crane
def crane():
    o, os_, ol = FAM["laranja"]
    p = []
    p += track(14, 92, 56, 16)
    p += panel(20, 70, 44, 22, 8, o, os_, ol)
    p += panel(44, 52, 24, 20, 6, o, os_, ol)
    p += win(50, 56, 12, 12, 4)
    p.append(double_path("M 60 72 L 106 20", o, w=10, ow=20))
    p.append(line(69, 50, 81, 60, OUTLINE, sw=4))
    p.append(line(84, 33, 96, 43, OUTLINE, sw=4))
    p.append(line(106, 20, 106, 52, OUTLINE, sw=4))
    p.append(rect_fill(100, 52, 12, 10, 3, FAM["amarelo"][0]))
    p.append(rect(100, 52, 12, 10, 3, "none", sw=4))
    p.append(double_path("M 106 62 C 106 74 96 74 96 64", NEUTRAL_DARK, w=6, ow=14))
    p.append(sp(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 4 crane-hook
def crane_hook():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(20, 26, 108, 26, FAM["laranja"][0], w=10, ow=16))
    p.append(rect_fill(14, 18, 14, 16, 4, NEUTRAL_DARK))
    p.append(rect(14, 18, 14, 16, 4, "none", sw=4))
    p.append(rect_fill(76, 18, 14, 12, 3, a))
    p.append(rect(76, 18, 14, 12, 3, "none", sw=4))
    p.append(line(83, 32, 83, 66, OUTLINE, sw=4))
    p.append(rect_fill(75, 66, 16, 12, 3, a))
    p.append(rect(75, 66, 16, 12, 3, "none", sw=4))
    p.append(double_path("M 83 78 C 83 94 69 94 69 80", NEUTRAL_DARK, w=7, ow=15))
    p.append(rect_fill(62, 96, 24, 14, 4, FAM["verde"][0]))
    p.append(rect(62, 96, 24, 14, 4, "none", sw=4))
    p.append(line(62, 96, 86, 110, OUTLINE, sw=4))
    p.append(line(86, 96, 62, 110, OUTLINE, sw=4))
    p.append(sp(18, 60, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 dump-truck
def dump_truck():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path_fill("M 14 52 L 78 44 L 78 88 L 14 88 Z", o))
    p.append(rect_fill(18, 74, 56, 10, 5, os_))
    p.append(path("M 14 52 L 78 44 L 78 88 L 14 88 Z", "none"))
    for (x, y) in [(28, 45), (44, 42), (60, 44)]:
        p.append(circ_fill(x, y, 6, NEUTRAL_MID))
        p.append(circ(x, y, 6, "none", sw=4))
    p += panel(82, 48, 32, 40, 8, o, os_, ol)
    p += win(88, 52, 14, 14, 4)
    p += wheels([34, 64, 98])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 cement-mixer
def cement_mixer():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(polygon("14,58 28,58 24,74 12,72", NEUTRAL_MID))
    p.append(circ_fill(52, 62, 20, c))
    p.append(shadow_cap_circle(52, 62, 20, 71, cs))
    p.append(light_line(40, 50, 48, 46, cl, sw=8))
    p.append(circ(52, 62, 20, "none"))
    p.append(line(42, 48, 62, 72, WHITE, sw=5))
    p.append(rect_fill(14, 84, 100, 8, 4, NEUTRAL_DARK))
    p.append(rect(14, 84, 100, 8, 4, "none", sw=4))
    p += panel(84, 52, 30, 36, 8, c, cs, cl)
    p += win(90, 56, 14, 14, 4)
    p += wheels([34, 62, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 forklift
def forklift():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += panel(20, 58, 60, 30, 10, a, a_s, a_l)
    p.append(rect_fill(24, 36, 52, 8, 4, a))
    p.append(rect(24, 36, 52, 8, 4, "none", sw=4))
    p.append(line(28, 44, 28, 58, OUTLINE, sw=5))
    p.append(line(72, 44, 72, 58, OUTLINE, sw=5))
    p.append(rect_fill(46, 48, 14, 10, 4, NEUTRAL_DARK))
    p.append(double_line(86, 30, 86, 96, NEUTRAL_DARK, w=6, ow=14))
    p.append(double_line(96, 30, 96, 96, NEUTRAL_DARK, w=6, ow=14))
    p.append(rect_fill(82, 66, 12, 22, 3, a_s))
    p.append(rect(82, 66, 12, 22, 3, "none", sw=4))
    p.append(double_line(92, 88, 112, 88, NEUTRAL_DARK, w=6, ow=14))
    p += wheels([38, 70], r=10)
    p.append(sp(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 tractor-trailer
def tractor_trailer():
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(12, 34, 72, 54, 8, b, bs, bl)
    p.append(line(48, 38, 48, 84, OUTLINE, sw=4))
    p += panel(86, 44, 30, 44, 8, b, bs, bl)
    p += win(92, 48, 14, 14, 4)
    p += wheels([30, 58, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 tow-truck
def tow_truck():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += panel(12, 68, 66, 20, 8, v, vs, vl)
    p += panel(78, 48, 36, 40, 8, v, vs, vl)
    p += win(84, 52, 14, 14, 4)
    p.append(rect_fill(90, 42, 12, 6, 3, FAM["amarelo"][0]))
    p.append(rect(90, 42, 12, 6, 3, "none", sw=4))
    p.append(double_path("M 80 66 L 100 38", v, w=8, ow=18))
    p.append(line(100, 38, 100, 56, OUTLINE, sw=4))
    p.append(double_path("M 100 56 C 100 66 92 66 92 58", NEUTRAL_DARK, w=6, ow=14))
    p += wheels([34, 62, 98])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 garbage-truck
def garbage_truck():
    g, gs, gl = FAM["verde"]
    p = []
    p += panel(12, 40, 72, 48, 8, g, gs, gl)
    p.append(line(30, 44, 30, 84, OUTLINE, sw=4))
    p.append(line(48, 44, 48, 84, OUTLINE, sw=4))
    p.append(line(66, 44, 66, 84, OUTLINE, sw=4))
    p += panel(84, 50, 30, 38, 8, g, gs, gl)
    p += win(90, 54, 14, 14, 4)
    p += wheels([32, 62, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 street-sweeper
def street_sweeper():
    c, cs, cl = FAM["ciano"]
    p = []
    p += panel(20, 50, 66, 38, 10, c, cs, cl)
    p += win(66, 54, 14, 14, 4)
    p.append(rect_fill(30, 38, 34, 12, 6, cs))
    p.append(rect(30, 38, 34, 12, 6, "none", sw=4))
    p.append(circ_fill(102, 84, 12, FAM["amarelo"][0]))
    p.append(circ(102, 84, 12, "none"))
    p.append(line(102, 72, 102, 96, OUTLINE, sw=4))
    p.append(line(90, 84, 114, 84, OUTLINE, sw=4))
    p += wheels([40, 72])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 snowplow
def snowplow():
    b, bs, bl = FAM["azul"]
    p = []
    p += panel(14, 52, 46, 36, 8, b, bs, bl)
    p += panel(60, 42, 38, 46, 8, b, bs, bl)
    p += win(66, 46, 14, 14, 4)
    p.append(line(98, 70, 104, 72, OUTLINE, sw=6))
    p.append(polygon("102,56 116,64 116,90 102,86", NEUTRAL_MID))
    p.append(circ_fill(110, 46, 3, WHITE))
    p += wheels([34, 78])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 road-roller
def road_roller():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(circ_fill(96, 88, 18, NEUTRAL_DARK))
    p.append(circ(96, 88, 18, "none"))
    p.append(circ_fill(96, 88, 6, NEUTRAL_LIGHT))
    p.append(circ(96, 88, 6, "none", sw=4))
    p += panel(18, 64, 64, 24, 8, o, os_, ol)
    p.append(rect_fill(34, 36, 40, 8, 4, o))
    p.append(rect(34, 36, 40, 8, 4, "none", sw=4))
    p.append(line(38, 44, 38, 64, OUTLINE, sw=5))
    p.append(line(70, 44, 70, 64, OUTLINE, sw=5))
    p.append(rect_fill(46, 54, 14, 10, 4, NEUTRAL_DARK))
    p += wheels([36])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 backhoe
def backhoe():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += panel(40, 60, 44, 28, 8, a, a_s, a_l)
    p += panel(48, 38, 30, 24, 6, a, a_s, a_l)
    p += win(54, 42, 16, 14, 4)
    p.append(double_path("M 42 70 L 20 82", a, w=8, ow=18))
    p.append(polygon("13,78 25,80 23,96 11,94", NEUTRAL_DARK))
    p.append(double_path("M 82 66 L 102 44", a, w=8, ow=18))
    p.append(double_path("M 102 44 L 112 64", a_s, w=7, ow=16))
    p.append(polygon("104,62 116,66 112,80 102,76", NEUTRAL_DARK))
    p += wheels([38, 76])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 loader
def loader():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += panel(44, 56, 52, 32, 8, a, a_s, a_l)
    p += panel(56, 34, 32, 24, 6, a, a_s, a_l)
    p += win(62, 38, 18, 14, 4)
    p.append(double_path("M 48 66 L 22 78", a, w=9, ow=19))
    p.append(polygon("13,70 27,74 23,96 11,92", NEUTRAL_DARK))
    p += wheels([54, 86], r=12)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 grader
def grader():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(14, 76, 100, 12, 6, o))
    p.append(rect(14, 76, 100, 12, 6, "none"))
    p += panel(84, 56, 28, 22, 8, o, os_, ol)
    p += panel(50, 34, 30, 30, 6, o, os_, ol)
    p += win(56, 38, 18, 16, 4)
    p.append(polygon("56,88 86,88 82,100 60,100", NEUTRAL_MID))
    p += wheels([28, 50, 100], r=10)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 paver
def paver():
    p = []
    p += track(24, 88, 64, 16)
    p += panel(26, 56, 60, 32, 8, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(path_fill("M 86 60 L 112 66 L 112 88 L 86 88 Z", NEUTRAL_DARK))
    p.append(path("M 86 60 L 112 66 L 112 88 L 86 88 Z", "none"))
    p.append(rect_fill(30, 36, 52, 8, 4, NEUTRAL_DARK))
    p.append(rect(30, 36, 52, 8, 4, "none", sw=4))
    p.append(line(34, 44, 34, 56, OUTLINE, sw=5))
    p.append(line(78, 44, 78, 56, OUTLINE, sw=5))
    p.append(rect_fill(10, 84, 18, 8, 3, NEUTRAL_MID))
    p.append(rect(10, 84, 18, 8, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 drilling-rig
def drilling_rig():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_path("M 34 100 L 64 20", v, w=8, ow=16))
    p.append(double_path("M 94 100 L 64 20", v, w=8, ow=16))
    p.append(line(44, 72, 84, 72, OUTLINE, sw=4))
    p.append(line(51, 52, 77, 52, OUTLINE, sw=4))
    p.append(line(58, 32, 70, 32, OUTLINE, sw=4))
    p.append(double_line(64, 30, 64, 96, NEUTRAL_DARK, w=6, ow=14))
    p.append(rect_fill(78, 78, 22, 18, 4, v))
    p.append(rect(78, 78, 22, 18, 4, "none", sw=4))
    p.append(rect_fill(20, 96, 88, 10, 4, NEUTRAL_DARK))
    p.append(rect(20, 96, 88, 10, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 oil-rig
def oil_rig():
    p = []
    p.append(rect_fill(16, 56, 96, 16, 6, NEUTRAL_DARK))
    p.append(rect(16, 56, 96, 16, 6, "none"))
    p.append(line(30, 72, 30, 104, OUTLINE, sw=6))
    p.append(line(98, 72, 98, 104, OUTLINE, sw=6))
    p.append(double_path("M 52 56 L 64 20", FAM["vermelho"][0], w=8, ow=18))
    p.append(double_path("M 76 56 L 64 20", FAM["vermelho"][0], w=8, ow=18))
    p.append(line(58, 40, 70, 40, OUTLINE, sw=4))
    # casinha na plataforma
    p.append(rect_fill(20, 42, 18, 14, 3, FAM["vermelho"][0]))
    p.append(rect(20, 42, 18, 14, 3, "none", sw=4))
    # guindaste com gancho
    p.append(double_line(86, 56, 106, 34, FAM["amarelo"][0], w=8, ow=18))
    p.append(line(106, 34, 106, 46, OUTLINE, sw=4))
    p.append(double_path("M 106 46 C 106 54 100 54 100 48", NEUTRAL_DARK, w=5, ow=12))
    p.append(path("M 12 112 Q 24 106 36 112 T 60 112 T 84 112 T 108 112", "none", sw=4, stroke=FAM["ciano"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 tanker-truck
def tanker_truck():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(12, 52, 72, 34, 17, c))
    p.append(rect_fill(16, 74, 64, 9, 4, cs))
    p.append(light_line(22, 60, 36, 56, cl, sw=8))
    p.append(rect(12, 52, 72, 34, 17, "none"))
    p.append(line(36, 54, 36, 84, OUTLINE, sw=4))
    p.append(line(60, 54, 60, 84, OUTLINE, sw=4))
    p.append(rect_fill(40, 46, 12, 6, 3, cs))
    p.append(rect(40, 46, 12, 6, 3, "none", sw=4))
    p += panel(86, 50, 28, 38, 8, c, cs, cl)
    p += win(92, 54, 14, 14, 4)
    p += wheels([32, 62, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 delivery-van
def delivery_van():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 16 88 L 16 50 Q 16 40 26 40 L 88 40 Q 96 40 102 46 L 112 62 Q 114 66 114 72 L 114 88 Z"
    p += shell(d, 16, 114, 40, b, bs, bl, lx=26, ly=48)
    p.append(polygon("88,46 96,46 106,60 88,60", FAM["ciano"][2], sw=4))
    p.append(line(64, 44, 64, 84, OUTLINE, sw=4))
    p.append(line(70, 64, 80, 64, OUTLINE, sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 mail-truck
def mail_truck():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += panel(14, 44, 100, 44, 8, v, vs, vl)
    p.append(rect_fill(30, 58, 34, 20, 3, WHITE))
    p.append(rect(30, 58, 34, 20, 3, "none", sw=4))
    p.append(polyline("30,58 47,70 64,58", OUTLINE, 4))
    p += win(88, 50, 16, 14, 4)
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 ice-cream-truck
def ice_cream_truck():
    r, rs, rl = FAM["rosa"]
    p = []
    p += panel(14, 44, 100, 44, 8, r, rs, rl)
    p.append(polygon("56,44 64,24 72,44", FAM["amarelo"][0]))
    p.append(circ_fill(64, 20, 9, WHITE))
    p.append(circ(64, 20, 9, "none", sw=4))
    p.append(rect_fill(20, 50, 44, 8, 3, WHITE))
    p.append(rect(20, 50, 44, 8, 3, "none", sw=4))
    p += win(24, 58, 36, 18, 4)
    p += win(76, 50, 26, 14, 4)
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 food-truck
def food_truck():
    o, os_, ol = FAM["laranja"]
    p = []
    p += panel(14, 44, 100, 44, 8, o, os_, ol)
    p.append(rect_fill(16, 46, 52, 10, 3, WHITE))
    p.append(rect(16, 46, 52, 10, 3, "none", sw=4))
    p.append(line(29, 46, 29, 56, OUTLINE, sw=4))
    p.append(line(42, 46, 42, 56, OUTLINE, sw=4))
    p.append(line(55, 46, 55, 56, OUTLINE, sw=4))
    p += win(20, 56, 44, 20, 4)
    p.append(rect_fill(76, 56, 26, 20, 3, WHITE))
    p.append(rect(76, 56, 26, 20, 3, "none", sw=4))
    p.append(line(81, 62, 97, 62, NEUTRAL_MID, sw=4))
    p.append(line(81, 69, 97, 69, NEUTRAL_MID, sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 moving-truck
def moving_truck():
    g, gs, gl = FAM["verde"]
    p = []
    p += panel(12, 32, 74, 56, 8, g, gs, gl)
    p.append(rect(20, 40, 58, 40, 4, "none", sw=4))
    p.append(line(49, 40, 49, 80, OUTLINE, sw=4))
    p += panel(86, 48, 28, 40, 8, g, gs, gl)
    p += win(92, 52, 14, 14, 4)
    p += wheels([30, 58, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 pickup-truck
def pickup_truck():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 14 88 L 14 62 L 56 62 L 64 42 L 94 42 L 102 62 L 114 66 Q 116 68 116 74 L 116 88 Z"
    p += shell(d, 14, 116, 42, b, bs, bl, lx=22, ly=66)
    p.append(polygon("68,58 72,46 88,46 94,58", FAM["ciano"][2], sw=4))
    p.append(line(18, 70, 52, 70, OUTLINE, sw=4))
    p.append(circ(110, 72, 4, FAM["amarelo"][2], sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 flatbed-truck
def flatbed_truck():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(12, 76, 72, 10, 4, g))
    p.append(rect(12, 76, 72, 10, 4, "none"))
    for (x, y) in [(30, 68), (44, 68), (37, 55)]:
        p.append(circ_fill(x, y, 7, NEUTRAL_MID))
        p.append(circ(x, y, 7, "none", sw=4))
        p.append(circ_fill(x, y, 3, OUTLINE))
    p += panel(84, 46, 30, 42, 8, g, gs, gl)
    p += win(90, 50, 14, 14, 4)
    p += wheels([32, 62, 100])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 trailer
def trailer():
    p = []
    p += panel(16, 40, 88, 44, 8, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(line(60, 44, 60, 80, OUTLINE, sw=4))
    p.append(line(16, 72, 12, 82, OUTLINE, sw=5))
    p.append(circ_fill(12, 84, 3, OUTLINE))
    p += wheels([52, 84])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 camper
def camper():
    g, gs, gl = FAM["verde"]
    p = []
    p += panel(12, 36, 62, 52, 8, g, gs, gl)
    p += win(22, 48, 18, 14, 4)
    p.append(line(48, 40, 48, 84, OUTLINE, sw=4))
    p.append(rect_fill(38, 30, 12, 6, 3, gs))
    p.append(rect(38, 30, 12, 6, 3, "none", sw=4))
    p += panel(74, 48, 36, 40, 8, g, gs, gl)
    p += win(80, 52, 14, 14, 4)
    p += wheels([34, 62, 96])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 caravan
def caravan():
    r, rs, rl = FAM["rosa"]
    p = []
    d = "M 16 88 L 16 56 Q 16 44 28 44 L 92 44 Q 104 44 104 56 L 104 88 Z"
    p += shell(d, 16, 104, 44, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE, lx=24, ly=50)
    p.append(rect_fill(16, 70, 88, 10, 4, r))
    p += win(28, 52, 18, 12, 4)
    p.append(rect_fill(60, 52, 16, 36, 4, rl))
    p.append(rect(60, 52, 16, 36, 4, "none", sw=4))
    p.append(line(16, 80, 12, 88, OUTLINE, sw=5))
    p += wheels([50, 82])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 rv
def rv():
    r, rs, rl = FAM["roxo"]
    p = []
    d = "M 14 88 L 14 48 Q 14 40 22 40 L 96 40 Q 104 40 108 46 L 114 60 L 114 88 Z"
    p += shell(d, 14, 114, 40, r, rs, rl, lx=24, ly=48)
    p.append(polygon("98,46 104,46 110,58 98,58", FAM["ciano"][2], sw=4))
    p += win(24, 50, 16, 12, 4)
    p += win(48, 50, 16, 12, 4)
    p.append(rect_fill(14, 70, 100, 8, 4, rl))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 school-bus
def school_bus():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += panel(12, 36, 104, 52, 8, a, a_s, a_l)
    for x in (20, 42, 64):
        p += win(x, 46, 16, 14, 4)
    p.append(rect_fill(88, 44, 24, 44, 4, a_l))
    p.append(rect(88, 44, 24, 44, 4, "none", sw=4))
    p += win(92, 48, 14, 12, 4)
    p.append(line(100, 64, 100, 88, OUTLINE, sw=4))
    p.append(rect_fill(12, 66, 104, 6, 3, OUTLINE))
    p.append(circ_fill(36, 31, 3, OUTLINE))
    p.append(circ_fill(92, 31, 3, OUTLINE))
    p += wheels([34, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 shuttle-bus
def shuttle_bus():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 14 88 L 14 52 Q 14 40 26 40 L 92 40 Q 104 40 108 48 L 114 60 L 114 88 Z"
    p += shell(d, 14, 114, 40, c, cs, cl, lx=24, ly=48)
    p += win(22, 48, 58, 16, 6)
    p.append(polygon("88,48 96,48 106,60 88,60", FAM["ciano"][2], sw=4))
    p.append(rect_fill(14, 70, 100, 8, 4, WHITE))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 double-decker
def double_decker():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += panel(16, 20, 96, 68, 8, v, vs, vl)
    for x in (24, 44, 64, 84):
        p += win(x, 30, 14, 12, 4)
        p += win(x, 54, 14, 12, 4)
    p.append(rect_fill(16, 48, 96, 4, 2, vl))
    p += wheels([38, 88])
    p.append(sp(16, 106, 6))
    return "".join(p)

# ---------------------------------------------------------------- 35 limousine
def limousine():
    p = []
    d = "M 12 88 L 12 66 Q 12 60 20 58 L 40 56 L 48 42 L 84 42 L 92 56 L 110 58 Q 116 60 116 66 L 116 88 Z"
    p += shell(d, 12, 116, 42, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT, lx=20, ly=64)
    p.append(polygon("52,54 56,46 70,46 72,54", FAM["ciano"][2], sw=4))
    p.append(polygon("76,54 78,46 86,46 88,54", FAM["ciano"][2], sw=4))
    p.append(line(12, 68, 116, 68, NEUTRAL_LIGHT, sw=4))
    p += wheels([34, 94])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 hearse
def hearse():
    p = []
    d = "M 12 88 L 12 48 L 96 48 Q 104 48 108 54 L 116 64 L 116 88 Z"
    p += shell(d, 12, 116, 48, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT, lx=20, ly=56)
    p += win(20, 54, 28, 16, 4)
    p += win(56, 54, 20, 14, 4)
    p.append(polygon("100,54 104,54 110,62 100,62", FAM["ciano"][2], sw=4))
    p.append(line(12, 70, 116, 70, NEUTRAL_LIGHT, sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 police-car
def police_car():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 14 88 L 16 66 Q 20 60 32 58 L 46 42 Q 50 38 58 38 L 80 38 Q 86 38 92 44 L 100 56 Q 112 58 114 64 L 114 88 Z"
    p += shell(d, 14, 114, 38, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT, lx=22, ly=64)
    p.append(rect_fill(14, 70, 100, 8, 4, b))
    p.append(rect_fill(54, 30, 14, 8, 3, FAM["vermelho"][0]))
    p.append(rect(54, 30, 14, 8, 3, "none", sw=4))
    p.append(rect_fill(70, 30, 14, 8, 3, b))
    p.append(rect(70, 30, 14, 8, 3, "none", sw=4))
    p.append(polygon("52,54 58,42 76,42 84,54", FAM["ciano"][2], sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 race-car
def race_car():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 12 86 L 16 68 Q 20 62 30 60 L 44 46 Q 48 42 56 42 L 76 42 Q 82 42 88 48 L 96 58 L 110 62 Q 116 64 116 72 L 116 86 Z"
    p += shell(d, 12, 116, 42, v, vs, vl, lx=20, ly=64, sh_y=72)
    p.append(rect_fill(10, 40, 20, 8, 3, v))
    p.append(rect(10, 40, 20, 8, 3, "none", sw=4))
    p.append(line(14, 48, 14, 66, OUTLINE, sw=5))
    p.append(line(24, 48, 24, 66, OUTLINE, sw=5))
    p.append(polygon("60,62 70,62 66,84 56,84", WHITE))
    p.append(polygon("52,54 58,46 74,46 82,54", FAM["ciano"][2], sw=4))
    p += wheels([34, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 formula-car
def formula_car():
    v, vs, vl = FAM["vermelho"]
    p = []
    # asa traseira maior
    p.append(rect_fill(10, 46, 20, 10, 3, v))
    p.append(rect(10, 46, 20, 10, 3, "none", sw=4))
    p.append(line(15, 56, 15, 74, OUTLINE, sw=5))
    p.append(line(25, 56, 25, 74, OUTLINE, sw=5))
    p += wheel(30, 90, 13)
    p += wheel(100, 88, 10)
    # corpo mais alto e encorpado
    d = "M 16 78 L 58 72 L 96 70 L 112 72 L 112 84 L 96 88 L 20 90 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(20, 80, 88, 8, 4, vs))
    p.append(path(d, "none"))
    p.append(circ_fill(62, 62, 10, WHITE))
    p.append(circ(62, 62, 10, "none", sw=4))
    p.append(path("M 55 62 A 10 10 0 0 1 69 62", "none", sw=4, stroke=v))
    p.append(rect_fill(100, 84, 16, 6, 3, v))
    p.append(rect(100, 84, 16, 6, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 jeep
def jeep():
    g, gs, gl = FAM["verde"]
    p = []
    p += panel(14, 58, 100, 30, 8, g, gs, gl)
    p += panel(22, 36, 56, 24, 6, g, gs, gl)
    p += win(28, 40, 44, 16, 4)
    p.append(line(50, 40, 50, 56, OUTLINE, sw=4))
    for x in (102, 107, 112):
        p.append(line(x, 64, x, 82, OUTLINE, sw=4))
    p += wheels([36, 92], r=12)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 convertible
def convertible():
    r, rs, rl = FAM["rosa"]
    p = []
    d = "M 12 88 L 14 66 Q 16 60 26 58 L 100 58 Q 110 60 112 66 L 114 88 Z"
    p += shell(d, 12, 114, 58, r, rs, rl, lx=20, ly=64)
    p.append(polygon("84,58 90,40 98,40 96,58", FAM["ciano"][2], sw=4))
    p.append(path_fill("M 38 58 Q 38 46 46 46 Q 54 46 54 58 Z", NEUTRAL_DARK))
    p.append(path("M 38 58 Q 38 46 46 46 Q 54 46 54 58 Z", "none", sw=4))
    p.append(path_fill("M 60 58 Q 60 46 68 46 Q 76 46 76 58 Z", NEUTRAL_DARK))
    p.append(path("M 60 58 Q 60 46 68 46 Q 76 46 76 58 Z", "none", sw=4))
    p.append(circ(108, 72, 4, FAM["amarelo"][2], sw=4))
    p += wheels([34, 90])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 coupe
def coupe():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 14 88 L 16 66 Q 20 60 32 58 L 46 42 Q 50 38 58 38 L 82 38 Q 88 38 94 44 L 102 56 Q 112 58 114 64 L 114 88 Z"
    p += shell(d, 14, 114, 38, b, bs, bl, lx=22, ly=64)
    p.append(polygon("52,54 58,42 78,42 88,54", FAM["ciano"][2], sw=4))
    p.append(line(64, 58, 64, 86, OUTLINE, sw=4))
    p.append(circ(110, 70, 4, FAM["amarelo"][2], sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 hatchback
def hatchback():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 14 88 L 14 64 Q 14 58 22 56 L 44 54 L 52 38 Q 54 34 60 34 L 82 34 Q 88 34 92 40 L 104 54 Q 112 56 114 62 L 114 88 Z"
    p += shell(d, 14, 114, 34, c, cs, cl, lx=22, ly=62)
    p.append(polygon("56,50 60,38 78,38 86,50", FAM["ciano"][2], sw=4))
    p.append(line(46, 56, 46, 86, OUTLINE, sw=4))
    p.append(circ(110, 70, 4, FAM["amarelo"][2], sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 sedan
def sedan():
    b, bs, bl = FAM["azul"]
    p = []
    d = "M 14 88 L 16 66 Q 20 60 32 58 L 46 42 Q 50 38 58 38 L 80 38 Q 86 38 92 44 L 100 56 Q 112 58 114 64 L 114 88 Z"
    p += shell(d, 14, 114, 38, b, bs, bl, lx=22, ly=64)
    p.append(polygon("52,54 58,42 76,42 84,54", FAM["ciano"][2], sw=4))
    p.append(line(64, 58, 64, 86, OUTLINE, sw=4))
    p.append(line(70, 64, 80, 64, OUTLINE, sw=4))
    p.append(circ(110, 70, 4, FAM["amarelo"][2], sw=4))
    p.append(rect_fill(14, 68, 6, 8, 2, FAM["vermelho"][0]))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 suv
def suv():
    g, gs, gl = FAM["verde"]
    p = []
    d = "M 14 88 L 14 60 Q 14 54 22 52 L 40 50 L 48 36 Q 50 32 56 32 L 86 32 Q 92 32 96 38 L 102 50 Q 112 52 114 58 L 114 88 Z"
    p += shell(d, 14, 114, 32, g, gs, gl, lx=22, ly=58)
    p.append(polygon("54,48 58,36 72,36 74,48", FAM["ciano"][2], sw=4))
    p.append(polygon("78,48 80,36 88,36 92,48", FAM["ciano"][2], sw=4))
    p.append(line(48, 30, 94, 30, OUTLINE, sw=5))
    p.append(line(52, 30, 52, 34, OUTLINE, sw=4))
    p.append(line(90, 30, 90, 34, OUTLINE, sw=4))
    p += wheels([36, 92], r=12)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 minivan
def minivan():
    r, rs, rl = FAM["roxo"]
    p = []
    d = "M 14 88 L 14 62 Q 14 56 22 54 L 42 52 L 50 36 Q 52 32 58 32 L 88 32 Q 94 32 98 38 L 106 52 Q 114 54 114 62 L 114 88 Z"
    p += shell(d, 14, 114, 32, r, rs, rl, lx=22, ly=60)
    p.append(polygon("54,48 58,36 92,36 100,48", FAM["ciano"][2], sw=4))
    p.append(line(84, 52, 84, 86, OUTLINE, sw=4))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 station-wagon
def station_wagon():
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 12 88 L 12 62 Q 12 56 20 54 L 44 52 L 52 38 Q 54 34 60 34 L 92 34 Q 98 34 102 40 L 108 52 L 114 54 Q 116 56 116 62 L 116 88 Z"
    p += shell(d, 12, 116, 34, o, os_, ol, lx=20, ly=60)
    p.append(polygon("58,50 62,38 76,38 80,50", FAM["ciano"][2], sw=4))
    p.append(polygon("84,50 86,38 94,38 100,50", FAM["ciano"][2], sw=4))
    p.append(line(54, 32, 98, 32, OUTLINE, sw=5))
    p += wheels([36, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 vintage-car
def vintage_car():
    p = []
    d = "M 16 86 L 18 70 Q 20 64 28 62 L 36 60 L 44 44 Q 46 40 52 40 L 76 40 Q 82 40 86 46 L 92 60 L 104 62 Q 112 64 112 72 L 112 86 Z"
    p += shell(d, 16, 112, 40, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT, lx=24, ly=66, sh_y=72)
    p.append(polygon("50,56 54,44 72,44 78,56", FAM["ciano"][2], sw=4))
    p.append(rect_fill(30, 80, 68, 6, 3, NEUTRAL_MID))
    p.append(circ(108, 66, 5, FAM["amarelo"][2], sw=4))
    p += wheels([36, 92], r=12, hub=WHITE)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 muscle-car
def muscle_car():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 12 88 L 14 68 Q 16 62 26 60 L 40 58 L 52 42 Q 56 38 62 38 L 84 38 Q 92 38 100 46 L 108 58 Q 114 60 114 68 L 114 88 Z"
    p += shell(d, 12, 114, 38, v, vs, vl, lx=20, ly=64)
    p.append(polygon("58,54 64,42 80,42 90,54", FAM["ciano"][2], sw=4))
    p.append(rect_fill(88, 54, 14, 8, 3, NEUTRAL_DARK))
    p.append(rect(88, 54, 14, 8, 3, "none", sw=4))
    p.append(rect_fill(14, 72, 100, 7, 3, WHITE))
    p += wheels([34, 92])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 golf-cart
def golf_cart():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(24, 30, 72, 8, 4, g))
    p.append(rect(24, 30, 72, 8, 4, "none", sw=4))
    p.append(line(28, 38, 28, 66, OUTLINE, sw=5))
    p.append(line(88, 38, 88, 66, OUTLINE, sw=5))
    p += panel(22, 66, 76, 22, 8, g, gs, gl)
    p.append(rect_fill(30, 56, 28, 10, 4, NEUTRAL_DARK))
    p.append(rect(30, 56, 28, 10, 4, "none", sw=4))
    p.append(line(76, 66, 86, 52, OUTLINE, sw=5))
    p.append(circ_fill(87, 50, 5, OUTLINE))
    p.append(rect_fill(96, 52, 14, 32, 5, WHITE))
    p.append(rect(96, 52, 14, 32, 5, "none", sw=4))
    p.append(line(100, 52, 96, 40, OUTLINE, sw=4))
    p.append(line(106, 52, 110, 40, OUTLINE, sw=4))
    p += wheels([38, 84], r=9)
    p.append(sp())
    return "".join(p)

WORK_VEHICLES = [
    ("excavator", excavator), ("bulldozer", bulldozer), ("crane", crane),
    ("crane-hook", crane_hook), ("dump-truck", dump_truck),
    ("cement-mixer", cement_mixer), ("forklift", forklift),
    ("tractor-trailer", tractor_trailer), ("tow-truck", tow_truck),
    ("garbage-truck", garbage_truck), ("street-sweeper", street_sweeper),
    ("snowplow", snowplow), ("road-roller", road_roller),
    ("backhoe", backhoe), ("loader", loader), ("grader", grader),
    ("paver", paver), ("drilling-rig", drilling_rig), ("oil-rig", oil_rig),
    ("tanker-truck", tanker_truck), ("delivery-van", delivery_van),
    ("mail-truck", mail_truck), ("ice-cream-truck", ice_cream_truck),
    ("food-truck", food_truck), ("moving-truck", moving_truck),
    ("pickup-truck", pickup_truck), ("flatbed-truck", flatbed_truck),
    ("trailer", trailer), ("camper", camper), ("caravan", caravan),
    ("rv", rv), ("school-bus", school_bus), ("shuttle-bus", shuttle_bus),
    ("double-decker", double_decker), ("limousine", limousine),
    ("hearse", hearse), ("police-car", police_car), ("race-car", race_car),
    ("formula-car", formula_car), ("jeep", jeep), ("convertible", convertible),
    ("coupe", coupe), ("hatchback", hatchback), ("sedan", sedan),
    ("suv", suv), ("minivan", minivan), ("station-wagon", station_wagon),
    ("vintage-car", vintage_car), ("muscle-car", muscle_car),
    ("golf-cart", golf_cart),
]

if __name__ == "__main__":
    assert len(WORK_VEHICLES) == 50, len(WORK_VEHICLES)
    for name, fn in WORK_VEHICLES:
        save(name, fn())
