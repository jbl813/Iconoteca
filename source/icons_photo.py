#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de FOTOGRAFIA E CINEMA (Expansão 2, source,
estilo Lineal Color). Derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado
100-112. Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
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

def ellipse(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def card(x, y, w, h, base, shadow, light, rx=10):
    """Retângulo: base, faixa de sombra inferior, luz, contorno."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x, y + h - 18, w, 18, rx, shadow),
            light_line(x + 8, y + 8, x + 24, y + 8, light, sw=8),
            rect(x, y, w, h, rx, "none")]

def disc(cx, cy, r, base, shadow, light):
    """Disco: base, calota de sombra, luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

# ---------------------------------------------------------------- 1 photo
def photo():
    p = []
    p += card(14, 20, 100, 88, WHITE, NEUTRAL_MID, NEUTRAL_MID)
    p.append(rect_fill(22, 28, 84, 54, 6, FAM["ciano"][2]))
    p.append(rect(22, 28, 84, 54, 6, "none", sw=4))
    p.append(circ_fill(40, 44, 7, FAM["amarelo"][0]))
    p.append(circ(40, 44, 7, "none", sw=4))
    p.append(polygon("22,82 40,56 56,82", FAM["verde"][0], sw=4))
    p.append(polygon("50,82 66,58 106,82", FAM["verde"][1], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 photo-frame
def photo_frame():
    a, a_s, a_l = FAM["azul"]
    p = []
    p += card(12, 18, 104, 92, a, a_s, a_l)
    p.append(rect_fill(26, 32, 76, 64, 6, WHITE))
    p.append(rect(26, 32, 76, 64, 6, "none", sw=4))
    p.append(circ_fill(44, 46, 6, FAM["amarelo"][0]))
    p.append(polygon("26,96 44,70 60,96", FAM["verde"][0], sw=4))
    p.append(polygon("54,96 70,72 102,96", FAM["verde"][1], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 photo-album
def photo_album():
    r, rs, rl = FAM["roxo"]
    p = []
    p += card(14, 16, 100, 96, r, rs, rl)
    p.append(line(28, 18, 28, 110, rs, sw=4))
    p.append(rect_fill(40, 28, 62, 44, 6, WHITE))
    p.append(rect(40, 28, 62, 44, 6, "none", sw=4))
    p.append(circ_fill(54, 42, 5, FAM["amarelo"][0]))
    p.append(polygon("40,72 54,54 66,72", FAM["verde"][0], sw=4))
    p.append(polygon("62,72 74,58 102,72", FAM["verde"][1], sw=4))
    p.append(line(40, 86, 102, 86, WHITE, sw=4))
    p.append(line(40, 96, 88, 96, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 photo-print
def photo_print():
    p = []
    p.append(rect_fill(40, 12, 48, 32, 6, WHITE))
    p.append(rect(40, 12, 48, 32, 6, "none", sw=4))
    p += card(14, 44, 100, 44, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(line(26, 58, 102, 58, OUTLINE, sw=4))
    p.append(circ_fill(104, 52, 4, FAM["verde"][0]))
    p.append(rect_fill(34, 80, 60, 32, 6, WHITE))
    p.append(rect(34, 80, 60, 32, 6, "none", sw=4))
    p.append(circ_fill(78, 92, 5, FAM["amarelo"][0]))
    p.append(polygon("34,112 50,92 64,112", FAM["verde"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 polaroid
def polaroid():
    p = []
    p += card(18, 12, 92, 104, WHITE, NEUTRAL_MID, NEUTRAL_MID)
    p.append(rect_fill(26, 20, 76, 62, 4, FAM["azul"][0]))
    p.append(rect(26, 20, 76, 62, 4, "none", sw=4))
    p.append(circ_fill(44, 36, 7, FAM["amarelo"][0]))
    p.append(polygon("26,82 44,58 60,82", FAM["verde"][0], sw=4))
    p.append(polygon("54,82 70,60 102,82", FAM["verde"][1], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 polaroid-camera
def polaroid_camera():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(20, 34, 16, 10, 4, FAM["vermelho"][0]))
    p.append(rect(20, 34, 16, 10, 4, "none", sw=4))
    p += card(14, 42, 100, 54, a, a_s, a_l)
    p.append(rect_fill(24, 50, 16, 12, 4, OUTLINE))
    p.append(rect_fill(90, 50, 14, 12, 4, WHITE))
    p.append(rect(90, 50, 14, 12, 4, "none", sw=4))
    p.append(circ_fill(64, 69, 17, FAM["ciano"][0]))
    p.append(circ(64, 69, 17, "none", sw=4))
    p.append(circ_fill(64, 69, 8, FAM["ciano"][1]))
    p.append(circ_fill(60, 65, 3, WHITE))
    p.append(line(38, 88, 90, 88, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 camera-lens
def camera_lens():
    a, a_s, a_l = FAM["azul"]
    p = []
    p += disc(64, 64, 50, a, a_s, a_l)
    p.append(circ_fill(64, 64, 36, FAM["ciano"][1]))
    p.append(circ(64, 64, 36, "none", sw=4))
    p.append(circ_fill(64, 64, 24, FAM["ciano"][2]))
    p.append(circ(64, 64, 24, "none", sw=4))
    p.append(polygon("64,44 81,54 81,74 64,84 47,74 47,54", FAM["ciano"][0], sw=4))
    p.append(circ_fill(64, 64, 6, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 camera-flash
def camera_flash():
    p = []
    p += card(14, 28, 100, 46, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(rect_fill(26, 36, 76, 26, 6, WHITE))
    p.append(rect(26, 36, 76, 26, 6, "none", sw=4))
    p.append(polygon("70,38 52,52 64,52 60,60 80,46 68,46", FAM["amarelo"][0], sw=4))
    p.append(rect_fill(52, 74, 24, 10, 4, NEUTRAL_DARK))
    p.append(rect(52, 74, 24, 10, 4, "none", sw=4))
    p.append(line(34, 92, 94, 92, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 camera-tripod
def camera_tripod():
    a, a_s, a_l = FAM["azul"]
    p = []
    p.append(rect_fill(52, 14, 24, 10, 4, a_s))
    p.append(rect(52, 14, 24, 10, 4, "none", sw=4))
    p += card(24, 22, 80, 32, a, a_s, a_l)
    p.append(circ_fill(64, 38, 11, FAM["ciano"][0]))
    p.append(circ(64, 38, 11, "none", sw=4))
    p.append(circ_fill(64, 38, 5, FAM["ciano"][1]))
    p.append(rect_fill(56, 54, 16, 8, 3, NEUTRAL_DARK))
    p.append(rect(56, 54, 16, 8, 3, "none", sw=4))
    p.append(double_path("M 64 62 L 22 112", NEUTRAL_DARK, w=8, ow=16))
    p.append(double_path("M 64 62 L 64 112", NEUTRAL_DARK, w=8, ow=16))
    p.append(double_path("M 64 62 L 106 112", NEUTRAL_DARK, w=8, ow=16))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 tripod
def tripod():
    p = []
    p.append(rect_fill(58, 8, 12, 8, 3, NEUTRAL_DARK))
    p.append(rect_fill(46, 16, 36, 14, 6, NEUTRAL_DARK))
    p.append(rect(46, 16, 36, 14, 6, "none", sw=4))
    p.append(rect_fill(54, 30, 20, 10, 4, NEUTRAL_DARK))
    p.append(rect(54, 30, 20, 10, 4, "none", sw=4))
    p.append(double_path("M 64 40 L 28 110", NEUTRAL_DARK, w=9, ow=17))
    p.append(double_path("M 64 40 L 64 110", NEUTRAL_DARK, w=9, ow=17))
    p.append(double_path("M 64 40 L 100 110", NEUTRAL_DARK, w=9, ow=17))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 lens
def lens():
    c, cs, cl = FAM["ciano"]
    p = []
    p += disc(64, 64, 48, c, cs, cl)
    p.append(circ_fill(64, 64, 34, FAM["azul"][0]))
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(circ_fill(64, 64, 16, FAM["azul"][2]))
    p.append(circ(64, 64, 16, "none", sw=4))
    p.append(circ_fill(64, 64, 6, OUTLINE))
    p.append(light_line(38, 46, 50, 34, cl, sw=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 lens-cap
def lens_cap():
    p = []
    p += disc(64, 64, 50, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(64, 64, 36, NEUTRAL_MID))
    p.append(circ(64, 64, 36, "none", sw=4))
    p.append(rect_fill(46, 58, 36, 12, 6, NEUTRAL_DARK))
    p.append(rect(46, 58, 36, 12, 6, "none", sw=4))
    p.append(line(54, 58, 54, 70, NEUTRAL_LIGHT, sw=4))
    p.append(line(64, 58, 64, 70, NEUTRAL_LIGHT, sw=4))
    p.append(line(74, 58, 74, 70, NEUTRAL_LIGHT, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 aperture
def aperture():
    p = []
    p += disc(64, 64, 50, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(64, 64, 38, FAM["amarelo"][0]))
    p.append(circ(64, 64, 38, "none", sw=4))
    p.append(polygon("64,30 93,47 93,81 64,98 35,81 35,47", FAM["amarelo"][1], sw=4))
    p.append(circ_fill(64, 64, 10, OUTLINE))
    p.append(circ_fill(61, 61, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 shutter
def shutter():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += disc(64, 64, 50, v, vs, vl)
    p.append(circ_fill(64, 64, 34, WHITE))
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(path("M 96 64 A 34 34 0 0 1 75 71", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 80 92 A 34 34 0 0 1 64 77", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 48 92 A 34 34 0 0 1 53 71", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 32 64 A 34 34 0 0 1 53 58", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 48 36 A 34 34 0 0 1 64 51", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 80 36 A 34 34 0 0 1 75 58", "none", sw=5, stroke=OUTLINE))
    p.append(circ_fill(64, 64, 12, v))
    p.append(circ(64, 64, 12, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 focus
def focus():
    c = FAM["ciano"][0]
    p = []
    p.append(double_path("M 18 40 L 18 18 L 40 18", c, w=10, ow=18))
    p.append(double_path("M 88 18 L 110 18 L 110 40", c, w=10, ow=18))
    p.append(double_path("M 110 88 L 110 110 L 88 110", c, w=10, ow=18))
    p.append(double_path("M 40 110 L 18 110 L 18 88", c, w=10, ow=18))
    p.append(circ_fill(64, 64, 18, FAM["ciano"][2]))
    p.append(circ(64, 64, 18, "none", sw=4))
    p.append(circ_fill(64, 64, 7, FAM["ciano"][1]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 focus-ring
def focus_ring():
    import math
    p = []
    p += disc(64, 64, 50, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(64, 64, 34, FAM["ciano"][0]))
    p.append(circ(64, 64, 34, "none", sw=4))
    for k in range(8):
        ang = math.radians(k * 45)
        x1 = round(64 + 40 * math.cos(ang)); y1 = round(64 + 40 * math.sin(ang))
        x2 = round(64 + 46 * math.cos(ang)); y2 = round(64 + 46 * math.sin(ang))
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    p.append(circ_fill(64, 64, 12, FAM["ciano"][2]))
    p.append(circ(64, 64, 12, "none", sw=4))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 zoom
def zoom():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 82 82 L 110 110", NEUTRAL_DARK, w=12, ow=20))
    p += disc(54, 54, 40, c, cs, cl)
    p.append(circ_fill(54, 54, 28, WHITE))
    p.append(circ(54, 54, 28, "none", sw=4))
    p.append(path(plus_path(54, 54, arm=16, half=5), cs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 zoom-lens
def zoom_lens():
    a, a_s, a_l = FAM["azul"]
    p = []
    p += card(14, 42, 100, 44, a, a_s, a_l)
    p.append(line(44, 42, 44, 86, OUTLINE, sw=4))
    p.append(line(84, 42, 84, 86, OUTLINE, sw=4))
    p.append(line(24, 54, 36, 54, a_l, sw=4))
    p.append(line(24, 64, 36, 64, a_l, sw=4))
    p.append(rect_fill(56, 52, 16, 20, 3, WHITE))
    p.append(rect(56, 52, 16, 20, 3, "none", sw=4))
    p.append(line(60, 58, 68, 58, FAM["ciano"][0], sw=4))
    p.append(line(60, 66, 68, 66, FAM["ciano"][0], sw=4))
    p.append(circ_fill(100, 64, 15, FAM["ciano"][0]))
    p.append(circ(100, 64, 15, "none", sw=4))
    p.append(circ_fill(100, 64, 7, FAM["ciano"][1]))
    p.append(circ_fill(96, 60, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 selfie
def selfie():
    p = []
    p += card(34, 12, 60, 104, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(64, 20, 3, OUTLINE))
    p.append(rect_fill(42, 28, 44, 72, 6, WHITE))
    p.append(rect(42, 28, 44, 72, 6, "none", sw=4))
    p.append(circ_fill(64, 56, 12, FAM["amarelo"][0]))
    p.append(circ(64, 56, 12, "none", sw=4))
    p.append(circ_fill(60, 54, 3, OUTLINE))
    p.append(circ_fill(68, 54, 3, OUTLINE))
    p.append(path("M 58 62 Q 64 66 70 62", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 selfie-stick
def selfie_stick():
    a, a_s, a_l = FAM["azul"]
    p = []
    p.append(double_path("M 44 110 L 80 68", NEUTRAL_DARK, w=9, ow=17))
    p.append(rect_fill(74, 68, 14, 8, 3, NEUTRAL_DARK))
    p.append(rect(74, 68, 14, 8, 3, "none", sw=4))
    p += card(60, 12, 46, 58, a, a_s, a_l)
    p.append(rect_fill(66, 20, 34, 42, 5, WHITE))
    p.append(rect(66, 20, 34, 42, 5, "none", sw=4))
    p.append(circ_fill(83, 40, 9, FAM["amarelo"][0]))
    p.append(circ(83, 40, 9, "none", sw=4))
    p.append(circ_fill(79, 38, 3, OUTLINE))
    p.append(circ_fill(87, 38, 3, OUTLINE))
    p.append(path("M 79 45 Q 83 48 87 45", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 portrait
def portrait():
    r, rs, rl = FAM["roxo"]
    p = []
    p += card(26, 14, 76, 100, r, rs, rl)
    p.append(rect_fill(36, 24, 56, 78, 6, WHITE))
    p.append(rect(36, 24, 56, 78, 6, "none", sw=4))
    p.append(path_fill("M 42 102 Q 42 76 64 76 Q 86 76 86 102 Z", FAM["azul"][0]))
    p.append(path("M 42 102 Q 42 76 64 76 Q 86 76 86 102 Z", "none", sw=4))
    p.append(circ_fill(64, 54, 13, FAM["amarelo"][0]))
    p.append(circ(64, 54, 13, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 portrait-frame
def portrait_frame():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += card(16, 12, 96, 104, a, a_s, a_l)
    for (x, y) in [(24, 20), (104, 20), (24, 108), (104, 108)]:
        p.append(circ_fill(x, y, 4, a_l))
        p.append(circ(x, y, 4, "none", sw=4))
    p.append(rect_fill(28, 24, 72, 78, 6, WHITE))
    p.append(rect(28, 24, 72, 78, 6, "none", sw=4))
    p.append(path_fill("M 40 102 Q 40 78 64 78 Q 88 78 88 102 Z", FAM["roxo"][1]))
    p.append(path("M 40 102 Q 40 78 64 78 Q 88 78 88 102 Z", "none", sw=4))
    p.append(circ_fill(64, 54, 12, FAM["roxo"][0]))
    p.append(circ(64, 54, 12, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 landscape-photo
def landscape_photo():
    p = []
    p += card(12, 30, 104, 68, WHITE, NEUTRAL_MID, NEUTRAL_MID)
    p.append(rect_fill(18, 38, 92, 52, 6, FAM["ciano"][2]))
    p.append(rect(18, 38, 92, 52, 6, "none", sw=4))
    p.append(circ_fill(36, 52, 7, FAM["amarelo"][0]))
    p.append(polygon("20,90 40,62 60,90", FAM["verde"][0], sw=4))
    p.append(polygon("52,90 70,60 110,90", FAM["verde"][1], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 night-photo
def night_photo():
    p = []
    p += card(14, 20, 100, 88, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(rect_fill(22, 28, 84, 54, 6, OUTLINE))
    p.append(rect(22, 28, 84, 54, 6, "none", sw=4))
    p.append(circ_fill(42, 44, 8, FAM["amarelo"][2]))
    p.append(circ_fill(72, 40, 3, WHITE))
    p.append(circ_fill(88, 50, 3, WHITE))
    p.append(circ_fill(62, 36, 3, WHITE))
    p.append(polygon("22,82 42,60 60,82", NEUTRAL_MID, sw=4))
    p.append(polygon("54,82 70,62 106,82", NEUTRAL_DARK, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 panorama
def panorama():
    c, cs, cl = FAM["ciano"]
    p = []
    p += card(12, 40, 104, 48, cl, cs, WHITE)
    p.append(circ_fill(26, 58, 8, FAM["amarelo"][0]))
    p.append(polygon("12,88 32,58 52,88", FAM["verde"][0], sw=4))
    for (x, y, w, h) in [(66, 64, 10, 24), (80, 56, 10, 32), (94, 68, 10, 20)]:
        p.append(rect_fill(x, y, w, h, 2, NEUTRAL_DARK))
        p.append(rect(x, y, w, h, 2, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 timelapse
def timelapse():
    a, a_s, a_l = FAM["azul"]
    p = []
    p += disc(64, 58, 42, a, a_s, a_l)
    p.append(circ_fill(64, 58, 30, WHITE))
    p.append(circ(64, 58, 30, "none", sw=4))
    p.append(line(64, 32, 64, 38, OUTLINE, sw=4))
    p.append(line(90, 58, 84, 58, OUTLINE, sw=4))
    p.append(line(64, 84, 64, 78, OUTLINE, sw=4))
    p.append(line(38, 58, 44, 58, OUTLINE, sw=4))
    p.append(line(64, 58, 64, 40, OUTLINE, sw=5))
    p.append(line(64, 58, 78, 66, OUTLINE, sw=5))
    p.append(circ_fill(64, 58, 4, OUTLINE))
    p.append(circ_fill(40, 104, 8, FAM["amarelo"][0]))
    p.append(circ(40, 104, 8, "none", sw=4))
    p.append(circ_fill(88, 104, 8, FAM["amarelo"][2]))
    p.append(circ(88, 104, 8, "none", sw=4))
    p.append(line(52, 104, 72, 104, OUTLINE, sw=4))
    p.append(polygon("72,98 84,104 72,110", OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 darkroom
def darkroom():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(64, 12, 64, 19, OUTLINE, sw=4))
    p.append(circ_fill(64, 30, 11, v))
    p.append(circ(64, 30, 11, "none", sw=4))
    p.append(line(16, 52, 112, 52, OUTLINE, sw=4))
    p.append(rect_fill(28, 52, 18, 22, 3, WHITE))
    p.append(rect(28, 52, 18, 22, 3, "none", sw=4))
    p.append(rect_fill(82, 52, 18, 22, 3, WHITE))
    p.append(rect(82, 52, 18, 22, 3, "none", sw=4))
    p.append(rect_fill(48, 70, 32, 18, 3, WHITE))
    p.append(rect(48, 70, 32, 18, 3, "none", sw=4))
    p.append(rect_fill(14, 80, 100, 28, 8, v))
    p.append(rect_fill(14, 94, 100, 14, 8, vs))
    p.append(light_line(22, 86, 38, 86, vl, sw=8))
    p.append(rect(14, 80, 100, 28, 8, "none"))
    p.append(rect_fill(22, 86, 84, 12, 4, vl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 photo-studio
def photo_studio():
    c, cs, cl = FAM["ciano"]
    p = []
    p += card(20, 14, 88, 74, cl, cs, WHITE)
    p.append(line(12, 96, 116, 96, OUTLINE, sw=5))
    p.append(rect_fill(48, 58, 32, 18, 5, FAM["azul"][0]))
    p.append(rect(48, 58, 32, 18, 5, "none", sw=4))
    p.append(circ_fill(64, 67, 6, FAM["ciano"][0]))
    p.append(circ(64, 67, 6, "none", sw=4))
    p.append(line(64, 76, 52, 96, OUTLINE, sw=5))
    p.append(line(64, 76, 64, 96, OUTLINE, sw=5))
    p.append(line(64, 76, 76, 96, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 studio-light
def studio_light():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(line(26, 18, 16, 10, OUTLINE, sw=4))
    p.append(line(102, 18, 112, 10, OUTLINE, sw=4))
    p += card(26, 14, 76, 36, a, a_s, a_l)
    p.append(circ_fill(64, 32, 9, WHITE))
    p.append(circ(64, 32, 9, "none", sw=4))
    p.append(line(64, 50, 64, 60, OUTLINE, sw=5))
    p.append(line(64, 60, 64, 104, OUTLINE, sw=6))
    p.append(line(38, 104, 90, 104, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 softbox
def softbox():
    p = []
    p.append(polygon("34,14 94,14 114,54 14,54", WHITE))
    p.append(polygon("14,54 114,54 108,62 20,62", NEUTRAL_MID))
    p.append(line(26, 32, 102, 32, NEUTRAL_MID, sw=4))
    p.append(line(50, 16, 46, 52, NEUTRAL_MID, sw=4))
    p.append(line(78, 16, 82, 52, NEUTRAL_MID, sw=4))
    p.append(circ_fill(64, 34, 9, FAM["amarelo"][2]))
    p.append(circ(64, 34, 9, "none", sw=4))
    p.append(line(64, 62, 64, 104, OUTLINE, sw=6))
    p.append(line(44, 104, 84, 104, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 reflector
def reflector():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += disc(64, 60, 48, a_l, a_s, WHITE)
    p.append(circ_fill(64, 60, 32, WHITE))
    p.append(circ(64, 60, 32, "none", sw=4))
    p.append(line(64, 108, 64, 114, OUTLINE, sw=6))
    p.append(line(46, 114, 82, 114, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 drone-camera
def drone_camera():
    p = []
    for (x, y) in [(24, 40), (104, 40), (24, 84), (104, 84)]:
        p.append(line(x - 12, y, x + 12, y, OUTLINE, sw=4))
        p.append(circ_fill(x, y, 8, NEUTRAL_DARK))
        p.append(circ(x, y, 8, "none", sw=4))
    p.append(line(44, 58, 26, 44, OUTLINE, sw=5))
    p.append(line(84, 58, 102, 44, OUTLINE, sw=5))
    p.append(line(44, 66, 26, 80, OUTLINE, sw=5))
    p.append(line(84, 66, 102, 80, OUTLINE, sw=5))
    p += card(44, 52, 40, 20, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(circ_fill(64, 78, 8, FAM["ciano"][0]))
    p.append(circ(64, 78, 8, "none", sw=4))
    p.append(circ_fill(64, 78, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 action-camera
def action_camera():
    o, os_, ol = FAM["laranja"]
    p = []
    p += card(14, 40, 100, 48, o, os_, ol)
    p.append(circ_fill(46, 64, 15, FAM["ciano"][0]))
    p.append(circ(46, 64, 15, "none", sw=4))
    p.append(circ_fill(46, 64, 7, FAM["ciano"][1]))
    p.append(circ_fill(42, 60, 3, WHITE))
    p.append(rect_fill(78, 52, 24, 24, 5, WHITE))
    p.append(rect(78, 52, 24, 24, 5, "none", sw=4))
    p.append(line(82, 60, 98, 60, FAM["ciano"][0], sw=4))
    p.append(line(82, 68, 94, 68, FAM["ciano"][0], sw=4))
    p.append(rect_fill(52, 88, 24, 16, 4, NEUTRAL_DARK))
    p.append(rect(52, 88, 24, 16, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 helmet-camera
def helmet_camera():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 14 84 A 50 50 0 0 1 114 84 Z", v))
    p.append(rect_fill(14, 72, 100, 12, 6, vs))
    p.append(light_line(28, 52, 40, 40, vl, sw=8))
    p.append(path("M 14 84 A 50 50 0 0 1 114 84 Z", "none"))
    p.append(path("M 34 60 Q 64 50 94 60", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(76, 30, 28, 20, 6, NEUTRAL_DARK))
    p.append(rect(76, 30, 28, 20, 6, "none", sw=4))
    p.append(circ_fill(100, 40, 6, FAM["ciano"][0]))
    p.append(circ(100, 40, 6, "none", sw=4))
    p.append(path("M 22 84 Q 64 104 106 84", "none", sw=5, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 dashcam
def dashcam():
    p = []
    p += card(14, 34, 100, 36, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(rect_fill(28, 42, 14, 20, 3, FAM["ciano"][2]))
    p.append(rect(28, 42, 14, 20, 3, "none", sw=4))
    p.append(circ_fill(78, 52, 12, FAM["ciano"][0]))
    p.append(circ(78, 52, 12, "none", sw=4))
    p.append(circ_fill(78, 52, 5, FAM["ciano"][1]))
    p.append(line(64, 70, 64, 82, OUTLINE, sw=6))
    p.append(circ_fill(64, 92, 10, NEUTRAL_DARK))
    p.append(circ(64, 92, 10, "none", sw=4))
    p.append(line(28, 108, 100, 108, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 security-camera
def security_camera():
    p = []
    p.append(rect_fill(10, 12, 16, 104, 4, NEUTRAL_MID))
    p.append(rect(10, 12, 16, 104, 4, "none", sw=4))
    p.append(rect_fill(26, 36, 10, 44, 4, NEUTRAL_DARK))
    p.append(rect(26, 36, 10, 44, 4, "none", sw=4))
    p.append(line(36, 58, 44, 58, OUTLINE, sw=6))
    p.append(polygon("44,44 96,36 96,68 44,60", WHITE))
    p.append(polygon("44,56 96,64 96,68 44,60", NEUTRAL_MID))
    p.append(line(52, 48, 66, 46, NEUTRAL_MID, sw=8))
    p.append(ellipse(96, 52, 7, 16, FAM["ciano"][0], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 cctv
def cctv():
    p = []
    p.append(line(12, 12, 116, 12, OUTLINE, sw=5))
    p.append(rect_fill(52, 12, 24, 10, 4, NEUTRAL_DARK))
    p.append(rect(52, 12, 24, 10, 4, "none", sw=4))
    p.append(line(64, 22, 64, 30, OUTLINE, sw=6))
    p.append(rect_fill(38, 30, 52, 16, 6, NEUTRAL_DARK))
    p.append(rect(38, 30, 52, 16, 6, "none", sw=4))
    p.append(path_fill("M 42 46 A 22 22 0 0 1 86 46 Z", FAM["ciano"][0]))
    p.append(path("M 42 46 A 22 22 0 0 1 86 46 Z", "none", sw=4))
    p.append(circ_fill(64, 58, 7, FAM["ciano"][1]))
    p.append(circ(64, 58, 7, "none", sw=4))
    p.append(circ_fill(64, 58, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 cinema
def cinema():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(polygon("14,36 64,16 114,36", vs, sw=4))
    p.append(rect_fill(30, 20, 68, 20, 6, FAM["amarelo"][0]))
    p.append(rect(30, 20, 68, 20, 6, "none", sw=4))
    for x in (38, 50, 62, 74, 86):
        p.append(circ_fill(x, 30, 3, OUTLINE))
    p += card(14, 36, 100, 68, v, vs, vl)
    p.append(rect_fill(30, 52, 14, 14, 3, FAM["amarelo"][2]))
    p.append(rect(30, 52, 14, 14, 3, "none", sw=4))
    p.append(rect_fill(84, 52, 14, 14, 3, FAM["amarelo"][2]))
    p.append(rect(84, 52, 14, 14, 3, "none", sw=4))
    p.append(rect_fill(52, 74, 24, 30, 4, OUTLINE))
    p.append(line(64, 74, 64, 104, NEUTRAL_MID, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 cinema-screen
def cinema_screen():
    p = []
    p.append(polygon("12,20 26,20 26,78 12,78", FAM["vermelho"][0], sw=4))
    p.append(polygon("102,20 116,20 116,78 102,78", FAM["vermelho"][0], sw=4))
    p.append(line(19, 26, 19, 72, FAM["vermelho"][1], sw=4))
    p.append(line(109, 26, 109, 72, FAM["vermelho"][1], sw=4))
    p.append(rect_fill(26, 20, 76, 58, 6, OUTLINE))
    p.append(rect_fill(32, 26, 64, 46, 4, WHITE))
    p.append(rect(32, 26, 64, 46, 4, "none", sw=4))
    p.append(circ_fill(46, 40, 6, FAM["amarelo"][0]))
    p.append(polygon("32,72 46,52 58,72", FAM["verde"][0], sw=4))
    p.append(polygon("52,72 64,54 96,72", FAM["verde"][1], sw=4))
    p.append(rect(26, 20, 76, 58, 6, "none"))
    p.append(rect_fill(34, 92, 20, 12, 5, FAM["vermelho"][0]))
    p.append(rect(34, 92, 20, 12, 5, "none", sw=4))
    p.append(rect_fill(74, 92, 20, 12, 5, FAM["vermelho"][0]))
    p.append(rect(74, 92, 20, 12, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 cinema-seat
def cinema_seat():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += card(30, 16, 68, 46, v, vs, vl)
    p.append(rect_fill(24, 62, 80, 20, 8, v))
    p.append(rect_fill(24, 74, 80, 8, 8, vs))
    p.append(rect(24, 62, 80, 20, 8, "none", sw=4))
    p.append(rect_fill(14, 58, 10, 26, 5, vs))
    p.append(rect(14, 58, 10, 26, 5, "none", sw=4))
    p.append(rect_fill(104, 58, 10, 26, 5, vs))
    p.append(rect(104, 58, 10, 26, 5, "none", sw=4))
    p.append(line(36, 82, 36, 104, OUTLINE, sw=6))
    p.append(line(92, 82, 92, 104, OUTLINE, sw=6))
    p.append(line(28, 104, 100, 104, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 projector
def projector():
    p = []
    p.append(rect_fill(28, 36, 20, 8, 4, NEUTRAL_DARK))
    p.append(rect(28, 36, 20, 8, 4, "none", sw=4))
    p += card(16, 44, 88, 38, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    p.append(polygon("74,56 118,44 118,82 74,70", FAM["amarelo"][2], sw=4))
    p.append(circ_fill(60, 63, 14, FAM["ciano"][0]))
    p.append(circ(60, 63, 14, "none", sw=4))
    p.append(circ_fill(60, 63, 6, FAM["ciano"][1]))
    p.append(line(30, 82, 30, 90, OUTLINE, sw=5))
    p.append(line(92, 82, 92, 90, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 projector-screen
def projector_screen():
    p = []
    p.append(rect_fill(14, 11, 100, 8, 4, NEUTRAL_DARK))
    p.append(rect(14, 11, 100, 8, 4, "none", sw=4))
    p += card(22, 16, 84, 56, WHITE, NEUTRAL_MID, NEUTRAL_MID)
    p.append(circ_fill(40, 30, 6, FAM["amarelo"][0]))
    p.append(polygon("22,72 40,48 56,72", FAM["verde"][0], sw=4))
    p.append(polygon("50,72 64,52 106,72", FAM["verde"][1], sw=4))
    p.append(line(64, 72, 64, 104, OUTLINE, sw=6))
    p.append(line(44, 104, 84, 104, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 popcorn-bucket
def popcorn_bucket():
    v, vs, vl = FAM["vermelho"]
    p = []
    for (x, y, r, f) in [(40, 34, 10, WHITE), (56, 26, 11, WHITE),
                         (72, 28, 10, WHITE), (88, 36, 9, WHITE),
                         (48, 40, 8, FAM["amarelo"][2]), (80, 42, 8, FAM["amarelo"][2])]:
        p.append(circ_fill(x, y, r, f))
        p.append(circ(x, y, r, "none", sw=4))
    p.append(polygon("28,44 100,44 90,106 38,106", v))
    p.append(polygon("40,92 88,92 90,106 38,106", vs))
    p.append(line(42, 54, 54, 54, vl, sw=8))
    p.append(polygon("46,44 54,44 52,106 44,106", WHITE, sw=4))
    p.append(polygon("74,44 82,44 84,106 76,106", WHITE, sw=4))
    p.append(polygon("28,44 100,44 90,106 38,106", "none"))
    p.append(circ_fill(18, 58, 6, WHITE))
    p.append(circ(18, 58, 6, "none", sw=4))
    p.append(circ_fill(110, 58, 6, WHITE))
    p.append(circ(110, 58, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 ticket-cinema
def ticket_cinema():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += card(14, 44, 100, 40, a, a_s, a_l)
    p.append(circ_fill(14, 64, 4, WHITE))
    p.append(circ(14, 64, 4, "none", sw=4))
    p.append(circ_fill(114, 64, 4, WHITE))
    p.append(circ(114, 64, 4, "none", sw=4))
    d, _ = star5_path(34, 64, 10, 4)
    p.append(path(d, WHITE, sw=4))
    p.append(line(76, 48, 76, 80, OUTLINE, sw=4, dash="6 6"))
    p.append(circ_fill(96, 64, 8, FAM["vermelho"][0]))
    p.append(circ(96, 64, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 film-reel
def film_reel():
    p = []
    p += disc(64, 64, 50, NEUTRAL_DARK, NEUTRAL_MID, NEUTRAL_LIGHT)
    for (x, y) in [(64, 37), (90, 56), (80, 86), (48, 86), (38, 56)]:
        p.append(circ_fill(x, y, 10, WHITE))
        p.append(circ(x, y, 10, "none", sw=4))
    p.append(circ_fill(64, 64, 9, NEUTRAL_DARK))
    p.append(circ(64, 64, 9, "none", sw=4))
    p.append(circ_fill(64, 64, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 film-strip
def film_strip():
    p = []
    p.append(rect_fill(34, 11, 60, 106, 6, OUTLINE))
    p.append(rect_fill(34, 95, 60, 22, 6, NEUTRAL_DARK))
    p.append(rect(34, 11, 60, 106, 6, "none"))
    for y in (20, 36, 52, 68, 84, 100):
        p.append(rect_fill(38, y, 6, 8, 2, WHITE))
        p.append(rect_fill(82, y, 6, 8, 2, WHITE))
    for (y, f) in [(22, FAM["azul"][0]), (50, FAM["vermelho"][0]), (78, FAM["amarelo"][0])]:
        p.append(rect_fill(50, y, 28, 22, 3, f))
        p.append(rect(50, y, 28, 22, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 film-director
def film_director():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(polygon("16,54 84,30 84,98 16,78", v))
    p.append(polygon("16,70 84,86 84,98 16,78", vs))
    p.append(line(26, 58, 40, 52, vl, sw=8))
    p.append(polygon("16,54 84,30 84,98 16,78", "none"))
    p.append(rect_fill(84, 28, 12, 72, 6, vs))
    p.append(rect(84, 28, 12, 72, 6, "none", sw=4))
    p.append(rect_fill(30, 78, 14, 26, 5, NEUTRAL_DARK))
    p.append(rect(30, 78, 14, 26, 5, "none", sw=4))
    p.append(path("M 100 48 Q 106 64 100 80", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 108 40 Q 116 64 108 88", "none", sw=5, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 film-crew
def film_crew():
    p = []
    p.append(circ_fill(36, 44, 12, FAM["azul"][0]))
    p.append(circ(36, 44, 12, "none", sw=4))
    p.append(path_fill("M 16 88 Q 16 62 36 62 Q 56 62 56 88 Z", FAM["azul"][1]))
    p.append(path("M 16 88 Q 16 62 36 62 Q 56 62 56 88 Z", "none", sw=4))
    p.append(circ_fill(92, 44, 12, FAM["verde"][0]))
    p.append(circ(92, 44, 12, "none", sw=4))
    p.append(path_fill("M 72 88 Q 72 62 92 62 Q 112 62 112 88 Z", FAM["verde"][1]))
    p.append(path("M 72 88 Q 72 62 92 62 Q 112 62 112 88 Z", "none", sw=4))
    p.append(path_fill("M 40 96 Q 40 66 64 66 Q 88 66 88 96 Z", FAM["amarelo"][1]))
    p.append(path("M 40 96 Q 40 66 64 66 Q 88 66 88 96 Z", "none", sw=4))
    p.append(circ_fill(64, 38, 14, FAM["amarelo"][0]))
    p.append(circ(64, 38, 14, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 award-statue
def award_statue():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(56, 46, 36, 26, a, w=8))
    p.append(double_line(72, 46, 92, 26, a, w=8))
    p.append(circ_fill(64, 28, 10, a))
    p.append(circ(64, 28, 10, "none", sw=4))
    p.append(polygon("54,40 74,40 80,84 48,84", a))
    p.append(polygon("48,84 80,84 78,72 50,72", a_s))
    p.append(line(56, 48, 62, 48, a_l, sw=8))
    p.append(polygon("54,40 74,40 80,84 48,84", "none"))
    p.append(rect_fill(44, 84, 40, 12, 4, NEUTRAL_DARK))
    p.append(rect(44, 84, 40, 12, 4, "none", sw=4))
    p.append(rect_fill(16, 96, 96, 12, 4, NEUTRAL_DARK))
    p.append(rect(16, 96, 96, 12, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 red-carpet
def red_carpet():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(30, 60, 30, 96, OUTLINE, sw=6))
    p.append(line(98, 60, 98, 96, OUTLINE, sw=6))
    p.append(circ_fill(30, 56, 5, FAM["amarelo"][0]))
    p.append(circ(30, 56, 5, "none", sw=4))
    p.append(circ_fill(98, 56, 5, FAM["amarelo"][0]))
    p.append(circ(98, 56, 5, "none", sw=4))
    p.append(polygon("48,16 80,16 104,112 24,112", v))
    p.append(polygon("24,112 104,112 100,96 28,96", vs))
    p.append(polygon("60,16 68,16 74,112 54,112", vl))
    p.append(line(54, 24, 66, 24, vl, sw=8))
    p.append(polygon("48,16 80,16 104,112 24,112", "none"))
    p.append(double_path("M 30 66 Q 64 86 98 66", FAM["amarelo"][0], w=6, ow=14))
    p.append(sp())
    return "".join(p)

PHOTO = [
    ("photo", photo), ("photo-frame", photo_frame), ("photo-album", photo_album),
    ("photo-print", photo_print), ("polaroid", polaroid),
    ("polaroid-camera", polaroid_camera), ("camera-lens", camera_lens),
    ("camera-flash", camera_flash), ("camera-tripod", camera_tripod),
    ("tripod", tripod), ("lens", lens), ("lens-cap", lens_cap),
    ("aperture", aperture), ("shutter", shutter), ("focus", focus),
    ("focus-ring", focus_ring), ("zoom", zoom), ("zoom-lens", zoom_lens),
    ("selfie", selfie), ("selfie-stick", selfie_stick), ("portrait", portrait),
    ("portrait-frame", portrait_frame), ("landscape-photo", landscape_photo),
    ("night-photo", night_photo), ("panorama", panorama), ("timelapse", timelapse),
    ("darkroom", darkroom), ("photo-studio", photo_studio),
    ("studio-light", studio_light), ("softbox", softbox), ("reflector", reflector),
    ("drone-camera", drone_camera), ("action-camera", action_camera),
    ("helmet-camera", helmet_camera), ("dashcam", dashcam),
    ("security-camera", security_camera), ("cctv", cctv), ("cinema", cinema),
    ("cinema-screen", cinema_screen), ("cinema-seat", cinema_seat),
    ("projector", projector), ("projector-screen", projector_screen),
    ("popcorn-bucket", popcorn_bucket), ("ticket-cinema", ticket_cinema),
    ("film-reel", film_reel), ("film-strip", film_strip),
    ("film-director", film_director), ("film-crew", film_crew),
    ("award-statue", award_statue), ("red-carpet", red_carpet),
]

if __name__ == "__main__":
    assert len(PHOTO) == 50, len(PHOTO)
    for name, fn in PHOTO:
        save(name, fn())
