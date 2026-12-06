#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de FESTAS E FERIADOS (source).
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO 100-112, conteúdo em 8-120.
Camadas: base sem traço -> sombra -> luz -> contorno (fill none) ->
detalhes -> 1 faísca amarela.
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *  # noqa: F401,F403

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)


def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print(f"AVISO {name}: já existe, NÃO sobrescrito")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def disc(cx, cy, r, fam):
    """Círculo apertado: base + sombra (calota) + luz + contorno."""
    base, sh, li = FAM[fam]
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r // 2, sh),
            light_line(cx - r + 12, cy - r + 22, cx - r + 28, cy - r + 8, li, sw=10),
            circ(cx, cy, r, "none")]


def heart_path(cx, cy, w, h):
    """Coração centrado em (cx, cy), largura w, altura h."""
    x0, x1 = cx - w // 2, cx + w // 2
    y0, y1 = cy - h // 2, cy + h // 2
    my = cy - h // 6
    return (f"M {cx} {y1} "
            f"C {x0 + 4} {cy + h // 4} {x0} {cy - h // 8} {x0} {y0 + h // 4} "
            f"C {x0} {y0} {cx - w // 6} {y0 - 2} {cx} {my} "
            f"C {cx + w // 6} {y0 - 2} {x1} {y0} {x1} {y0 + h // 4} "
            f"C {x1} {cy - h // 8} {x1 - 4} {cy + h // 4} {cx} {y1} Z")


