#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de JOGOS E VIDEOGAME (Expansão 2, source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Sem letras/números: cartas usam naipes desenhados, bolas usam pontos.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        p = os.path.join(OUT, name + "-games.svg")
        print("COLISAO: gravado como", name + "-games.svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def ball(cx, cy, r, base, shadow, light):
    """Bola: base, sombra (calota inferior), luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def heart_path(cx, cy, s):
    return (f"M {cx} {cy+s} C {cx-s} {cy} {cx-s*0.7} {cy-s} {cx} {cy-s*0.4} "
            f"C {cx+s*0.7} {cy-s} {cx+s} {cy} {cx} {cy+s} Z")

def suit_heart(cx, cy, s, fill, sw=4):
    return path(heart_path(cx, cy, s), fill, sw=sw)

def suit_spade(cx, cy, s, fill, sw=4):
    d = (f"M {cx} {cy-s} C {cx-s*0.9} {cy-s*0.3} {cx-s*0.8} {cy+s*0.7} {cx} {cy+s*0.25} "
         f"C {cx+s*0.8} {cy+s*0.7} {cx+s*0.9} {cy-s*0.3} {cx} {cy-s} Z")
    stem = polygon(f"{cx-3},{cy+s*0.2} {cx+3},{cy+s*0.2} {cx+6},{cy+s+4} {cx-6},{cy+s+4}", fill, sw=sw)
    return path(d, fill, sw=sw) + stem

def suit_diamond(cx, cy, s, fill, sw=4):
    return polygon(f"{cx},{cy-s} {cx+s},{cy} {cx},{cy+s} {cx-s},{cy}", fill, sw=sw)

def suit_club(cx, cy, s, fill):
    p = [circ_fill(cx, cy - s * 0.45, round(s * 0.55), fill),
         circ_fill(cx - s * 0.55, cy + s * 0.3, round(s * 0.55), fill),
         circ_fill(cx + s * 0.55, cy + s * 0.3, round(s * 0.55), fill),
         polygon(f"{cx-3},{cy+s*0.2} {cx+3},{cy+s*0.2} {cx+6},{cy+s+4} {cx-6},{cy+s+4}", fill, sw=4)]
    return "".join(p)

def card_base(x, y, w, h):
    """Carta branca: base, sombra inferior, contorno."""
    return [rect_fill(x, y, w, h, 10, WHITE),
            rect_fill(x, y + h * 0.62, w, h * 0.38, 10, NEUTRAL_MID),
            rect(x, y, w, h, 10, "none")]

def dpad(cx, cy, arm=13, half=5):
    return path(plus_path(cx, cy, arm, half), OUTLINE)

def stick_btn(cx, cy, r, fill):
    return circ(cx, cy, r, fill, sw=4)

# ---------------------------------------------------------------- 1 game-controller
def game_controller():
    b, bs, bl = FAM["azul"]
    body = ("M 14 58 Q 12 92 26 100 Q 40 106 46 92 L 82 92 Q 88 106 102 100 "
            "Q 116 92 114 58 Q 114 46 100 44 L 28 44 Q 14 46 14 58 Z")
    p = [path_fill(body, b),
         path_fill("M 16 74 Q 64 94 112 74 L 112 84 Q 110 98 98 100 Q 88 104 82 92 "
                   "L 46 92 Q 40 104 30 100 Q 18 98 16 84 Z", bs),
         light_line(28, 54, 44, 50, bl),
         path(body, "none"),
         dpad(40, 68),
         stick_btn(88, 56, 5, FAM["vermelho"][0]),
         stick_btn(98, 66, 5, FAM["verde"][0]),
         stick_btn(88, 76, 5, FAM["amarelo"][0]),
         stick_btn(78, 66, 5, FAM["ciano"][0]),
         circ(56, 86, 7, NEUTRAL_DARK, sw=4), circ_fill(56, 86, 3, OUTLINE),
         circ(72, 86, 7, NEUTRAL_DARK, sw=4), circ_fill(72, 86, 3, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 2 controller-pro
def controller_pro():
    r, rs, rl = FAM["roxo"]
    body = ("M 14 60 Q 12 94 26 102 Q 40 108 46 94 L 82 94 Q 88 108 102 102 "
            "Q 116 94 114 60 Q 114 48 100 46 L 28 46 Q 14 48 14 60 Z")
    p = [rect_fill(34, 34, 16, 12, 4, rs), rect(34, 34, 16, 12, 4, "none", sw=4),
         rect_fill(78, 34, 16, 12, 4, rs), rect(78, 34, 16, 12, 4, "none", sw=4),
         path_fill(body, r),
         path_fill("M 16 76 Q 64 96 112 76 L 112 86 Q 110 100 98 102 Q 88 106 82 94 "
                   "L 46 94 Q 40 106 30 102 Q 18 100 16 86 Z", rs),
         light_line(28, 56, 44, 52, rl),
         path(body, "none"),
         rect_fill(54, 58, 20, 14, 4, FAM["ciano"][2]),
         rect(54, 58, 20, 14, 4, "none", sw=4),
         dpad(40, 76),
         stick_btn(90, 58, 5, FAM["vermelho"][0]),
         stick_btn(98, 66, 5, FAM["verde"][0]),
         stick_btn(90, 74, 5, FAM["amarelo"][0]),
         stick_btn(82, 66, 5, FAM["ciano"][0]),
         circ(58, 88, 6, NEUTRAL_DARK, sw=4), circ_fill(58, 88, 3, OUTLINE),
         circ(74, 88, 6, NEUTRAL_DARK, sw=4), circ_fill(74, 88, 3, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 3 controller-wireless
def controller_wireless():
    g, gs, gl = FAM["verde"]
    body = ("M 14 62 Q 12 94 26 102 Q 40 108 46 94 L 82 94 Q 88 108 102 102 "
            "Q 116 94 114 62 Q 114 50 100 48 L 28 48 Q 14 50 14 62 Z")
    p = [double_path("M 46 34 Q 64 20 82 34", g, w=7, ow=15),
         double_path("M 54 42 Q 64 34 74 42", g, w=6, ow=13),
         path_fill(body, g),
         path_fill("M 16 78 Q 64 98 112 78 L 112 88 Q 110 100 98 102 Q 88 106 82 94 "
                   "L 46 94 Q 40 106 30 102 Q 18 100 16 88 Z", gs),
         light_line(28, 58, 44, 54, gl),
         path(body, "none"),
         dpad(40, 72),
         stick_btn(88, 60, 5, FAM["vermelho"][0]),
         stick_btn(98, 70, 5, FAM["amarelo"][0]),
         stick_btn(88, 80, 5, FAM["azul"][0]),
         stick_btn(78, 70, 5, FAM["rosa"][0]),
         circ(56, 88, 6, NEUTRAL_DARK, sw=4), circ_fill(56, 88, 3, OUTLINE),
         circ(72, 88, 6, NEUTRAL_DARK, sw=4), circ_fill(72, 88, 3, OUTLINE),
         sp(110, 16, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 4 arcade
def arcade():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = [rect_fill(30, 10, 68, 16, 6, a), rect(30, 10, 68, 16, 6, "none", sw=4),
         light_line(36, 16, 48, 14, a_l, sw=6),
         rect_fill(26, 26, 76, 86, 8, v),
         rect_fill(26, 92, 76, 20, 8, vs),
         rect(26, 26, 76, 86, 8, "none"),
         rect_fill(36, 36, 56, 34, 6, FAM["ciano"][2]),
         rect(36, 36, 56, 34, 6, "none", sw=4),
         circ_fill(52, 48, 4, OUTLINE), circ_fill(70, 56, 4, OUTLINE),
         line(44, 62, 84, 62, OUTLINE),
         rect_fill(30, 74, 68, 14, 6, FAM["laranja"][0]),
         rect(30, 74, 68, 14, 6, "none", sw=4),
         circ(44, 81, 6, FAM["amarelo"][0], sw=4), circ_fill(44, 81, 2, OUTLINE),
         circ_fill(64, 81, 4, a), circ_fill(76, 81, 4, FAM["verde"][0]),
         rect_fill(58, 94, 12, 8, 3, NEUTRAL_DARK),
         rect_fill(30, 110, 12, 8, 3, OUTLINE),
         rect_fill(86, 110, 12, 8, 3, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 5 arcade-stick
def arcade_stick():
    b, bs, bl = FAM["azul"]
    p = [line(40, 74, 40, 36, OUTLINE, sw=8),
         circ_fill(40, 28, 11, FAM["vermelho"][0]), circ(40, 28, 11, "none"),
         rect_fill(16, 72, 96, 36, 10, b),
         rect_fill(16, 92, 96, 16, 10, bs),
         rect(16, 72, 96, 36, 10, "none"),
         light_line(24, 80, 40, 78, bl, sw=6)]
    for (x, y, c) in [(64, 84, FAM["vermelho"][0]), (78, 84, FAM["amarelo"][0]),
                      (92, 84, FAM["verde"][0]), (64, 98, FAM["ciano"][0]),
                      (78, 98, FAM["rosa"][0]), (92, 98, FAM["roxo"][0])]:
        p.append(stick_btn(x, y, 5, c))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 arcade-machine
def arcade_machine():
    r, rs, rl = FAM["roxo"]
    b, bs, bl = FAM["azul"]
    star_d, _ = star5_path(64, 17, 8, 3)
    p = [rect_fill(34, 8, 60, 18, 8, r), rect(34, 8, 60, 18, 8, "none", sw=4),
         path_fill(star_d, FAM["amarelo"][0]),
         rect_fill(30, 26, 68, 88, 8, b),
         rect_fill(30, 96, 68, 18, 8, bs),
         rect(30, 26, 68, 88, 8, "none"),
         rect_fill(38, 36, 52, 36, 6, FAM["ciano"][2]),
         rect(38, 36, 52, 36, 6, "none", sw=4),
         circ_fill(54, 48, 4, OUTLINE), circ_fill(70, 58, 4, OUTLINE),
         line(46, 64, 82, 64, OUTLINE),
         rect_fill(34, 78, 60, 12, 6, FAM["laranja"][0]),
         rect(34, 78, 60, 12, 6, "none", sw=4),
         circ(46, 84, 5, FAM["amarelo"][0], sw=4),
         circ_fill(66, 84, 4, FAM["verde"][0]), circ_fill(78, 84, 4, FAM["vermelho"][0]),
         rect_fill(56, 98, 16, 8, 3, NEUTRAL_DARK),
         rect_fill(30, 108, 68, 10, 4, NEUTRAL_DARK),
         sp(112, 14, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 7 maze-game
def maze_game():
    g, gs, gl = FAM["verde"]
    star_d, _ = star5_path(98, 98, 11, 5)
    p = [rect_fill(14, 14, 100, 100, 10, WHITE),
         rect_fill(14, 88, 100, 26, 10, NEUTRAL_LIGHT),
         rect(14, 14, 100, 100, 10, "none"),
         line(14, 40, 64, 40, OUTLINE, sw=6),
         line(64, 40, 64, 72, OUTLINE, sw=6),
         line(64, 72, 100, 72, OUTLINE, sw=6),
         line(100, 72, 100, 100, OUTLINE, sw=6),
         line(40, 88, 40, 114, OUTLINE, sw=6),
         line(88, 14, 88, 40, OUTLINE, sw=6),
         circ_fill(28, 27, 7, g), circ(28, 27, 7, "none", sw=4),
         circ_fill(52, 27, 3, OUTLINE), circ_fill(52, 56, 3, OUTLINE),
         circ_fill(80, 56, 3, OUTLINE), circ_fill(80, 86, 3, OUTLINE),
         path_fill(star_d, FAM["amarelo"][0]),
         path(star_d, "none", sw=4),
         sp(112, 14, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 8 blocks-game
def blocks_game():
    def sq(x, y, c):
        return rect_fill(x, y, 24, 24, 4, c) + rect(x, y, 24, 24, 4, "none", sw=4)
    p = []
    for (x, y) in [(14, 14), (14, 40), (14, 66), (40, 66)]:
        p.append(sq(x, y, FAM["azul"][0]))
    for (x, y) in [(66, 14), (92, 14), (66, 40), (92, 40)]:
        p.append(sq(x, y, FAM["amarelo"][0]))
    for (x, y) in [(40, 92), (66, 92), (92, 92), (66, 66)]:
        p.append(sq(x, y, FAM["vermelho"][0]))
    p.append(sp(104, 78, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 puzzle
def puzzle():
    b, bs, bl = FAM["azul"]
    d = ("M 34 34 H 54 Q 54 22 64 22 Q 74 22 74 34 H 94 V 54 "
         "Q 82 54 82 64 Q 82 74 94 74 V 94 H 34 Z")
    p = [path_fill(d, b),
         path_fill("M 34 76 L 94 76 L 94 94 L 34 94 Z", bs),
         light_line(40, 42, 48, 34, bl, sw=6),
         path(d, "none"),
         circ_fill(52, 56, 4, WHITE), circ_fill(70, 84, 4, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 10 puzzle-piece
def puzzle_piece():
    r, rs, rl = FAM["rosa"]
    d = ("M 34 34 H 94 V 54 Q 106 54 106 64 Q 106 74 94 74 V 94 H 74 "
         "Q 74 82 64 82 Q 54 82 54 94 H 34 Z")
    p = [path_fill(d, r),
         path_fill("M 34 76 L 94 76 L 94 94 L 74 94 Q 74 82 64 82 Q 54 82 54 94 L 34 94 Z", rs),
         light_line(40, 42, 48, 34, rl, sw=6),
         path(d, "none"),
         circ_fill(52, 56, 4, WHITE), circ_fill(78, 56, 4, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 11 chess-board
def chess_board():
    p = [rect_fill(12, 12, 104, 104, 8, WHITE),
         rect_fill(12, 92, 104, 24, 8, NEUTRAL_LIGHT),
         rect(12, 12, 104, 104, 8, "none")]
    for row in range(4):
        for col in range(4):
            if (row + col) % 2 == 0:
                continue
            p.append(rect_fill(16 + col * 24, 16 + row * 24, 24, 24, 2, NEUTRAL_DARK))
    # peão claro em cima, peão escuro embaixo
    p.append(circ_fill(52, 46, 6, OUTLINE))
    p.append(rect_fill(44, 54, 16, 6, 3, OUTLINE))
    p.append(circ_fill(76, 94, 6, FAM["vermelho"][0]))
    p.append(circ(76, 94, 6, "none", sw=4))
    p.append(rect_fill(68, 102, 16, 6, 3, FAM["vermelho"][0]))
    p.append(rect(68, 102, 16, 6, 3, "none", sw=4))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 12 chess-pawn
def chess_pawn():
    body = "M 50 64 Q 64 58 78 64 L 86 96 Q 86 102 78 102 L 50 102 Q 42 102 42 96 Z"
    p = [circ_fill(64, 40, 14, WHITE),
         shadow_cap_circle(64, 40, 14, 46, NEUTRAL_MID),
         circ(64, 40, 14, "none"),
         rect_fill(50, 56, 28, 8, 4, NEUTRAL_MID),
         rect(50, 56, 28, 8, 4, "none", sw=4),
         path_fill(body, WHITE),
         path_fill("M 44 88 L 84 88 L 86 96 Q 86 102 78 102 L 50 102 Q 42 102 42 96 Z", NEUTRAL_MID),
         path(body, "none"),
         rect_fill(38, 100, 52, 10, 5, NEUTRAL_DARK),
         rect(38, 100, 52, 10, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 13 chess-queen
def chess_queen():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    crown = "34,58 40,30 52,48 64,26 76,48 88,30 94,58"
    body = "M 44 68 L 84 68 L 92 100 L 36 100 Z"
    p = [polygon(crown, a),
         circ_fill(40, 28, 4, o), circ_fill(64, 24, 4, o), circ_fill(88, 28, 4, o),
         rect_fill(34, 58, 60, 10, 4, o), rect(34, 58, 60, 10, 4, "none", sw=4),
         path_fill(body, a),
         path_fill("M 38 88 L 90 88 L 92 100 L 36 100 Z", a_s),
         path(body, "none"),
         rect_fill(32, 100, 64, 10, 5, os_), rect(32, 100, 64, 10, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 14 chess-king
def chess_king():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    crown = "36,58 42,34 54,50 64,36 74,50 86,34 92,58"
    body = "M 44 68 L 84 68 L 92 100 L 36 100 Z"
    p = [path(plus_path(64, 20, 9, 3), a),
         polygon(crown, o),
         circ_fill(42, 32, 4, a), circ_fill(86, 32, 4, a),
         rect_fill(36, 58, 56, 10, 4, a), rect(36, 58, 56, 10, 4, "none", sw=4),
         path_fill(body, a),
         path_fill("M 38 88 L 90 88 L 92 100 L 36 100 Z", a_s),
         path(body, "none"),
         rect_fill(32, 100, 64, 10, 5, os_), rect(32, 100, 64, 10, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 15 chess-rook
def chess_rook():
    top = "M 40 30 H 50 V 42 H 58 V 30 H 70 V 42 H 78 V 30 H 88 V 62 H 40 Z"
    body = "M 44 62 L 84 62 L 90 96 L 38 96 Z"
    p = [path_fill(top, NEUTRAL_MID), path(top, "none"),
         path_fill(body, NEUTRAL_MID),
         path_fill("M 40 84 L 88 84 L 90 96 L 38 96 Z", NEUTRAL_DARK),
         path(body, "none"),
         line(52, 70, 76, 70, OUTLINE),
         rect_fill(34, 96, 60, 10, 5, NEUTRAL_DARK),
         rect(34, 96, 60, 10, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 16 chess-bishop
def chess_bishop():
    r, rs, rl = FAM["roxo"]
    mitre = "M 64 14 Q 86 32 86 54 L 86 62 L 42 62 L 42 54 Q 42 32 64 14 Z"
    body = "M 46 62 L 82 62 L 90 96 L 38 96 Z"
    p = [path_fill(mitre, r),
         path_fill("M 42 50 L 86 50 L 86 62 L 42 62 Z", rs),
         path(mitre, "none"),
         line(54, 32, 74, 50, WHITE, sw=5),
         circ_fill(64, 12, 5, rl), circ(64, 12, 5, "none", sw=4),
         rect_fill(44, 60, 40, 8, 4, rs), rect(44, 60, 40, 8, 4, "none", sw=4),
         path_fill(body, r),
         path_fill("M 40 84 L 88 84 L 90 96 L 38 96 Z", rs),
         path(body, "none"),
         rect_fill(34, 96, 60, 10, 5, rs), rect(34, 96, 60, 10, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 17 card-ace
def card_ace():
    p = card_base(34, 12, 60, 104)
    p.append(suit_spade(64, 62, 16, OUTLINE))
    p.append(suit_spade(46, 28, 7, OUTLINE))
    p.append(suit_spade(82, 100, 7, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 card-king
def card_king():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = card_base(34, 12, 60, 104)
    p.append(polygon("44,72 50,48 58,64 64,46 70,64 78,48 84,72", a))
    p.append(rect_fill(44, 72, 40, 8, 4, FAM["laranja"][0]))
    p.append(rect(44, 72, 40, 8, 4, "none", sw=4))
    p.append(circ_fill(50, 46, 3, a_s))
    p.append(circ_fill(64, 44, 3, a_s))
    p.append(circ_fill(78, 46, 3, a_s))
    p.append(suit_diamond(46, 28, 7, v))
    p.append(suit_diamond(82, 100, 7, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 card-queen
def card_queen():
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["rosa"]
    p = card_base(34, 12, 60, 104)
    p.append(polygon("46,70 52,52 60,64 64,50 68,64 76,52 82,70", r))
    p.append(rect_fill(46, 70, 36, 7, 3, rs))
    p.append(rect(46, 70, 36, 7, 3, "none", sw=4))
    p.append(suit_heart(64, 92, 9, v))
    p.append(suit_heart(46, 28, 7, v))
    p.append(suit_heart(82, 100, 7, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 card-jack
def card_jack():
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = card_base(34, 12, 60, 104)
    p.append(polygon("48,56 56,38 64,52 72,38 80,56", r))
    p.append(rect_fill(46, 54, 36, 7, 3, rs))
    p.append(rect(46, 54, 36, 7, 3, "none", sw=4))
    p.append(circ_fill(56, 34, 5, a))
    p.append(circ_fill(72, 34, 5, a))
    p.append(suit_diamond(64, 84, 10, v))
    p.append(suit_diamond(46, 28, 7, v))
    p.append(suit_diamond(82, 100, 7, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 card-joker
def card_joker():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    star_d, _ = star5_path(64, 98, 9, 4)
    p = card_base(34, 12, 60, 104)
    # chapéu de bobo pequeno no topo
    p.append(path("M 48,40 54,24 60,36 64,26 68,36 74,24 80,40 Z", g))
    p.append(circ_fill(54, 22, 4, a))
    p.append(circ_fill(74, 22, 4, a))
    # rosto do bobo
    p.append(circ_fill(64, 64, 16, a_l))
    p.append(circ(64, 64, 16, "none", sw=4))
    p.append(circ_fill(58, 60, 2, OUTLINE))
    p.append(circ_fill(70, 60, 2, OUTLINE))
    p.append(path("M 56 70 Q 64 76 72 70", "none", sw=4, stroke=OUTLINE))
    p.append(path_fill(star_d, a))
    p.append(path(star_d, "none", sw=4))
    p.append(suit_club(42, 22, 6, OUTLINE))
    p.append(suit_club(82, 100, 7, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 cards-deck
def cards_deck():
    p = [rect_fill(22, 26, 60, 84, 10, FAM["azul"][0]),
         rect(22, 26, 60, 84, 10, "none", sw=4),
         rect_fill(34, 20, 60, 84, 10, FAM["vermelho"][0]),
         rect(34, 20, 60, 84, 10, "none", sw=4),
         rect_fill(46, 14, 60, 84, 10, WHITE),
         rect_fill(46, 76, 60, 22, 10, NEUTRAL_MID),
         rect(46, 14, 60, 84, 10, "none"),
         suit_spade(76, 52, 13, OUTLINE),
         suit_heart(76, 84, 7, FAM["vermelho"][0]),
         sp(16, 110, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 23 cards-hand
def cards_hand():
    p = [polygon("20,40 52,30 66,96 34,104", FAM["azul"][0]),
         polygon("20,40 52,30 66,96 34,104", "none", sw=4),
         polygon("76,30 108,40 94,104 62,96", FAM["vermelho"][0]),
         polygon("76,30 108,40 94,104 62,96", "none", sw=4),
         rect_fill(48, 24, 34, 84, 8, WHITE),
         rect_fill(48, 84, 34, 24, 8, NEUTRAL_MID),
         rect(48, 24, 34, 84, 8, "none"),
         suit_diamond(40, 66, 8, WHITE),
         suit_spade(86, 66, 8, WHITE),
         suit_heart(65, 56, 11, FAM["vermelho"][0]),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 24 poker-chip
def poker_chip():
    v, vs, vl = FAM["vermelho"]
    star_d, _ = star5_path(64, 64, 12, 5)
    p = [circ_fill(64, 64, 48, v),
         shadow_cap_circle(64, 64, 48, 84, vs),
         light_line(36, 40, 48, 30, vl, sw=8),
         circ(64, 64, 48, "none"),
         circ_fill(64, 64, 30, WHITE),
         circ(64, 64, 30, "none", sw=4)]
    for (x, y) in [(64, 23), (99, 43), (99, 85), (64, 105), (29, 85), (29, 43)]:
        p.append(circ_fill(x, y, 5, WHITE))
        p.append(circ(x, y, 5, "none", sw=4))
    p.append(path_fill(star_d, FAM["amarelo"][0]))
    p.append(path(star_d, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 poker-table
def poker_table():
    g, gs, gl = FAM["verde"]
    p = ['<ellipse cx="64" cy="64" rx="52" ry="38" fill="' + g + '" '
         'stroke="#1B2433" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
         '<ellipse cx="64" cy="64" rx="42" ry="29" fill="none" '
         'stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>',
         '<ellipse cx="64" cy="64" rx="52" ry="38" fill="none" '
         'stroke="#1B2433" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>']
    p.append(path_fill("M 18 76 Q 64 96 110 76 L 110 84 Q 100 100 64 102 Q 28 100 18 84 Z", gs))
    p.append(circ_fill(40, 64, 10, FAM["vermelho"][0]))
    p.append(circ(40, 64, 10, "none", sw=4))
    p.append(rect_fill(76, 50, 24, 16, 4, WHITE))
    p.append(rect(76, 50, 24, 16, 4, "none", sw=4))
    p.append(rect_fill(80, 58, 24, 16, 4, WHITE))
    p.append(rect(80, 58, 24, 16, 4, "none", sw=4))
    p.append(suit_heart(88, 66, 6, FAM["vermelho"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 roulette
def roulette():
    v, vs, vl = FAM["vermelho"]
    p = [circ_fill(64, 64, 50, v),
         shadow_cap_circle(64, 64, 50, 86, vs),
         light_line(36, 38, 50, 28, vl, sw=8),
         circ(64, 64, 50, "none")]
    import math as _m
    for i in range(8):
        ang = _m.radians(i * 45)
        x, y = round(64 + 38 * _m.cos(ang), 1), round(64 + 38 * _m.sin(ang), 1)
        c = WHITE if i % 2 == 0 else OUTLINE
        p.append(circ_fill(x, y, 6, c))
        p.append(circ(x, y, 6, "none", sw=4))
    p.append(circ_fill(64, 64, 24, WHITE))
    p.append(circ(64, 64, 24, "none", sw=4))
    p.append(circ_fill(64, 64, 7, FAM["amarelo"][0]))
    p.append(circ(64, 64, 7, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 roulette-wheel
def roulette_wheel():
    import math as _m
    v, vs, vl = FAM["vermelho"]
    pts = []
    for i in range(8):
        ang = _m.radians(-90 + i * 45)
        pts.append((round(64 + 48 * _m.cos(ang), 1), round(64 + 48 * _m.sin(ang), 1)))
    p = []
    for i in range(8):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 8]
        c = v if i % 2 == 0 else NEUTRAL_DARK
        p.append(path_fill(f"M 64 64 L {x1} {y1} A 48 48 0 0 1 {x2} {y2} Z", c))
    p.append(circ(64, 64, 48, "none"))
    p.append(circ_fill(64, 64, 16, FAM["amarelo"][0]))
    p.append(circ(64, 64, 16, "none", sw=4))
    p.append(circ_fill(64, 64, 6, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 bingo
def bingo():
    v, vs, vl = FAM["vermelho"]
    star_d, _ = star5_path(64, 76, 10, 4)
    p = [rect_fill(24, 14, 80, 100, 10, WHITE),
         rect_fill(24, 92, 80, 22, 10, NEUTRAL_LIGHT),
         rect(24, 14, 80, 100, 10, "none"),
         rect_fill(24, 14, 80, 20, 10, v),
         circ_fill(40, 24, 4, WHITE), circ_fill(56, 24, 4, WHITE),
         circ_fill(72, 24, 4, WHITE), circ_fill(88, 24, 4, WHITE)]
    for row in range(3):
        for col in range(3):
            x, y = 28 + col * 24, 40 + row * 24
            fill = NEUTRAL_LIGHT if (row + col) % 2 else WHITE
            p.append(rect_fill(x, y, 22, 22, 3, fill))
            p.append(rect(x, y, 22, 22, 3, "none", sw=4))
    p.append(path_fill(star_d, FAM["amarelo"][0]))
    p.append(path(star_d, "none", sw=4))
    p.append(circ_fill(40, 52, 3, OUTLINE))
    p.append(circ_fill(88, 100, 3, OUTLINE))
    p.append(sp(14, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- 29 bingo-ball
def bingo_ball():
    v, vs, vl = FAM["vermelho"]
    star_d, _ = star5_path(64, 64, 11, 5)
    p = ball(64, 64, 48, v, vs, vl)
    p.append(circ_fill(64, 64, 22, WHITE))
    p.append(circ(64, 64, 22, "none", sw=4))
    p.append(path_fill(star_d, FAM["amarelo"][0]))
    p.append(path(star_d, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 lottery
def lottery():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    star_d, _ = star5_path(38, 64, 14, 6)
    p = [rect_fill(14, 34, 100, 60, 10, a),
         rect_fill(14, 76, 100, 18, 10, a_s),
         rect(14, 34, 100, 60, 10, "none"),
         light_line(22, 42, 36, 40, a_l, sw=6),
         line(64, 34, 64, 94, OUTLINE, dash="6 6"),
         path_fill(star_d, v),
         path(star_d, "none", sw=4),
         circ_fill(78, 52, 4, OUTLINE), circ_fill(90, 52, 4, OUTLINE),
         circ_fill(102, 52, 4, OUTLINE),
         line(76, 76, 106, 76, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 31 lottery-ball
def lottery_ball():
    c, cs, cl = FAM["ciano"]
    p = ball(64, 64, 48, c, cs, cl)
    p.append(circ_fill(64, 64, 22, WHITE))
    p.append(circ(64, 64, 22, "none", sw=4))
    for (x, y) in [(64, 64), (52, 52), (76, 52), (52, 76), (76, 76)]:
        p.append(circ_fill(x, y, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 target-game
def target_game():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = [circ_fill(64, 64, 48, v),
         shadow_cap_circle(64, 64, 48, 84, vs),
         circ(64, 64, 48, "none"),
         circ_fill(64, 64, 36, WHITE),
         circ(64, 64, 36, "none", sw=4),
         circ_fill(64, 64, 24, b),
         circ(64, 64, 24, "none", sw=4),
         circ_fill(64, 64, 12, a),
         circ(64, 64, 12, "none", sw=4),
         double_line(100, 28, 72, 56, FAM["laranja"][0], w=8, ow=16),
         polygon("72,56 86,52 80,66", FAM["laranja"][0], sw=4),
         polygon("100,28 114,30 106,40", v, sw=4),
         sp(14, 14, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 33 dartboard
def dartboard():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = [circ_fill(64, 64, 48, NEUTRAL_DARK),
         shadow_cap_circle(64, 64, 48, 84, OUTLINE),
         circ(64, 64, 48, "none"),
         circ_fill(64, 64, 36, v),
         circ(64, 64, 36, "none", sw=4),
         circ_fill(64, 64, 24, WHITE),
         circ(64, 64, 24, "none", sw=4),
         circ_fill(64, 64, 12, g),
         circ(64, 64, 12, "none", sw=4),
         double_line(104, 24, 76, 52, FAM["laranja"][0], w=8, ow=16),
         polygon("76,52 90,48 84,62", FAM["laranja"][0], sw=4),
         polygon("104,24 118,26 110,36", v, sw=4),
         sp(14, 14, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 34 bowling-pin
def bowling_pin():
    v, vs, vl = FAM["vermelho"]
    d = ("M 64 16 Q 74 16 74 28 Q 74 38 70 46 Q 82 58 82 76 "
         "Q 82 100 64 100 Q 46 100 46 76 Q 46 58 58 46 Q 54 38 54 28 Q 54 16 64 16 Z")
    p = [path_fill(d, WHITE),
         path_fill("M 50 82 Q 64 88 78 82 L 78 92 Q 64 100 50 92 Z", NEUTRAL_MID),
         path(d, "none"),
         path_fill("M 56 44 Q 64 48 72 44 L 74 52 Q 64 56 54 52 Z", v),
         path_fill("M 54 56 Q 64 60 74 56 L 75 63 Q 64 67 53 63 Z", v),
         light_line(58, 26, 60, 20, WHITE, sw=5),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 35 bowling-ball
def bowling_ball():
    r, rs, rl = FAM["roxo"]
    p = ball(64, 64, 46, r, rs, rl)
    for (x, y) in [(52, 52), (70, 48), (62, 66)]:
        p.append(circ_fill(x, y, 5, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 pool-ball
def pool_ball():
    g, gs, gl = FAM["verde"]
    p = ball(64, 64, 46, g, gs, gl)
    p.append(circ_fill(64, 64, 20, WHITE))
    p.append(circ(64, 64, 20, "none", sw=4))
    p.append(circ_fill(64, 64, 6, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 pool-eight
def pool_eight():
    import math as _m
    p = [circ_fill(64, 64, 46, OUTLINE),
         shadow_cap_circle(64, 64, 46, 84, NEUTRAL_DARK),
         light_line(38, 40, 50, 30, NEUTRAL_LIGHT, sw=8),
         circ(64, 64, 46, "none"),
         circ_fill(64, 64, 20, WHITE),
         circ(64, 64, 20, "none", sw=4)]
    for i in range(8):
        ang = _m.radians(i * 45)
        x, y = round(64 + 12 * _m.cos(ang), 1), round(64 + 12 * _m.sin(ang), 1)
        p.append(circ_fill(x, y, 2, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 billiard
def billiard():
    b, bs, bl = FAM["azul"]
    p = [double_line(20, 24, 74, 70, FAM["laranja"][0], w=8, ow=16),
         circ_fill(28, 96, 9, FAM["vermelho"][0]),
         circ(28, 96, 9, "none", sw=4),
         circ_fill(48, 96, 9, FAM["amarelo"][0]),
         circ(48, 96, 9, "none", sw=4)]
    p += ball(88, 84, 16, b, bs, bl)
    p.append(circ_fill(88, 84, 5, WHITE))
    p.append(sp(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 39 joystick-pro
def joystick_pro():
    r, rs, rl = FAM["roxo"]
    p = [line(52, 76, 52, 36, OUTLINE, sw=8),
         rect_fill(46, 48, 12, 8, 4, FAM["ciano"][0]),
         rect(46, 48, 12, 8, 4, "none", sw=4),
         circ_fill(52, 28, 11, FAM["amarelo"][0]), circ(52, 28, 11, "none"),
         rect_fill(20, 76, 88, 30, 10, r),
         rect_fill(20, 92, 88, 14, 10, rs),
         rect(20, 76, 88, 30, 10, "none"),
         light_line(28, 84, 44, 82, rl, sw=6)]
    for (x, y, c) in [(70, 86, FAM["vermelho"][0]), (84, 86, FAM["amarelo"][0]),
                      (98, 86, FAM["verde"][0]), (77, 99, FAM["ciano"][0]),
                      (91, 99, FAM["rosa"][0])]:
        p.append(stick_btn(x, y, 5, c))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 vr-headset
def vr_headset():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(6, 58, 12, 16, 5, OUTLINE),
         rect_fill(110, 58, 12, 16, 5, OUTLINE),
         rect_fill(14, 44, 100, 44, 18, b),
         rect_fill(14, 72, 100, 16, 14, bs),
         rect(14, 44, 100, 44, 18, "none"),
         light_line(24, 52, 44, 50, bl, sw=6),
         circ_fill(44, 66, 14, WHITE), circ(44, 66, 14, "none", sw=4),
         circ_fill(44, 66, 6, OUTLINE),
         circ_fill(84, 66, 14, WHITE), circ(84, 66, 14, "none", sw=4),
         circ_fill(84, 66, 6, OUTLINE),
         rect_fill(56, 60, 16, 12, 6, bs),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 41 vr-controller
def vr_controller():
    r, rs, rl = FAM["roxo"]
    p = [circ_fill(64, 50, 26, FAM["roxo"][2]),
         shadow_cap_circle(64, 50, 26, 62, NEUTRAL_MID),
         circ(64, 50, 26, "none"),
         circ(64, 50, 14, "none", sw=4),
         rect_fill(56, 70, 16, 38, 8, r),
         rect_fill(56, 94, 16, 14, 8, rs),
         rect(56, 70, 16, 38, 8, "none"),
         circ_fill(64, 60, 5, FAM["verde"][0]),
         circ(64, 60, 5, "none", sw=4),
         circ_fill(60, 82, 4, FAM["amarelo"][0]),
         circ_fill(68, 82, 4, FAM["vermelho"][0]),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 42 console
def console():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(16, 44, 96, 44, 10, NEUTRAL_DARK),
         rect_fill(16, 78, 96, 10, 8, OUTLINE),
         rect(16, 44, 96, 44, 10, "none"),
         rect_fill(20, 48, 88, 6, 3, bl),
         line(28, 58, 100, 58, NEUTRAL_LIGHT),
         line(28, 68, 52, 68, NEUTRAL_MID),
         line(28, 74, 52, 74, NEUTRAL_MID),
         circ_fill(96, 71, 5, FAM["verde"][0]),
         circ(96, 71, 5, "none", sw=4),
         rect_fill(24, 88, 12, 8, 3, OUTLINE),
         rect_fill(92, 88, 12, 8, 3, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 43 console-handheld
def console_handheld():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(12, 40, 104, 48, 14, b),
         rect_fill(12, 72, 104, 16, 14, bs),
         rect(12, 40, 104, 48, 14, "none"),
         light_line(20, 48, 36, 46, bl, sw=6),
         rect_fill(44, 48, 40, 32, 6, FAM["ciano"][2]),
         rect(44, 48, 40, 32, 6, "none", sw=4),
         circ_fill(56, 58, 3, OUTLINE), circ_fill(70, 66, 3, OUTLINE),
         line(50, 74, 78, 74, OUTLINE),
         dpad(28, 64, arm=9, half=3),
         stick_btn(94, 56, 5, FAM["vermelho"][0]),
         stick_btn(102, 66, 5, FAM["verde"][0]),
         stick_btn(94, 76, 5, FAM["amarelo"][0]),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 44 game-cartridge
def game_cartridge():
    b, bs, bl = FAM["azul"]
    d = ("M 36 20 H 92 V 40 Q 100 40 100 48 V 100 Q 100 108 92 108 "
         "H 36 Q 28 108 28 100 V 28 Q 28 20 36 20 Z")
    p = [path_fill(d, NEUTRAL_MID),
         path_fill("M 28 88 L 100 88 L 100 100 Q 100 108 92 108 H 36 Q 28 108 28 100 Z", NEUTRAL_DARK),
         path(d, "none"),
         rect_fill(48, 20, 32, 10, 4, NEUTRAL_DARK),
         rect_fill(38, 52, 52, 40, 6, b),
         rect(38, 52, 52, 40, 6, "none", sw=4),
         light_line(44, 60, 56, 58, bl, sw=5),
         line(46, 72, 82, 72, WHITE),
         line(46, 82, 70, 82, WHITE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 45 game-disc
def game_disc():
    c, cs, cl = FAM["ciano"]
    p = [circ_fill(64, 64, 48, c),
         shadow_cap_circle(64, 64, 48, 84, cs),
         light_line(36, 44, 52, 32, cl, sw=8),
         circ(64, 64, 48, "none"),
         circ(64, 64, 34, "none", sw=4),
         circ_fill(64, 64, 12, WHITE),
         circ(64, 64, 12, "none", sw=4),
         circ_fill(64, 64, 5, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 46 save-game
def save_game():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(24, 20, 80, 88, 8, b),
         rect_fill(24, 88, 80, 20, 8, bs),
         rect(24, 20, 80, 88, 8, "none"),
         rect_fill(44, 20, 40, 28, 6, NEUTRAL_MID),
         rect(44, 20, 40, 28, 6, "none", sw=4),
         rect_fill(56, 20, 16, 20, 3, OUTLINE),
         rect_fill(34, 60, 60, 34, 6, WHITE),
         rect(34, 60, 60, 34, 6, "none", sw=4),
         line(42, 72, 86, 72, OUTLINE),
         line(42, 84, 72, 84, OUTLINE),
         sp(14, 14, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 47 trophy-game
def trophy_game():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    star_d, _ = star5_path(64, 48, 12, 5)
    cup = "M 40 28 H 88 V 48 Q 88 70 64 70 Q 40 70 40 48 Z"
    p = [path("M 40 38 Q 20 38 22 54 Q 24 66 42 62", "none", sw=6),
         path("M 88 38 Q 108 38 106 54 Q 104 66 86 62", "none", sw=6),
         path_fill(cup, a),
         path_fill("M 40 56 Q 40 70 64 70 Q 88 70 88 56 L 88 62 Q 84 70 64 70 Q 44 70 40 62 Z", a_s),
         path(cup, "none"),
         path_fill(star_d, o),
         path(star_d, "none", sw=4),
         rect_fill(58, 70, 12, 14, 4, a_s),
         rect(58, 70, 12, 14, 4, "none", sw=4),
         rect_fill(44, 84, 40, 12, 5, o),
         rect(44, 84, 40, 12, 5, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 48 leaderboard
def leaderboard():
    a, a_s, a_l = FAM["amarelo"]
    star_d, _ = star5_path(64, 40, 10, 4)
    p = [rect_fill(20, 72, 24, 36, 4, NEUTRAL_MID),
         rect(20, 72, 24, 36, 4, "none", sw=4),
         rect_fill(52, 52, 24, 56, 4, a),
         rect_fill(52, 92, 24, 16, 4, a_s),
         rect(52, 52, 24, 56, 4, "none", sw=4),
         rect_fill(84, 84, 24, 24, 4, FAM["laranja"][0]),
         rect(84, 84, 24, 24, 4, "none", sw=4),
         path_fill(star_d, a),
         path(star_d, "none", sw=4),
         circ_fill(32, 88, 4, WHITE),
         circ_fill(96, 96, 4, WHITE),
         circ_fill(64, 68, 4, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 49 leaderboard-crown
def leaderboard_crown():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    crown = "30,52 38,26 52,44 64,22 76,44 90,26 98,52 94,66 34,66"
    p = [polygon(crown, a),
         rect_fill(34, 66, 60, 8, 4, o),
         rect(34, 66, 60, 8, 4, "none", sw=4),
         circ_fill(52, 56, 4, FAM["vermelho"][0]),
         circ_fill(64, 58, 4, FAM["verde"][0]),
         circ_fill(76, 56, 4, FAM["azul"][0]),
         rect_fill(28, 84, 20, 24, 4, NEUTRAL_MID),
         rect(28, 84, 20, 24, 4, "none", sw=4),
         rect_fill(54, 84, 20, 24, 4, a),
         rect(54, 84, 20, 24, 4, "none", sw=4),
         rect_fill(80, 84, 20, 24, 4, o),
         rect(80, 84, 20, 24, 4, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 50 xp-badge
def xp_badge():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    star_d, _ = star5_path(64, 60, 20, 8)
    shield = "M 64 14 L 100 26 V 62 Q 100 92 64 108 Q 28 92 28 62 V 26 Z"
    p = [path_fill(shield, b),
         path_fill("M 28 78 Q 28 92 64 108 Q 100 92 100 78 L 100 86 Q 96 100 64 112 Q 32 100 28 86 Z", bs),
         light_line(38, 30, 50, 24, bl, sw=6),
         path(shield, "none"),
         path_fill(star_d, a),
         path(star_d, "none", sw=4),
         circ_fill(44, 36, 4, WHITE),
         circ_fill(84, 36, 4, WHITE),
         sp()]
    return "".join(p)

GAMES = [
    ("game-controller", game_controller), ("controller-pro", controller_pro),
    ("controller-wireless", controller_wireless), ("arcade", arcade),
    ("arcade-stick", arcade_stick), ("arcade-machine", arcade_machine),
    ("maze-game", maze_game), ("blocks-game", blocks_game), ("puzzle", puzzle),
    ("puzzle-piece", puzzle_piece), ("chess-board", chess_board),
    ("chess-pawn", chess_pawn), ("chess-queen", chess_queen),
    ("chess-king", chess_king), ("chess-rook", chess_rook),
    ("chess-bishop", chess_bishop), ("card-ace", card_ace),
    ("card-king", card_king), ("card-queen", card_queen),
    ("card-jack", card_jack), ("card-joker", card_joker),
    ("cards-deck", cards_deck), ("cards-hand", cards_hand),
    ("poker-chip", poker_chip), ("poker-table", poker_table),
    ("roulette", roulette), ("roulette-wheel", roulette_wheel),
    ("bingo", bingo), ("bingo-ball", bingo_ball), ("lottery", lottery),
    ("lottery-ball", lottery_ball), ("target-game", target_game),
    ("dartboard", dartboard), ("bowling-pin", bowling_pin),
    ("bowling-ball", bowling_ball), ("pool-ball", pool_ball),
    ("pool-eight", pool_eight), ("billiard", billiard),
    ("joystick-pro", joystick_pro), ("vr-headset", vr_headset),
    ("vr-controller", vr_controller), ("console", console),
    ("console-handheld", console_handheld), ("game-cartridge", game_cartridge),
    ("game-disc", game_disc), ("save-game", save_game),
    ("trophy-game", trophy_game), ("leaderboard", leaderboard),
    ("leaderboard-crown", leaderboard_crown), ("xp-badge", xp_badge),
]

if __name__ == "__main__":
    assert len(GAMES) == 50, len(GAMES)
    for name, fn in GAMES:
        save(name, fn())
