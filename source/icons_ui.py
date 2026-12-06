#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de INTERFACE DE APP (UI) — Expansão 2.
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Nomes 'radio' e 'window' já existiam em source/svg/ com outros conceitos
(rádio receptor e janela de casa), por isso as versões UI vão para
'radio-ui.svg' e 'window-ui.svg' (ver filename()).
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

# nomes que colidem com SVGs pré-existentes de outros conceitos
COLLIDE = {"radio": "radio-ui", "window": "window-ui"}

def filename(name):
    return COLLIDE.get(name, name)

def save(name, inner):
    fn = filename(name)
    p = os.path.join(OUT, fn + ".svg")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            mine = f"<title>{fn}</title>" in f.read()
        if not mine:
            print(f"COLISÃO: {fn}.svg já existe e não é meu — gravando {fn}-ui.svg")
            fn = fn + "-ui"
            p = os.path.join(OUT, fn + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, fn))
    print(fn, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def panel(x, y, w, h, rx, base, shadow, light):
    """Painel: base, sombra (metade inferior), luz, contorno."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(round(x), round(y + h * 0.55), round(w), round(h * 0.45), rx, shadow),
            light_line(round(x + 10), round(y + 12), round(x + 26), round(y + 8), light, sw=8),
            rect(x, y, w, h, rx, "none")]

def dpoly(points, color, w=10):
    """Polilinha grossa colorida com contorno escuro por baixo."""
    return polyline(points, OUTLINE, w + 10) + polyline(points, color, w)

def bar(x, y, h, base, shadow, w=18, rx=6):
    """Barra vertical (gráfico): base, sombra inferior, contorno."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x, round(y + h * 0.6), w, round(h * 0.4), rx, shadow),
            rect(x, y, w, h, rx, "none")]

def bell(base, shadow, light):
    """Sino de notificação (base, sombra, luz, contorno, badalo)."""
    d = ("M64 22 C42 22 32 42 32 62 L32 84 L22 96 L106 96 L96 84 "
         "L96 62 C96 42 86 22 64 22 Z")
    return [path_fill(d, base),
            path_fill("M32 84 L96 84 L106 96 L22 96 Z", shadow),
            light_line(42, 38, 52, 30, light, sw=8),
            path(d, "none"),
            circ_fill(64, 105, 7, OUTLINE)]