# ---------------------------------------------------------------- 1 birthday-candle
def birthday_candle():
    r, rs, rl = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    d = "M 64 10 C 76 26 78 36 64 46 C 50 36 52 26 64 10 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 64 44 C 58 38 57 30 60 22 C 64 28 66 36 64 44 Z", a_l))
    p.append(path(d, "none"))
    p.append(line(64, 46, 64, 56, OUTLINE, sw=4))
    p.append(rect_fill(46, 56, 36, 56, 8, r))
    p.append(rect_fill(46, 96, 36, 16, 8, rs))
    p.append(light_line(54, 64, 54, 88, rl, sw=6))
    p.append(rect(46, 56, 36, 56, 8, "none"))
    p.append(line(46, 72, 82, 72, WHITE, sw=4))
    p.append(line(46, 86, 82, 86, WHITE, sw=4))
    p.append(spark(106, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 2 party-hat
def party_hat():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 64 14 L 110 106 H 18 Z", ro))
    p.append(path_fill("M 30 84 L 98 84 L 110 106 H 18 Z", ros))
    p.append(light_line(50, 34, 58, 48, rol, sw=6))
    p.append(path("M 64 14 L 110 106 H 18 Z", "none"))
    p.append(line(38, 62, 90, 62, WHITE, sw=4))
    p.append(line(28, 84, 100, 84, a, sw=6))
    p.append(circ_fill(64, 14, 10, a))
    p.append(circ(64, 14, 10, "none"))
    p.append(spark(108, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 3 confetti
def confetti():
    p = []
    p.append(polygon("30,24 40,34 30,44 20,34", FAM["rosa"][0]))
    p.append(polygon("92,20 102,30 92,40 82,30", FAM["amarelo"][0]))
    p.append(polygon("64,44 74,54 64,64 54,54", FAM["ciano"][0]))
    p.append(polygon("24,72 34,82 24,92 14,82", FAM["verde"][0]))
    p.append(polygon("100,72 110,82 100,92 90,82", FAM["roxo"][0]))
    p.append(polygon("52,88 62,98 52,108 42,98", FAM["laranja"][0]))
    p.append(circ_fill(64, 18, 7, FAM["vermelho"][0]))
    p.append(circ(64, 18, 7, "none"))
    p.append(circ_fill(112, 52, 7, FAM["azul"][0]))
    p.append(circ(112, 52, 7, "none"))
    p.append(line(18, 108, 34, 96, OUTLINE, sw=5))
    p.append(line(96, 108, 112, 96, FAM["vermelho"][0], sw=5))
    p.append(spark(104, 14, 8))
    return "".join(p)


# ---------------------------------------------------------------- 4 streamer
def streamer():
    ro, ros, rol = FAM["rosa"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 12 42 C 36 20 56 64 84 42 C 100 28 112 34 118 46",
                         ro, w=12, ow=22))
    p.append(double_path("M 12 86 C 40 64 64 106 92 84 C 104 74 114 78 118 88",
                         c, w=12, ow=22))
    p.append(spark(110, 16, 8))
    return "".join(p)


# ---------------------------------------------------------------- 5 balloon-bunch
def balloon_bunch():
    p = []
    for cx, cy, r, fam in ((38, 48, 22, "rosa"), (90, 48, 22, "ciano")):
        p.extend(disc(cx, cy, r, fam))
        p.append(polygon(f"{cx-7},{cy+r} {cx+7},{cy+r} {cx},{cy+r+9}", FAM[fam][0]))
    p.extend(disc(64, 34, 24, "amarelo"))
    p.append(polygon("57,58 71,58 64,67", FAM["amarelo"][0]))
    p.append(line(38, 78, 64, 112, OUTLINE, sw=4))
    p.append(line(90, 78, 64, 112, OUTLINE, sw=4))
    p.append(line(64, 67, 64, 112, OUTLINE, sw=4))
    p.append(spark(110, 16, 8))
    return "".join(p)


# ---------------------------------------------------------------- 6 present
def present():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(24, 62, 80, 52, 8, v))
    p.append(rect_fill(24, 98, 80, 16, 8, vs))
    p.append(light_line(32, 70, 32, 90, vl, sw=6))
    p.append(rect(24, 62, 80, 52, 8, "none"))
    p.append(rect_fill(16, 40, 96, 22, 8, b))
    p.append(rect_fill(16, 54, 96, 8, 6, bs))
    p.append(rect(16, 40, 96, 22, 8, "none"))
    p.append(rect_fill(58, 40, 12, 74, 4, a))
    p.append(f'<ellipse cx="44" cy="30" rx="17" ry="10" fill="{a}" stroke="{OUTLINE}" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<ellipse cx="84" cy="30" rx="17" ry="10" fill="{a}" stroke="{OUTLINE}" stroke-width="5" stroke-linecap="round"/>')
    p.append(circ_fill(64, 38, 8, a))
    p.append(circ(64, 38, 8, "none"))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 7 ribbon
def ribbon():
    ro, ros, rol = FAM["rosa"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 64 58 C 44 34 18 38 24 58 C 28 74 52 70 64 58 Z", ro))
    p.append(path_fill("M 64 58 C 84 34 110 38 104 58 C 100 74 76 70 64 58 Z", ro))
    p.append(path("M 64 58 C 44 34 18 38 24 58 C 28 74 52 70 64 58 Z", "none", sw=5))
    p.append(path("M 64 58 C 84 34 110 38 104 58 C 100 74 76 70 64 58 Z", "none", sw=5))
    p.append(polygon("58,66 50,108 66,100 64,66", v))
    p.append(polygon("70,66 78,108 62,100 64,66", FAM["laranja"][0]))
    p.append(circ_fill(64, 58, 10, v))
    p.append(circ(64, 58, 10, "none"))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 8 gift-bow
def gift_bow():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 64 60 C 40 28 12 32 18 60 C 22 82 50 76 64 60 Z", a))
    p.append(path_fill("M 64 60 C 88 28 116 32 110 60 C 106 82 78 76 64 60 Z", a))
    p.append(path("M 64 60 C 40 28 12 32 18 60 C 22 82 50 76 64 60 Z", "none", sw=5))
    p.append(path("M 64 60 C 88 28 116 32 110 60 C 106 82 78 76 64 60 Z", "none", sw=5))
    p.append(polygon("56,68 44,112 62,102 64,68", v))
    p.append(polygon("72,68 84,112 66,102 64,68", v))
    p.append(circ_fill(64, 60, 11, v))
    p.append(circ(64, 60, 11, "none"))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 9 fireworks
def fireworks():
    p = []
    cx, cy = 64, 58
    cols = [FAM["rosa"][0], FAM["amarelo"][0], FAM["ciano"][0],
            FAM["verde"][0], FAM["roxo"][0], FAM["laranja"][0],
            FAM["vermelho"][0], FAM["azul"][0]]
    import math as _m
    for i, col in enumerate(cols):
        ang = _m.radians(i * 45)
        x2 = round(cx + 40 * _m.cos(ang))
        y2 = round(cy + 40 * _m.sin(ang))
        x1 = round(cx + 14 * _m.cos(ang))
        y1 = round(cy + 14 * _m.sin(ang))
        p.append(line(x1, y1, x2, y2, col, sw=7))
        p.append(circ_fill(x2, y2, 6, col))
        p.append(circ(x2, y2, 6, "none", sw=4))
    p.append(circ_fill(cx, cy, 9, FAM["amarelo"][0]))
    p.append(circ(cx, cy, 9, "none"))
    p.append(line(64, 104, 64, 114, OUTLINE, sw=5))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 10 sparkler
def sparkler():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(30, 30, 44, 44, a, sw=6))
    p.append(line(86, 30, 72, 44, a, sw=6))
    p.append(line(20, 62, 38, 62, a, sw=6))
    p.append(line(78, 62, 96, 62, a, sw=6))
    p.append(path_fill(spark_path(58, 58, 30), a))
    p.append(path_fill("M 58 28 L 52 50 L 64 50 Z", a_l))
    p.append(path(spark_path(58, 58, 30), "none"))
    p.append(line(66, 82, 92, 112, OUTLINE, sw=8))
    p.append(line(66, 82, 92, 112, FAM["laranja"][0], sw=4))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 11 firecracker
def firecracker():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path("M 64 36 Q 72 22 84 18", "none", sw=5, stroke=OUTLINE))
    p.append(rect_fill(46, 36, 36, 68, 8, v))
    p.append(rect_fill(46, 88, 36, 16, 8, vs))
    p.append(light_line(54, 44, 54, 76, vl, sw=6))
    p.append(rect(46, 36, 36, 68, 8, "none"))
    p.append(line(46, 54, 82, 54, a, sw=5))
    p.append(line(46, 70, 82, 70, a, sw=5))
    p.append(rect_fill(42, 104, 44, 10, 5, NEUTRAL_DARK))
    p.append(rect(42, 104, 44, 10, 5, "none"))
    p.append(spark(90, 14, 9))
    return "".join(p)


# ---------------------------------------------------------------- 12 pinata
def pinata():
    ro, ros, rol = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(line(64, 10, 64, 22, OUTLINE, sw=5))
    p.append(rect_fill(44, 20, 11, 14, 3, FAM["amarelo"][0]))
    p.append(rect(44, 20, 11, 14, 3, "none", sw=4))
    p.append(rect_fill(58, 16, 11, 16, 3, FAM["ciano"][0]))
    p.append(rect(58, 16, 11, 16, 3, "none", sw=4))
    p.append(rect_fill(72, 20, 11, 14, 3, FAM["verde"][0]))
    p.append(rect(72, 20, 11, 14, 3, "none", sw=4))
    p.append(circ_fill(64, 68, 34, ro))
    p.append(shadow_cap_circle(64, 68, 34, 88, ros))
    p.append(light_line(40, 48, 52, 38, rol, sw=8))
    p.append(circ(64, 68, 34, "none"))
    p.append(line(36, 58, 92, 58, FAM["amarelo"][0], sw=5))
    p.append(line(32, 68, 96, 68, FAM["ciano"][0], sw=5))
    p.append(line(36, 78, 92, 78, FAM["verde"][0], sw=5))
    p.append(rect_fill(50, 100, 10, 12, 4, o))
    p.append(rect(50, 100, 10, 12, 4, "none"))
    p.append(rect_fill(68, 100, 10, 12, 4, o))
    p.append(rect(68, 100, 10, 12, 4, "none"))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 13 champagne
def champagne():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 56 16 H 72 V 34 C 72 44 84 50 84 66 V 104 "
         "A 8 8 0 0 1 76 112 H 52 A 8 8 0 0 1 44 112 V 66 "
         "C 44 50 56 44 56 34 Z")
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 44 92 V 104 A 8 8 0 0 0 52 112 H 76 A 8 8 0 0 0 84 104 V 92 Z", gs))
    p.append(light_line(52, 48, 52, 80, gl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(56, 16, 16, 20, 4, a))
    p.append(rect(56, 16, 16, 20, 4, "none"))
    p.append(rect_fill(58, 8, 12, 10, 4, FAM["laranja"][0]))
    p.append(rect(58, 8, 12, 10, 4, "none"))
    p.append(rect_fill(50, 68, 28, 20, 6, WHITE))
    p.append(rect(50, 68, 28, 20, 6, "none", sw=4))
    p.append(spark(104, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 14 toast
def _flute(cx, top, tilt):
    """Taça de espumante: taça + líquido + haste + base. tilt em graus."""
    p = []
    # taça levemente inclinada: desenha reta e usa polígono inclinado
    dx = tilt
    p.append(polygon(f"{cx-12+dx},{top} {cx+12+dx},{top} "
                     f"{cx+7},{top+38} {cx-7},{top+38}", "#A5EBF7"))
    p.append(polygon(f"{cx-10+dx},{top+10} {cx+10+dx},{top+10} "
                     f"{cx+6},{top+34} {cx-6},{top+34}", FAM["amarelo"][0]))
    p.append(line(cx, top + 38, cx - 2, top + 76, OUTLINE, sw=6))
    p.append(line(cx - 12, top + 76, cx + 8, top + 76, OUTLINE, sw=6))
    return "".join(p)


def toast():
    p = []
    p.append(_flute(42, 22, -4))
    p.append(_flute(86, 22, 4))
    p.append(spark(64, 14, 9))
    return "".join(p)


# ---------------------------------------------------------------- 15 noisemaker
def noisemaker():
    ro, ros, rol = FAM["rosa"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(14, 54, 46, 22, 11, ro))
    p.append(rect_fill(14, 66, 46, 10, 8, ros))
    p.append(light_line(22, 60, 38, 60, rol, sw=5))
    p.append(rect(14, 54, 46, 22, 11, "none"))
    p.append(rect_fill(8, 58, 10, 14, 5, FAM["laranja"][0]))
    p.append(rect(8, 58, 10, 14, 5, "none"))
    p.append(double_path("M 60 65 C 78 48 92 84 110 64", a, w=10, ow=20))
    p.append(circ_fill(110, 64, 6, FAM["vermelho"][0]))
    p.append(circ(110, 64, 6, "none", sw=4))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 16 party-popper
def party_popper():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 16, 64, 36, FAM["ciano"][0], sw=6))
    p.append(line(46, 22, 58, 36, FAM["rosa"][0], sw=6))
    p.append(line(82, 22, 70, 36, FAM["verde"][0], sw=6))
    p.append(polygon("64,10 70,20 64,30 58,20", a))
    p.append(polygon("36,26 42,36 36,46 30,36", FAM["roxo"][0]))
    p.append(polygon("92,26 98,36 92,46 86,36", FAM["laranja"][0]))
    p.append(polygon("48,52 80,52 70,38 58,38", a))
    p.append(polygon("48,52 80,52 70,38 58,38", "none", sw=5))
    p.append(rect_fill(44, 52, 40, 56, 8, v))
    p.append(rect_fill(44, 92, 40, 16, 8, vs))
    p.append(light_line(52, 60, 52, 84, vl, sw=6))
    p.append(rect(44, 52, 40, 56, 8, "none"))
    p.append(line(44, 70, 84, 70, a, sw=5))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 17 masquerade-mask
def masquerade_mask():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 14 54 C 30 36 52 42 64 54 C 76 42 98 36 114 54 "
         "C 106 76 84 84 64 76 C 44 84 22 76 14 54 Z")
    p = []
    p.append(path_fill(d, ro))
    p.append(path_fill("M 22 68 C 40 78 52 80 64 76 C 76 80 88 78 106 68 C 98 78 82 84 64 76 C 46 84 30 78 22 68 Z", ros))
    p.append(light_line(26, 48, 40, 44, rol, sw=5))
    p.append(path(d, "none"))
    p.append(f'<ellipse cx="42" cy="58" rx="12" ry="7" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4"/>')
    p.append(f'<ellipse cx="86" cy="58" rx="12" ry="7" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4"/>')
    p.append(line(96, 40, 106, 18, FAM["verde"][0], sw=5))
    p.append(line(100, 42, 112, 28, FAM["rosa"][0], sw=5))
    p.append(circ_fill(64, 66, 4, a))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 carnival-mask