def app_window(content):
    """Janela de app: corpo branco, barra de título azul com 3 pontos,
    e o conteúdo passado em `content` (lista de strings)."""
    b, bs, bl = FAM["azul"]
    p = [rect_fill(14, 20, 100, 88, 12, WHITE),
         rect_fill(14, 20, 100, 24, 12, b),
         rect_fill(14, 32, 100, 12, 0, b),
         rect_fill(14, 94, 100, 14, 12, NEUTRAL_MID),
         light_line(72, 28, 86, 26, bl, sw=8),
         rect(14, 20, 100, 88, 12, "none"),
         circ_fill(28, 32, 5, FAM["vermelho"][0]),
         circ_fill(44, 32, 5, FAM["amarelo"][0]),
         circ_fill(60, 32, 5, FAM["verde"][0])]
    p += content
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 1 menu
def menu():
    b = FAM["azul"][0]
    p = []
    for y in (40, 64, 88):
        p.append(double_line(14, y, 114, y, b, w=12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 menu-dots
def menu_dots():
    b = FAM["azul"][0]
    p = []
    for y in (32, 64, 96):
        p.append(circ(64, y, 11, b))
        p.append(circ_fill(60, y - 4, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 menu-lines
def menu_lines():
    b = FAM["azul"][0]
    p = []
    for (y, x2) in ((38, 114), (64, 90), (90, 102)):
        p.append(double_line(14, y, x2, y, b, w=12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 sidebar
def sidebar():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(16, 20, 96, 88, 12, b),
         rect_fill(16, 20, 36, 88, 12, bs),
         rect_fill(40, 20, 12, 88, 0, bs),
         rect_fill(16, 64, 96, 44, 12, bs),
         light_line(26, 30, 40, 26, bl, sw=8),
         rect(16, 20, 96, 88, 12, "none"),
         line(52, 22, 52, 106, OUTLINE, sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 5 grid
def grid():
    b, bs, bl = FAM["azul"]
    p = []
    for (x, y) in [(14, 18), (70, 18), (14, 74), (70, 74)]:
        p.append(rect_fill(x, y, 44, 44, 10, b))
    for (x, y) in [(14, 74), (70, 74)]:
        p.append(rect_fill(x, y + 22, 44, 22, 10, bs))
    p.append(light_line(24, 28, 38, 24, bl, sw=8))
    for (x, y) in [(14, 18), (70, 18), (14, 74), (70, 74)]:
        p.append(rect(x, y, 44, 44, 10, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 grid-small
def grid_small():
    b, bs, bl = FAM["azul"]
    g = FAM["verde"][0]
    p = []
    for iy, y in enumerate([16, 52, 88]):
        for ix, x in enumerate([14, 50, 86]):
            p.append(rect_fill(x, y, 28, 28, 7, g if (ix == 1 and iy == 1) else b))
    p.append(light_line(22, 24, 34, 20, bl, sw=6))
    for y in [16, 52, 88]:
        for x in [14, 50, 86]:
            p.append(rect(x, y, 28, 28, 7, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 list
def list_():
    b = FAM["azul"][0]
    p = []
    for y in (36, 64, 92):
        p.append(circ(26, y, 7, b))
        p.append(double_line(44, y, 110, y, b, w=10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 list-bullets
def list_bullets():
    b = FAM["azul"][0]
    g = FAM["verde"][0]
    p = []
    for (y, x2) in ((34, 110), (64, 96), (94, 104)):
        p.append(rect(18, y - 7, 14, 14, 4, g))
        p.append(double_line(44, y, x2, y, b, w=10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 list-numbers
def list_numbers():
    b = FAM["azul"][0]
    p = []
    for (y, x2) in ((34, 110), (64, 96), (94, 104)):
        p.append(circ(26, y, 10, WHITE))
        p.append(circ_fill(26, y, 4, b))
        p.append(double_line(46, y, x2, y, b, w=10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 filter
def filter_():
    b, bs, bl = FAM["azul"]
    d = "M14 28 H114 L80 66 V100 Q80 108 72 108 H56 Q48 108 48 100 V66 Z"
    p = [path_fill(d, b),
         path_fill("M48 84 L80 84 L80 100 Q80 108 72 108 H56 Q48 108 48 100 Z", bs),
         light_line(26, 40, 44, 40, bl, sw=8),
         path(d, "none"),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 11 filter-lines
def filter_lines():
    b = FAM["azul"][0]
    p = []
    for (y, x1, x2) in ((38, 14, 114), (64, 30, 98), (90, 46, 82)):
        p.append(double_line(x1, y, x2, y, b, w=12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 sort-asc
def sort_asc():
    b, bs, bl = FAM["azul"]
    g = FAM["verde"][0]
    p = []
    p += bar(12, 74, 34, b, bs)
    p += bar(40, 56, 52, b, bs)
    p += bar(68, 38, 70, b, bs)
    p.append(double_line(100, 92, 100, 36, g, w=8))
    p.append(dpoly("92,46 100,34 108,46", g, w=8))
    p.append(light_line(18, 80, 26, 78, bl, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 sort-desc
def sort_desc():
    b, bs, bl = FAM["azul"]
    g = FAM["verde"][0]
    p = []
    p += bar(12, 38, 70, b, bs)
    p += bar(40, 56, 52, b, bs)
    p += bar(68, 74, 34, b, bs)
    p.append(double_line(100, 36, 100, 92, g, w=8))
    p.append(dpoly("92,82 100,94 108,82", g, w=8))
    p.append(light_line(18, 44, 26, 42, bl, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 sliders
def sliders():
    b = FAM["azul"][0]
    g = FAM["verde"][0]
    o = FAM["laranja"][0]
    p = []
    for y in (36, 64, 92):
        p.append(rect_fill(20, y - 4, 88, 8, 4, NEUTRAL_MID))
        p.append(rect(20, y - 4, 88, 8, 4, "none", sw=4))
    for (x, y, c) in ((40, 36, b), (88, 64, g), (64, 92, o)):
        p.append(circ(x, y, 10, c))
        p.append(circ_fill(x - 3, y - 3, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 toggle-on
def toggle_on():
    g, gs, gl = FAM["verde"]
    p = [rect_fill(16, 44, 96, 40, 20, g),
         rect_fill(16, 64, 96, 20, 20, gs),
         light_line(28, 54, 42, 50, gl, sw=8),
         rect(16, 44, 96, 40, 20, "none"),
         circ(96, 64, 14, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 16 toggle-off
def toggle_off():
    p = [rect_fill(16, 44, 96, 40, 20, NEUTRAL_MID),
         rect_fill(16, 64, 96, 20, 20, NEUTRAL_DARK),
         light_line(28, 54, 42, 50, WHITE, sw=8),
         rect(16, 44, 96, 40, 20, "none"),
         circ(32, 64, 14, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 17 checkbox
def checkbox():
    p = panel(14, 14, 100, 100, 14, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 checkbox-checked
def checkbox_checked():
    b, bs, bl = FAM["azul"]
    p = panel(14, 14, 100, 100, 14, b, bs, bl)
    p.append(dpoly("40,66 56,82 90,44", WHITE, w=10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 radio (radio-ui)
def radio():
    p = [circ_fill(64, 64, 48, NEUTRAL_LIGHT),
         shadow_cap_circle(64, 64, 48, 86, NEUTRAL_MID),
         light_line(32, 40, 44, 32, WHITE, sw=8),
         circ(64, 64, 48, "none"),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 20 radio-checked (radio-checked)
def radio_checked():
    b = FAM["azul"][0]
    p = [circ_fill(64, 64, 48, NEUTRAL_LIGHT),
         shadow_cap_circle(64, 64, 48, 86, NEUTRAL_MID),
         light_line(32, 40, 44, 32, WHITE, sw=8),
         circ(64, 64, 48, "none"),
         circ(64, 64, 18, b),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 21 button
def button():
    b, bs, bl = FAM["azul"]
    p = panel(14, 44, 100, 40, 20, b, bs, bl)
    p.append(line(44, 64, 84, 64, WHITE, sw=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 button-round
def button_round():
    o, os_, ol = FAM["laranja"]
    p = [circ_fill(64, 64, 48, o),
         shadow_cap_circle(64, 64, 48, 86, os_),
         light_line(32, 40, 44, 32, ol, sw=8),
         circ(64, 64, 48, "none"),
         line(44, 64, 84, 64, WHITE, sw=8),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 23 tab
def tab():
    b, bs, bl = FAM["azul"]
    d = "M20 104 V48 Q20 28 40 28 H88 Q108 28 108 48 V104 Z"
    p = [path_fill(d, b),
         path_fill("M20 84 H108 V104 H20 Z", bs),
         light_line(32, 40, 48, 40, bl, sw=8),
         path(d, "none"),
         line(40, 64, 88, 64, WHITE, sw=8),
         line(40, 80, 72, 80, WHITE, sw=6),
         line(12, 112, 116, 112, OUTLINE, sw=6),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 24 tabs
def tabs():
    b, bs, bl = FAM["azul"]
    back = "M36 88 V32 Q36 16 52 16 H100 Q116 16 116 32 V88 Z"
    front = "M12 112 V56 Q12 40 28 40 H76 Q92 40 92 56 V112 Z"
    p = [path_fill(back, NEUTRAL_MID),
         light_line(48, 28, 62, 24, WHITE, sw=8),
         path(back, "none"),
         path_fill(front, b),
         path_fill("M12 92 H92 V112 H12 Z", bs),
         light_line(24, 52, 38, 48, bl, sw=8),
         path(front, "none"),
         line(28, 72, 76, 72, WHITE, sw=8),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 25 modal
def modal():
    p = panel(12, 16, 104, 96, 14, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p += [rect_fill(28, 36, 72, 56, 10, WHITE),
          rect(28, 36, 72, 56, 10, "none"),
          line(84, 44, 92, 52, OUTLINE, sw=4),
          line(92, 44, 84, 52, OUTLINE, sw=4),
          line(38, 52, 76, 52, OUTLINE, sw=6),
          line(38, 66, 90, 66, NEUTRAL_DARK, sw=6),
          line(38, 78, 70, 78, NEUTRAL_DARK, sw=6),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 26 tooltip
def tooltip():
    a, a_s, a_l = FAM["amarelo"]
    p = [polygon("52,80 76,80 64,100", a, sw=4)]
    p += panel(20, 28, 88, 52, 12, a, a_s, a_l)
    p += [line(36, 48, 92, 48, OUTLINE, sw=6),
          line(36, 64, 72, 64, OUTLINE, sw=6),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 27 notification
def notification():
    a, a_s, a_l = FAM["amarelo"]
    p = bell(a, a_s, a_l)
    p.append(circ_fill(64, 20, 6, a_s))
    p.append(circ(64, 20, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 notification-off
def notification_off():
    p = bell(NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(double_line(26, 26, 102, 102, FAM["vermelho"][0], w=10))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 badge
def badge():
    v, vs, vl = FAM["vermelho"]
    p = [polygon("46,72 36,108 54,98 60,78", vs, sw=4),
         polygon("82,72 92,108 74,98 68,78", vs, sw=4),
         circ_fill(64, 50, 32, v),
         shadow_cap_circle(64, 50, 32, 64, vs),
         light_line(44, 34, 54, 28, vl, sw=8),
         circ(64, 50, 32, "none"),
         circ_fill(64, 50, 8, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 30 badge-dot
def badge_dot():
    b, bs, bl = FAM["azul"]
    v = FAM["vermelho"][0]
    p = [circ_fill(60, 64, 40, b),
         shadow_cap_circle(60, 64, 40, 82, bs),
         light_line(32, 40, 44, 32, bl, sw=8),
         circ(60, 64, 40, "none"),
         circ_fill(98, 30, 13, v),
         circ(98, 30, 13, "none", sw=4, stroke=WHITE),
         spark(112, 112, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 31 avatar
def avatar():
    b, bs, bl = FAM["azul"]
    skin = FAM["laranja"][2]
    d = "M20 112 A44 40 0 0 1 108 112 Z"
    p = [path_fill(d, b),
         path_fill("M22 98 Q64 86 106 98 L106 112 L22 112 Z", bs),
         light_line(32, 94, 44, 86, bl, sw=8),
         path(d, "none"),
         circ(64, 50, 22, skin),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 32 avatar-group
def avatar_group():
    b, bs, bl = FAM["azul"]
    skin = FAM["laranja"][2]
    p = [path_fill("M12 112 A20 30 0 0 1 52 112 Z", FAM["ciano"][0]),
         path("M12 112 A20 30 0 0 1 52 112 Z", "none", sw=4),
         circ(32, 64, 15, FAM["ciano"][2]),
         path_fill("M76 112 A20 30 0 0 1 116 112 Z", FAM["rosa"][0]),
         path("M76 112 A20 30 0 0 1 116 112 Z", "none", sw=4),
         circ(96, 64, 15, FAM["rosa"][2]),
         path_fill("M36 112 A28 34 0 0 1 92 112 Z", b),
         path_fill("M38 98 Q64 88 90 98 L90 112 L38 112 Z", bs),
         light_line(48, 92, 58, 84, bl, sw=8),
         path("M36 112 A28 34 0 0 1 92 112 Z", "none"),
         circ(64, 58, 19, skin),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 33 search-bar
def search_bar():
    p = panel(14, 48, 100, 32, 16, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += [circ(34, 64, 9, "none", sw=4),
          line(41, 71, 48, 78, OUTLINE, sw=4),
          line(58, 64, 100, 64, NEUTRAL_DARK, sw=6),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 34 search-filter
def search_filter():
    c, cs, cl = FAM["ciano"]
    p = [circ_fill(50, 50, 38, cl),
         shadow_cap_circle(50, 50, 38, 67, cs),
         light_line(28, 34, 40, 28, WHITE, sw=8),
         circ(50, 50, 38, "none"),
         line(32, 40, 68, 40, OUTLINE, sw=5),
         line(36, 52, 64, 52, OUTLINE, sw=5),
         line(40, 64, 60, 64, OUTLINE, sw=5),
         double_line(76, 76, 106, 106, c, w=10),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 35 breadcrumb
def breadcrumb():
    b = FAM["azul"][0]
    g = FAM["verde"][0]
    p = [rect(10, 50, 26, 28, 6, b),
         circ_fill(23, 64, 4, WHITE),
         polyline("40,57 47,64 40,71", OUTLINE, 5),
         rect(50, 50, 26, 28, 6, NEUTRAL_MID),
         polyline("80,57 87,64 80,71", OUTLINE, 5),
         rect(90, 50, 26, 28, 6, g),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 36 pagination
def pagination():
    b = FAM["azul"][0]
    p = [rect(10, 53, 22, 22, 6, b),
         rect(36, 53, 22, 22, 6, WHITE),
         rect(62, 53, 22, 22, 6, WHITE),
         rect(88, 53, 22, 22, 6, WHITE),
         polyline("112,58 118,64 112,70", OUTLINE, 5),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 37 loading
def loading():
    b = FAM["azul"][0]
    p = [circ(64, 64, 40, "none", sw=8, stroke=NEUTRAL_MID),
         double_path("M64 24 A40 40 0 1 1 24 64", b, w=12, ow=22),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 38 loading-dots
def loading_dots():
    b = FAM["azul"][0]
    p = []
    for (x, r) in ((28, 11), (64, 15), (100, 11)):
        p.append(circ(x, 64, r, b))
        p.append(circ_fill(x - 3, 64 - 4, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 loading-circle
def loading_circle():
    b = FAM["azul"][0]
    p = [circ(64, 64, 40, "none", sw=8, stroke=NEUTRAL_MID),
         double_path("M64 24 A40 40 0 0 1 104 64", b, w=10, ow=20),
         circ_fill(64, 24, 9, b),
         circ(64, 24, 9, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 40 progress-bar
def progress_bar():
    g = FAM["verde"][0]
    p = [rect_fill(14, 56, 100, 16, 8, NEUTRAL_MID),
         rect_fill(14, 56, 62, 16, 8, g),
         rect(14, 56, 100, 16, 8, "none"),
         circ(76, 64, 11, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 41 progress-circle
def progress_circle():
    g = FAM["verde"][0]
    p = [circ(64, 64, 40, "none", sw=12, stroke=NEUTRAL_MID),
         double_path("M64 24 A40 40 0 1 1 24 64", g, w=12, ow=22),
         circ_fill(64, 64, 8, g),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 42 divider
def divider():
    b = FAM["azul"][0]
    p = [line(14, 64, 50, 64, OUTLINE, sw=6),
         line(78, 64, 114, 64, OUTLINE, sw=6),
         polygon("64,52 76,64 64,76 52,64", b, sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 43 divider-dots
def divider_dots():
    b = FAM["azul"][0]
    p = []
    for x in (16, 32, 48, 80, 96, 112):
        p.append(circ_fill(x, 64, 6, OUTLINE))
    p.append(circ(64, 64, 8, b))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 card
def card():
    b = FAM["azul"][0]
    p = panel(16, 24, 96, 80, 12, WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
    p += [rect_fill(24, 32, 80, 30, 8, b),
          rect(24, 32, 80, 30, 8, "none", sw=4),
          line(24, 76, 104, 76, NEUTRAL_DARK, sw=6),
          line(24, 90, 80, 90, NEUTRAL_DARK, sw=6),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 45 card-stack
def card_stack():
    b = FAM["azul"][0]
    bl = FAM["azul"][2]
    p = [rect(30, 18, 84, 84, 12, NEUTRAL_MID),
         rect(21, 27, 84, 84, 12, bl),
         rect(12, 36, 84, 84, 12, WHITE),
         rect_fill(20, 44, 68, 26, 6, b),
         rect(20, 44, 68, 26, 6, "none", sw=4),
         line(20, 82, 88, 82, NEUTRAL_DARK, sw=6),
         line(20, 94, 64, 94, NEUTRAL_DARK, sw=6),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 46 window (window-ui)
def window():
    return app_window([line(28, 62, 100, 62, NEUTRAL_DARK, sw=6),
                       line(28, 78, 84, 78, NEUTRAL_DARK, sw=6),
                       line(28, 92, 92, 92, NEUTRAL_DARK, sw=6)])

# ---------------------------------------------------------------- 47 window-max
def window_max():
    return app_window([rect(46, 58, 36, 36, 4, "none")])

# ---------------------------------------------------------------- 48 window-min
def window_min():
    return app_window([line(46, 76, 82, 76, OUTLINE, sw=8)])

# ---------------------------------------------------------------- 49 popup
def popup():
    a, a_s, a_l = FAM["amarelo"]
    p = [polygon("52,36 64,18 76,36", a, sw=4)]
    p += panel(20, 36, 88, 64, 12, a, a_s, a_l)
    p += [line(92, 48, 100, 56, OUTLINE, sw=4),
          line(100, 48, 92, 56, OUTLINE, sw=4),
          line(32, 62, 88, 62, OUTLINE, sw=6),
          line(32, 76, 72, 76, OUTLINE, sw=6),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 50 drawer
def drawer():
    b, bs, bl = FAM["azul"]
    p = panel(12, 16, 104, 96, 12, NEUTRAL_LIGHT, NEUTRAL_MID, WHITE)
    p += [rect_fill(52, 16, 64, 96, 12, b),
          rect_fill(52, 92, 64, 20, 12, bs),
          rect_fill(44, 56, 10, 16, 5, OUTLINE),
          rect(52, 16, 64, 96, 12, "none"),
          line(64, 40, 104, 40, WHITE, sw=6),
          line(64, 56, 104, 56, WHITE, sw=6),
          line(64, 72, 88, 72, WHITE, sw=6),
          sp()]
    return "".join(p)

ICONS = [
    ("menu", menu), ("menu-dots", menu_dots), ("menu-lines", menu_lines),
    ("sidebar", sidebar), ("grid", grid), ("grid-small", grid_small),
    ("list", list_), ("list-bullets", list_bullets), ("list-numbers", list_numbers),
    ("filter", filter_), ("filter-lines", filter_lines),
    ("sort-asc", sort_asc), ("sort-desc", sort_desc), ("sliders", sliders),
    ("toggle-on", toggle_on), ("toggle-off", toggle_off),
    ("checkbox", checkbox), ("checkbox-checked", checkbox_checked),
    ("radio", radio), ("radio-checked", radio_checked),
    ("button", button), ("button-round", button_round),
    ("tab", tab), ("tabs", tabs), ("modal", modal), ("tooltip", tooltip),
    ("notification", notification), ("notification-off", notification_off),
    ("badge", badge), ("badge-dot", badge_dot),
    ("avatar", avatar), ("avatar-group", avatar_group),
    ("search-bar", search_bar), ("search-filter", search_filter),
    ("breadcrumb", breadcrumb), ("pagination", pagination),
    ("loading", loading), ("loading-dots", loading_dots),
    ("loading-circle", loading_circle),
    ("progress-bar", progress_bar), ("progress-circle", progress_circle),
    ("divider", divider), ("divider-dots", divider_dots),
    ("card", card), ("card-stack", card_stack),
    ("window", window), ("window-max", window_max), ("window-min", window_min),
    ("popup", popup), ("drawer", drawer),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