def carnival_mask():
    g, gs, gl = FAM["verde"]
    d = ("M 12 58 C 26 38 50 44 64 58 C 78 44 102 38 116 58 "
         "C 110 82 86 90 64 82 C 42 90 18 82 12 58 Z")
    p = []
    p.append(f'<ellipse cx="46" cy="26" rx="9" ry="18" fill="{FAM["amarelo"][0]}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="64" cy="20" rx="9" ry="20" fill="{FAM["rosa"][0]}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="82" cy="26" rx="9" ry="18" fill="{FAM["ciano"][0]}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(path_fill(d, g))
    p.append(path_fill("M 20 72 C 38 82 52 86 64 82 C 76 86 90 82 108 72 C 100 84 82 90 64 82 C 46 90 28 84 20 72 Z", gs))
    p.append(light_line(24, 52, 38, 48, gl, sw=5))
    p.append(path(d, "none"))
    p.append(f'<ellipse cx="40" cy="62" rx="12" ry="7" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4"/>')
    p.append(f'<ellipse cx="88" cy="62" rx="12" ry="7" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4"/>')
    p.append(circ_fill(64, 72, 5, FAM["amarelo"][0]))
    p.append(circ_fill(28, 62, 4, FAM["rosa"][0]))
    p.append(circ_fill(100, 62, 4, FAM["rosa"][0]))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 christmas-tree
def christmas_tree():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 64 16 L 82 44 H 70 L 92 72 H 78 L 102 104 H 26 "
         "L 50 72 H 36 L 58 44 H 46 Z")
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 50 72 L 26 104 H 102 L 78 72 Z", gs))
    p.append(light_line(52, 30, 58, 42, gl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(56, 104, 16, 12, 4, FAM["laranja"][0]))
    p.append(rect(56, 104, 16, 12, 4, "none"))
    d_star, _ = star5_path(64, 16, 13, 5)
    p.append(path_fill(d_star, a))
    p.append(path(d_star, "none", sw=4))
    p.append(circ_fill(52, 62, 5, FAM["vermelho"][0]))
    p.append(circ_fill(76, 62, 5, FAM["vermelho"][0]))
    p.append(circ_fill(64, 88, 5, a))
    p.append(spark(108, 22, 8))
    return "".join(p)


# ---------------------------------------------------------------- 20 ornament
def ornament():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 10, 64, 26, OUTLINE, sw=4))
    p.append(rect_fill(56, 26, 16, 10, 4, a))
    p.append(rect(56, 26, 16, 10, 4, "none"))
    p.append(circ_fill(64, 70, 34, v))
    p.append(shadow_cap_circle(64, 70, 34, 90, vs))
    p.append(light_line(42, 50, 54, 40, vl, sw=8))
    p.append(circ(64, 70, 34, "none"))
    p.append(polyline("36,66 46,76 56,66 66,76 76,66 86,76 96,66", WHITE, 4))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 21 bauble
def bauble():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(64, 10, 64, 26, OUTLINE, sw=4))
    p.append(rect_fill(56, 26, 16, 10, 4, FAM["ciano"][0]))
    p.append(rect(56, 26, 16, 10, 4, "none"))
    p.append(circ_fill(64, 70, 32, b))
    p.append(shadow_cap_circle(64, 70, 32, 88, bs))
    p.append(light_line(44, 50, 54, 42, bl, sw=8))
    p.append(circ(64, 70, 32, "none"))
    p.append(rect_fill(36, 62, 56, 12, 6, WHITE))
    p.append(circ_fill(52, 84, 5, a))
    p.append(circ_fill(70, 84, 5, FAM["rosa"][0]))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 22 stocking
def stocking():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    d = ("M 42 12 H 86 V 62 C 86 74 96 78 104 84 C 110 90 106 104 "
         "94 106 H 58 A 16 16 0 0 1 42 90 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 58 106 A 16 16 0 0 0 42 90 V 84 H 58 C 58 96 70 106 82 106 Z", vs))
    p.append(light_line(50, 34, 50, 52, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(40, 12, 48, 18, 6, WHITE))
    p.append(rect(40, 12, 48, 18, 6, "none"))
    p.append(circ_fill(92, 88, 9, g))
    p.append(circ(92, 88, 9, "none", sw=4))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 23 candy-cane
def candy_cane():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_path("M 46 110 V 46 A 18 18 0 0 1 82 46", WHITE, w=18, ow=28))
    p.append(line(37, 84, 55, 96, v, sw=6))
    p.append(line(37, 64, 55, 76, v, sw=6))
    p.append(line(64, 28, 78, 40, v, sw=6))
    p.append(line(78, 30, 86, 44, v, sw=6))
    p.append(spark(104, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 24 gingerbread
def gingerbread():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(50, 62, 28, 76, o, w=11, ow=21))
    p.append(double_line(78, 62, 100, 76, o, w=11, ow=21))
    p.append(double_line(56, 86, 46, 108, o, w=11, ow=21))
    p.append(double_line(72, 86, 82, 108, o, w=11, ow=21))
    p.append(rect_fill(48, 52, 32, 38, 12, o))
    p.append(rect_fill(48, 78, 32, 12, 6, o_s))
    p.append(light_line(54, 58, 54, 70, o_l, sw=5))
    p.append(rect(48, 52, 32, 38, 12, "none"))
    p.append(circ_fill(64, 34, 17, o))
    p.append(shadow_cap_circle(64, 34, 17, 44, o_s))
    p.append(circ(64, 34, 17, "none"))
    p.append(circ_fill(58, 32, 3, OUTLINE))
    p.append(circ_fill(70, 32, 3, OUTLINE))
    p.append(path("M 58 40 Q 64 45 70 40", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(64, 62, 4, WHITE))
    p.append(circ_fill(64, 72, 4, WHITE))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 25 snow-globe
def snow_globe():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(circ_fill(64, 54, 40, "#A5EBF7"))
    p.append(shadow_cap_circle(64, 54, 40, 74, "#2BC4E0"))
    p.append(light_line(38, 34, 50, 24, WHITE, sw=8))
    p.append(circ(64, 54, 40, "none"))
    p.append(polygon("64,26 78,52 50,52", g))
    p.append(polygon("64,40 82,66 46,66", g))
    p.append(rect_fill(60, 66, 8, 10, 3, FAM["laranja"][0]))
    p.append(rect(60, 66, 8, 10, 3, "none", sw=4))
    p.append(circ_fill(44, 40, 3, WHITE))
    p.append(circ_fill(86, 44, 3, WHITE))
    p.append(circ_fill(82, 66, 3, WHITE))
    p.append(rect_fill(26, 92, 76, 20, 8, v))
    p.append(rect_fill(26, 104, 76, 8, 6, vs))
    p.append(rect(26, 92, 76, 20, 8, "none"))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 26 reindeer
def reindeer():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(48, 32, 32, 12, OUTLINE, sw=6))
    p.append(line(40, 22, 28, 20, OUTLINE, sw=5))
    p.append(line(44, 18, 36, 10, OUTLINE, sw=5))
    p.append(line(42, 20, 30, 14, OUTLINE, sw=5))
    p.append(line(80, 32, 96, 12, OUTLINE, sw=6))
    p.append(line(88, 22, 100, 20, OUTLINE, sw=5))
    p.append(line(84, 18, 92, 10, OUTLINE, sw=5))
    p.append(line(86, 20, 98, 14, OUTLINE, sw=5))
    p.append(f'<ellipse cx="36" cy="56" rx="9" ry="14" fill="{o}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="92" cy="56" rx="9" ry="14" fill="{o}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="64" cy="66" rx="27" ry="32" fill="{o}" stroke="{OUTLINE}" stroke-width="6"/>')
    p.append(f'<ellipse cx="64" cy="66" rx="27" ry="14" fill="{o_l}" />')
    p.append(f'<ellipse cx="64" cy="82" rx="15" ry="11" fill="#FFC9A3" stroke="{OUTLINE}" stroke-width="4"/>')
    p.append(circ_fill(64, 76, 7, v))
    p.append(circ(64, 76, 7, "none", sw=4))
    p.append(circ_fill(52, 58, 3, OUTLINE))
    p.append(circ_fill(76, 58, 3, OUTLINE))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 27 sleigh
def sleigh():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 18 58 H 82 V 38 A 6 6 0 0 1 88 32 H 96 A 6 6 0 0 1 102 38 "
         "V 58 H 106 L 98 84 A 10 10 0 0 1 88 92 H 42 A 24 24 0 0 1 18 68 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 18 78 A 24 24 0 0 0 42 92 H 88 A 10 10 0 0 0 98 84 L 96 78 H 18 Z", vs))
    p.append(light_line(28, 64, 44, 64, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(46, 42, 22, 16, 4, a))
    p.append(rect(46, 42, 22, 16, 4, "none", sw=4))
    p.append(line(57, 42, 57, 58, OUTLINE, sw=4))
    p.append(line(14, 106, 112, 106, OUTLINE, sw=6))
    p.append(line(30, 92, 30, 106, OUTLINE, sw=5))
    p.append(line(92, 92, 92, 106, OUTLINE, sw=5))
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 28 santa
def santa():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(64, 68, 34, "#FFC2DD"))
    p.append(path_fill("M 34 66 A 30 30 0 0 0 94 66 C 94 88 80 106 64 106 "
                       "C 48 106 34 88 34 66 Z", WHITE))
    p.append(light_line(42, 46, 52, 40, WHITE, sw=6))
    p.append(circ(64, 68, 34, "none"))
    p.append(path("M 34 66 A 30 30 0 0 0 94 66", "none", sw=4))
    p.append(polygon("40,46 64,12 100,42 88,50 52,50", v))
    p.append(rect_fill(36, 42, 58, 12, 6, WHITE))
    p.append(rect(36, 42, 58, 12, 6, "none"))
    p.append(circ_fill(98, 34, 8, WHITE))
    p.append(circ(98, 34, 8, "none", sw=4))
    p.append(circ_fill(52, 62, 3, OUTLINE))
    p.append(circ_fill(76, 62, 3, OUTLINE))
    p.append(circ_fill(64, 70, 6, FAM["rosa"][0]))
    p.append(circ(64, 70, 6, "none", sw=4))
    p.append(path("M 56 84 Q 64 90 72 84", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 29 santa-hat
def santa_hat():
    v, vs, vl = FAM["vermelho"]
    d = ("M 20 84 C 30 50 52 30 78 26 C 96 24 108 34 110 44 "
         "C 100 40 88 44 80 52 C 66 66 44 74 20 84 Z")
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 20 84 C 44 74 66 66 80 52 C 76 66 60 78 40 86 Z", vs))
    p.append(light_line(34, 62, 46, 50, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(16, 82, 90, 18, 9, WHITE))
    p.append(rect(16, 82, 90, 18, 9, "none"))
    p.append(circ_fill(108, 42, 10, WHITE))
    p.append(circ(108, 42, 10, "none"))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 elf-hat
def elf_hat():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 24 88 C 34 52 56 30 84 26 L 104 38 C 86 42 72 58 62 88 Z")
    p = []
    p.append(path_fill(d, g))
    p.append(path_fill("M 24 88 C 44 84 54 86 62 88 L 62 74 C 48 78 34 82 24 88 Z", gs))
    p.append(light_line(36, 62, 48, 50, gl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(20, 86, 88, 16, 8, a))
    p.append(rect(20, 86, 88, 16, 8, "none"))
    p.append(circ_fill(104, 38, 8, a))
    p.append(circ(104, 38, 8, "none", sw=4))
    p.append(spark(112, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 easter-egg
def easter_egg():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    d = ("M 64 12 C 84 34 94 56 94 78 A 30 30 0 0 1 34 78 "
         "C 34 56 44 34 64 12 Z")
    p = []
    p.append(path_fill(d, ro))
    p.append(path_fill("M 34 78 A 30 30 0 0 0 94 78 L 90 92 A 30 30 0 0 1 38 92 Z", ros))
    p.append(light_line(50, 28, 56, 42, rol, sw=6))
    p.append(path(d, "none"))
    p.append(polyline("38,58 48,68 58,58 68,68 78,58 88,68", WHITE, 4))
    p.append(circ_fill(52, 84, 5, a))
    p.append(circ_fill(72, 84, 5, FAM["ciano"][0]))
    p.append(circ_fill(62, 36, 5, FAM["rosa"][0]))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 32 easter-bunny
def easter_bunny():
    ro, ros, rol = FAM["rosa"]
    p = []
    p.append(f'<ellipse cx="46" cy="28" rx="11" ry="22" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="46" cy="30" rx="5" ry="13" fill="{ro}"/>')
    p.append(f'<ellipse cx="82" cy="28" rx="11" ry="22" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="82" cy="30" rx="5" ry="13" fill="{ro}"/>')
    p.append(circ_fill(64, 74, 30, WHITE))
    p.append(shadow_cap_circle(64, 74, 30, 92, NEUTRAL_MID))
    p.append(light_line(42, 56, 52, 48, WHITE, sw=6))
    p.append(circ(64, 74, 30, "none"))
    p.append(circ_fill(54, 70, 3, OUTLINE))
    p.append(circ_fill(74, 70, 3, OUTLINE))
    p.append(polygon("58,80 70,80 64,88", ro))
    p.append(line(30, 84, 48, 86, OUTLINE, sw=4))
    p.append(line(80, 86, 98, 84, OUTLINE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 33 jack-o-lantern
def jack_o_lantern():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(f'<ellipse cx="64" cy="72" rx="42" ry="34" fill="{o}" stroke="{OUTLINE}" stroke-width="6"/>')
    p.append(path("M 64 38 C 58 56 58 88 64 106", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 40 42 C 34 60 34 86 40 102", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 88 42 C 94 60 94 86 88 102", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(58, 26, 12, 16, 4, g))
    p.append(rect(58, 26, 12, 16, 4, "none"))
    p.append(polygon("44,58 56,58 50,70", OUTLINE))
    p.append(polygon("72,58 84,58 78,70", OUTLINE))
    p.append(path_fill("M 40 80 L 48 88 L 56 80 L 64 88 L 72 80 L 80 88 L 88 80 L 88 88 L 40 88 Z", OUTLINE))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 34 witch-hat
def witch_hat():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 64 12 C 74 34 84 52 96 66 L 32 66 C 44 52 54 34 64 12 Z"
    p = []
    p.append(path_fill(d, ro))
    p.append(path_fill("M 40 54 L 88 54 L 96 66 L 32 66 Z", ros))
    p.append(light_line(52, 28, 58, 40, rol, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("40,54 88,54 92,66 36,66", a))
    p.append(rect_fill(58, 54, 12, 12, 3, OUTLINE))
    p.append(f'<ellipse cx="64" cy="72" rx="48" ry="13" fill="{ros}" stroke="{OUTLINE}" stroke-width="6"/>')
    p.append(spark(110, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 35 cauldron
def cauldron():
    g, gs, gl = FAM["verde"]
    d = "M 30 52 H 98 C 98 82 84 104 64 104 C 44 104 30 82 30 52 Z"
    p = []
    p.append(path_fill(d, OUTLINE))
    p.append(f'<ellipse cx="64" cy="52" rx="34" ry="9" fill="{g}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(circ_fill(52, 38, 6, g))
    p.append(circ(52, 38, 6, "none", sw=4))
    p.append(circ_fill(74, 32, 5, g))
    p.append(circ(74, 32, 5, "none", sw=4))
    p.append(circ_fill(64, 24, 4, g))
    p.append(circ(64, 24, 4, "none", sw=4))
    p.append(path(d, "none"))
    p.append(rect_fill(44, 104, 10, 10, 4, NEUTRAL_DARK))
    p.append(rect(44, 104, 10, 10, 4, "none", sw=4))
    p.append(rect_fill(74, 104, 10, 10, 4, NEUTRAL_DARK))
    p.append(rect(74, 104, 10, 10, 4, "none", sw=4))
    p.append(line(28, 62, 40, 62, NEUTRAL_MID, sw=4))
    p.append(spark(106, 16, 8))
    return "".join(p)


# ---------------------------------------------------------------- 36 witch-broom
def witch_broom():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(26, 18, 76, 84, o, w=10, ow=20))
    p.append(polygon("76,84 112,94 104,116 68,104", a))
    p.append(polygon("76,84 112,94 104,116 68,104", "none", sw=5))
    p.append(line(84, 88, 96, 108, OUTLINE, sw=4))
    p.append(line(92, 90, 100, 104, OUTLINE, sw=4))
    p.append(line(74, 92, 86, 110, OUTLINE, sw=4))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 37 black-cat
def black_cat():
    g, gs, gl = FAM["verde"]
    ro, ros, rol = FAM["rosa"]
    p = []
    p.append(polygon("40,44 36,16 58,32", OUTLINE))
    p.append(polygon("88,44 92,16 70,32", OUTLINE))
    p.append(polygon("42,36 40,24 50,30", ro))
    p.append(polygon("86,36 88,24 78,30", ro))
    p.append(circ_fill(64, 66, 32, OUTLINE))
    p.append(circ(64, 66, 32, "none", sw=5))
    p.append(f'<ellipse cx="52" cy="62" rx="7" ry="5" fill="{g}"/>')
    p.append(f'<ellipse cx="76" cy="62" rx="7" ry="5" fill="{g}"/>')
    p.append(line(52, 57, 52, 67, OUTLINE, sw=4))
    p.append(line(76, 57, 76, 67, OUTLINE, sw=4))
    p.append(polygon("58,76 70,76 64,83", ro))
    p.append(line(24, 74, 44, 78, WHITE, sw=4))
    p.append(line(84, 78, 104, 74, WHITE, sw=4))
    p.append(line(24, 84, 44, 82, WHITE, sw=4))
    p.append(line(84, 82, 104, 84, WHITE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 38 haunted-house
def haunted_house():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(104, 20, 11, a))
    p.append(circ(104, 20, 11, "none", sw=4))
    p.append(rect_fill(30, 58, 68, 52, 6, "#7447D6"))
    p.append(rect_fill(30, 94, 68, 16, 6, "#5B7CFA"))
    p.append(rect(30, 58, 68, 52, 6, "none"))
    p.append(polygon("20,60 64,26 108,60", OUTLINE))
    p.append(rect_fill(40, 70, 13, 14, 3, a))
    p.append(rect(40, 70, 13, 14, 3, "none", sw=4))
    p.append(rect_fill(75, 70, 13, 14, 3, a))
    p.append(rect(75, 70, 13, 14, 3, "none", sw=4))
    p.append(rect_fill(57, 84, 14, 26, 6, OUTLINE))
    p.append(line(20, 44, 30, 30, OUTLINE, sw=4))
    p.append(line(26, 38, 18, 34, OUTLINE, sw=4))
    p.append(spark(16, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 tombstone
def tombstone():
    g, gs, gl = FAM["verde"]
    d = "M 40 112 V 52 A 24 24 0 0 1 88 52 V 112 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 40 96 H 88 V 112 H 40 Z", NEUTRAL_DARK))
    p.append(light_line(48, 40, 56, 32, NEUTRAL_LIGHT, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(58, 56, 12, 28, 4, OUTLINE))
    p.append(rect_fill(48, 64, 32, 10, 4, OUTLINE))
    p.append(line(20, 112, 36, 100, g, sw=5))
    p.append(line(108, 112, 92, 100, g, sw=5))
    p.append(line(64, 112, 64, 100, g, sw=5))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 40 coffin
def coffin():
    d = "M 48 12 H 80 L 92 40 L 84 116 H 44 L 36 40 Z"
    p = []
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path_fill("M 44 96 L 36 40 L 40 28 L 88 28 L 92 40 L 84 96 Z", NEUTRAL_MID))
    p.append(light_line(52, 24, 58, 36, NEUTRAL_LIGHT, sw=5))
    p.append(path(d, "none"))
    p.append(line(64, 48, 64, 74, WHITE, sw=6))
    p.append(line(52, 60, 76, 60, WHITE, sw=6))
    p.append(spark(106, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 41 spider-web
def spider_web():
    p = []
    p.append(circ_fill(58, 58, 44, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(58, 58, 44, 78, NEUTRAL_MID))
    p.append(circ(58, 58, 44, "none"))
    import math as _m
    for i in range(6):
        ang = _m.radians(i * 30)
        x2 = round(58 + 42 * _m.cos(ang))
        y2 = round(58 + 42 * _m.sin(ang))
        p.append(line(58, 58, x2, y2, OUTLINE, sw=4))
    for r in (14, 26, 38):
        p.append(path(f"M {58-r} 58 A {r} {r} 0 0 1 {58+r} 58", "none", sw=4, stroke=OUTLINE))
        p.append(path(f"M {58-r} 58 A {r} {r} 0 0 0 {58+r} 58", "none", sw=4, stroke=OUTLINE))
    p.append(line(96, 84, 106, 100, OUTLINE, sw=4))
    p.append(circ_fill(108, 104, 9, OUTLINE))
    p.append(line(100, 100, 92, 94, OUTLINE, sw=4))
    p.append(line(116, 100, 116, 92, OUTLINE, sw=4))
    p.append(line(100, 110, 94, 114, OUTLINE, sw=4))
    p.append(line(116, 110, 120, 114, OUTLINE, sw=4))
    p.append(spark(108, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 candy-bucket
def candy_bucket():
    o, o_s, o_l = FAM["laranja"]
    d = "M 34 54 H 94 L 88 106 A 8 8 0 0 1 80 112 H 48 A 8 8 0 0 1 40 106 Z"
    p = []
    p.append(circ_fill(48, 44, 9, FAM["amarelo"][0]))
    p.append(circ(48, 44, 9, "none", sw=4))
    p.append(circ_fill(64, 40, 9, FAM["rosa"][0]))
    p.append(circ(64, 40, 9, "none", sw=4))
    p.append(circ_fill(80, 44, 9, FAM["ciano"][0]))
    p.append(circ(80, 44, 9, "none", sw=4))
    p.append(path("M 34 54 A 30 30 0 0 1 94 54", "none", sw=6, stroke=OUTLINE))
    p.append(path_fill(d, o))
    p.append(path_fill("M 40 96 L 88 96 L 88 106 A 8 8 0 0 1 80 112 H 48 A 8 8 0 0 1 40 106 Z", o_s))
    p.append(light_line(42, 62, 42, 84, o_l, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("52,66 60,66 56,74", OUTLINE))
    p.append(polygon("68,66 76,66 72,74", OUTLINE))
    p.append(path("M 52 84 Q 64 92 76 84", "none", sw=4, stroke=OUTLINE))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 43 trick-or-treat
def trick_or_treat():
    ro, ros, rol = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    d = "M 40 46 L 88 46 L 96 106 A 8 8 0 0 1 88 114 H 40 A 8 8 0 0 1 32 106 Z"
    p = []
    p.append(polygon("40,30 50,24 50,38", FAM["ciano"][0]))
    p.append(rect_fill(50, 26, 28, 12, 5, FAM["ciano"][0]))
    p.append(rect(50, 26, 28, 12, 5, "none", sw=4))
    p.append(polygon("78,24 88,30 78,38", FAM["ciano"][0]))
    p.append(line(54, 32, 74, 32, WHITE, sw=4))
    p.append(path_fill(d, ro))
    p.append(path_fill("M 32 96 L 96 96 L 96 106 A 8 8 0 0 1 88 114 H 40 A 8 8 0 0 1 32 106 Z", ros))
    p.append(light_line(40, 56, 40, 84, rol, sw=6))
    p.append(path(d, "none"))
    p.append(circ_fill(52, 66, 6, a))
    p.append(circ_fill(72, 66, 6, WHITE))
    p.append(circ_fill(62, 84, 6, FAM["laranja"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 44 valentine-heart
def valentine_heart():
    v, vs, vl = FAM["vermelho"]
    ro, ros, rol = FAM["rosa"]
    d = heart_path(64, 62, 92, 84)
    p = []
    p.append(path_fill(d, v))
    p.append(path_fill("M 64 104 C 40 86 24 70 20 52 C 30 74 46 92 64 104 Z", vs))
    p.append(light_line(34, 42, 46, 30, vl, sw=7))
    p.append(path(d, "none"))
    d2 = heart_path(90, 30, 26, 24)
    p.append(path_fill(d2, ro))
    p.append(path(d2, "none", sw=4))
    p.append(spark(110, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 45 cupid
def cupid():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(f'<ellipse cx="30" cy="50" rx="19" ry="11" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(f'<ellipse cx="98" cy="50" rx="19" ry="11" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="5"/>')
    d = heart_path(64, 64, 64, 58)
    p.append(path_fill(d, v))
    p.append(light_line(44, 52, 52, 44, vl, sw=6))
    p.append(path(d, "none"))
    p.append(line(22, 100, 96, 34, OUTLINE, sw=7))
    p.append(line(22, 100, 96, 34, a, sw=4))
    p.append(polygon("96,22 112,34 94,42", a))
    p.append(spark(110, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 bouquet
def bouquet():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(line(52, 52, 62, 92, OUTLINE, sw=5))
    p.append(line(76, 52, 66, 92, OUTLINE, sw=5))
    p.append(line(64, 44, 64, 92, OUTLINE, sw=5))
    p.append(circ_fill(44, 36, 16, FAM["rosa"][0]))
    p.append(circ(44, 36, 16, "none"))
    p.append(circ_fill(44, 36, 6, FAM["amarelo"][0]))
    p.append(circ(44, 36, 6, "none", sw=4))
    p.append(circ_fill(84, 36, 16, FAM["amarelo"][0]))
    p.append(circ(84, 36, 16, "none"))
    p.append(circ_fill(84, 36, 6, FAM["vermelho"][0]))
    p.append(circ(84, 36, 6, "none", sw=4))
    p.append(circ_fill(64, 26, 16, FAM["vermelho"][0]))
    p.append(circ(64, 26, 16, "none"))
    p.append(circ_fill(64, 26, 6, WHITE))
    p.append(circ(64, 26, 6, "none", sw=4))
    p.append(polygon("40,66 88,66 72,112 56,112", g))
    p.append(polygon("40,66 88,66 72,112 56,112", "none", sw=5))
    p.append(circ_fill(64, 70, 7, FAM["rosa"][0]))
    p.append(circ(64, 70, 7, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- 47 wedding-ring
def wedding_ring():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ(48, 72, 24, "none", sw=17, stroke=OUTLINE))
    p.append(circ(48, 72, 24, "none", sw=10, stroke=a))
    p.append(circ(80, 72, 24, "none", sw=17, stroke=OUTLINE))
    p.append(circ(80, 72, 24, "none", sw=10, stroke=a))
    p.append(polygon("48,18 60,30 48,42 36,30", "#A5EBF7"))
    p.append(line(48, 42, 48, 50, OUTLINE, sw=4))
    p.append(spark(104, 20, 9))
    return "".join(p)


# ---------------------------------------------------------------- 48 wedding-dress
def wedding_dress():
    ro, ros, rol = FAM["rosa"]
    p = []
    p.append(path_fill("M 54 16 H 74 L 78 44 H 50 Z", WHITE))
    p.append(path("M 54 16 H 74 L 78 44 H 50 Z", "none"))
    p.append(path("M 56 16 Q 64 22 72 16", "none", sw=4, stroke=OUTLINE))
    p.append(path_fill("M 50 44 H 78 C 86 68 96 90 102 106 A 8 8 0 0 1 94 112 "
                       "H 34 A 8 8 0 0 1 26 106 C 32 90 42 68 50 44 Z", WHITE))
    p.append(path("M 50 44 H 78 C 86 68 96 90 102 106 A 8 8 0 0 1 94 112 "
                  "H 34 A 8 8 0 0 1 26 106 C 32 90 42 68 50 44 Z", "none"))
    p.append(line(58, 52, 52, 102, OUTLINE, sw=4))
    p.append(line(70, 52, 76, 102, OUTLINE, sw=4))
    p.append(rect_fill(46, 42, 36, 9, 4, ro))
    p.append(rect(46, 42, 36, 9, 4, "none", sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 49 wedding-cake
def wedding_cake():
    ro, ros, rol = FAM["rosa"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(f'<ellipse cx="64" cy="110" rx="46" ry="8" fill="{NEUTRAL_MID}" stroke="{OUTLINE}" stroke-width="5"/>')
    p.append(rect_fill(36, 88, 56, 20, 6, WHITE))
    p.append(rect(36, 88, 56, 20, 6, "none"))
    p.append(rect_fill(44, 66, 40, 20, 6, WHITE))
    p.append(rect(44, 66, 40, 20, 6, "none"))
    p.append(rect_fill(52, 44, 24, 20, 6, WHITE))
    p.append(rect(52, 44, 24, 20, 6, "none"))
    p.append(rect_fill(36, 88, 56, 7, 3, ro))
    p.append(rect_fill(44, 66, 40, 7, 3, ro))
    p.append(rect_fill(52, 44, 24, 7, 3, ro))
    d1 = heart_path(56, 34, 16, 15)
    p.append(path_fill(d1, v))
    p.append(path(d1, "none", sw=4))
    d2 = heart_path(72, 34, 16, 15)
    p.append(path_fill(d2, ro))
    p.append(path(d2, "none", sw=4))
    p.append(circ_fill(52, 98, 4, FAM["amarelo"][0]))
    p.append(circ_fill(76, 98, 4, FAM["ciano"][0]))
    p.append(circ_fill(64, 76, 4, FAM["verde"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)


# ---------------------------------------------------------------- 50 champagne-glasses
def champagne_glasses():
    p = []
    for cx, top in ((44, 20), (84, 14)):
        p.append(polygon(f"{cx-12},{top} {cx+12},{top} {cx+7},{top+38} {cx-7},{top+38}", "#A5EBF7"))
        p.append(polygon(f"{cx-10},{top+10} {cx+10},{top+10} {cx+6},{top+34} {cx-6},{top+34}", FAM["amarelo"][0]))
        p.append(line(cx, top + 38, cx, top + 76, OUTLINE, sw=6))
        p.append(line(cx - 12, top + 76, cx + 12, top + 76, OUTLINE, sw=6))
    p.append(spark(108, 16, 8))
    return "".join(p)


ICONS = [
    ("birthday-candle", birthday_candle),
    ("party-hat", party_hat),
    ("confetti", confetti),
    ("streamer", streamer),
    ("balloon-bunch", balloon_bunch),
    ("present", present),
    ("ribbon", ribbon),
    ("gift-bow", gift_bow),
    ("fireworks", fireworks),
    ("sparkler", sparkler),
    ("firecracker", firecracker),
    ("pinata", pinata),
    ("champagne", champagne),
    ("toast", toast),
    ("noisemaker", noisemaker),
    ("party-popper", party_popper),
    ("masquerade-mask", masquerade_mask),
    ("carnival-mask", carnival_mask),
    ("christmas-tree", christmas_tree),
    ("ornament", ornament),
    ("bauble", bauble),
    ("stocking", stocking),
    ("candy-cane", candy_cane),
    ("gingerbread", gingerbread),
    ("snow-globe", snow_globe),
    ("reindeer", reindeer),
    ("sleigh", sleigh),
    ("santa", santa),
    ("santa-hat", santa_hat),
    ("elf-hat", elf_hat),
    ("easter-egg", easter_egg),
    ("easter-bunny", easter_bunny),
    ("jack-o-lantern", jack_o_lantern),
    ("witch-hat", witch_hat),
    ("cauldron", cauldron),
    ("witch-broom", witch_broom),
    ("black-cat", black_cat),
    ("haunted-house", haunted_house),
    ("tombstone", tombstone),
    ("coffin", coffin),
    ("spider-web", spider_web),
    ("candy-bucket", candy_bucket),
    ("trick-or-treat", trick_or_treat),
    ("valentine-heart", valentine_heart),
    ("cupid", cupid),
    ("bouquet", bouquet),
    ("wedding-ring", wedding_ring),
    ("wedding-dress", wedding_dress),
    ("wedding-cake", wedding_cake),
    ("champagne-glasses", champagne_glasses),
]

if __name__ == "__main__":
    for name, fn in ICONS:
        save(name, fn())
