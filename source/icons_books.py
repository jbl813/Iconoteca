#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de LIVROS E LITERATURA (Expansão 2).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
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
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def tlines(x, y, w, n, gap=10, color=OUTLINE, sw=4):
    """n linhas horizontais de texto (traços, nunca letras)."""
    return "".join(line(x, y + i * gap, x + w, y + i * gap, color, sw=sw)
                   for i in range(n))

def cbase(x, y, w, h, rx, base, sh, li):
    """Capa/livro: base sem traço, sombra inferior, luz superior esquerda."""
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x + 3, y + round(h * 0.62), w - 6,
                      h - round(h * 0.62) - 3, 4, sh),
            light_line(x + 10, y + 12, x + 26, y + 8, li, sw=8)]

def cout(x, y, w, h, rx):
    return rect(x, y, w, h, rx, "none")

def heart(cx, cy, s, fill):
    """Coração centrado em (cx,cy), meia-largura s."""
    u = s / 16.0
    X = lambda dx: round(cx + dx * u, 1)
    Y = lambda dy: round(cy + dy * u, 1)
    d = (f"M {X(0)} {Y(12)} C {X(-16)} {Y(-2)} {X(-12)} {Y(-14)} {X(-4)} {Y(-12)} "
         f"C {X(-1)} {Y(-11)} {X(0)} {Y(-8)} {X(0)} {Y(-8)} "
         f"C {X(0)} {Y(-8)} {X(1)} {Y(-11)} {X(4)} {Y(-12)} "
         f"C {X(12)} {Y(-14)} {X(16)} {Y(-2)} {X(0)} {Y(12)} Z")
    return path(d, fill)

OPEN_COVER = ("M 18 38 Q 42 30 64 42 Q 86 30 110 38 L 110 96 "
              "Q 86 88 64 100 Q 42 88 18 96 Z")
OPEN_SHADOW = ("M 18 80 Q 42 74 64 86 Q 86 74 110 80 L 110 96 "
               "Q 86 88 64 100 Q 42 88 18 96 Z")

def open_book_parts(cover, sh, li):
    """Livro aberto: capa, sombra, luz, contorno, páginas brancas, vinco."""
    p = []
    p.append(path_fill(OPEN_COVER, cover))
    p.append(path_fill(OPEN_SHADOW, sh))
    p.append(light_line(28, 44, 44, 38, li, sw=8))
    p.append(path(OPEN_COVER, "none"))
    p.append(path_fill("M 25 44 Q 44 38 60 46 L 60 92 Q 44 86 25 90 Z", WHITE))
    p.append(path("M 25 44 Q 44 38 60 46 L 60 92 Q 44 86 25 90 Z", "none", sw=4))
    p.append(path_fill("M 103 44 Q 84 38 68 46 L 68 92 Q 84 86 103 90 Z", WHITE))
    p.append(path("M 103 44 Q 84 38 68 46 L 68 92 Q 84 86 103 90 Z", "none", sw=4))
    p.append(line(64, 46, 64, 98, OUTLINE))
    return p

# ---------------------------------------------------------------- 1 open-book
def open_book():
    b, bs, bl = FAM["azul"]
    p = open_book_parts(b, bs, bl)
    p.append(tlines(32, 58, 20, 3))
    p.append(tlines(76, 58, 20, 3))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 closed-book
def closed_book():
    r, rs, rl = FAM["vermelho"]
    p = []
    p += cbase(30, 16, 68, 96, 8, r, rs, rl)
    # lombada (faixa escura à esquerda) e páginas na borda direita
    p.append(rect_fill(33, 16, 13, 96, 6, rs))
    p.append(rect_fill(88, 22, 8, 84, 3, WHITE))
    p.append(rect(88, 22, 8, 84, 3, "none", sw=4))
    p.append(cout(30, 16, 68, 96, 8))
    p.append(tlines(54, 36, 26, 2))
    p.append(rect_fill(54, 62, 26, 14, 4, FAM["amarelo"][0]))
    p.append(rect(54, 62, 26, 14, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 book-open-pages
def book_open_pages():
    g, gs, gl = FAM["verde"]
    p = open_book_parts(g, gs, gl)
    # arcos de páginas folheadas sobre cada página
    p.append(path("M 28 52 Q 44 46 60 52", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 28 62 Q 44 56 60 62", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 68 52 Q 84 46 100 52", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 68 62 Q 84 56 100 62", "none", sw=4, stroke=OUTLINE))
    p.append(tlines(32, 74, 20, 2))
    p.append(tlines(76, 74, 20, 2))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 book-cover
def book_cover():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(34, 14, 60, 100, 8, b, bs, bl)
    d, _pts = star5_path(64, 62, 20, 9)
    p.append(path(d, FAM["amarelo"][0]))
    p.append(cout(34, 14, 60, 100, 8))
    p.append(tlines(46, 28, 36, 1))
    p.append(tlines(52, 100, 24, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 book-spine
def book_spine():
    r, rs, rl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    # lombadas vizinhas (mais baixas) + lombada principal ao centro
    p += cbase(16, 24, 24, 84, 6, b, bs, bl)
    p.append(cout(16, 24, 24, 84, 6))
    p += cbase(88, 24, 24, 84, 6, g, gs, gl)
    p.append(cout(88, 24, 24, 84, 6))
    p += cbase(44, 10, 40, 108, 8, r, rs, rl)
    p.append(rect_fill(47, 28, 34, 8, 3, FAM["amarelo"][0]))
    p.append(rect_fill(47, 90, 34, 8, 3, FAM["amarelo"][0]))
    p.append(cout(44, 10, 40, 108, 8))
    p.append(tlines(52, 52, 24, 3, gap=9))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 book-stack
def book_stack():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    # três livros deitados, um sobre o outro
    for (x, y, w, base, sh, li) in [
            (18, 84, 92, b, bs, bl), (22, 58, 84, r, rs, rl),
            (26, 32, 76, g, gs, gl)]:
        p += cbase(x, y, w, 22, 6, base, sh, li)
        p.append(rect_fill(x + w - 14, y + 3, 10, 16, 3, WHITE))
        p.append(rect(x + w - 14, y + 3, 10, 16, 3, "none", sw=4))
        p.append(cout(x, y, w, 22, 6))
    p.append(tlines(34, 40, 40, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 book-pile
def book_pile():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    # livro de baixo, deitado
    p += cbase(20, 88, 88, 20, 6, b, bs, bl)
    p.append(cout(20, 88, 88, 20, 6))
    # livro do meio, inclinado para a direita
    p.append(path_fill("M 24 82 L 102 70 L 106 88 L 28 100 Z", r))
    p.append(path_fill("M 28 92 L 104 81 L 106 88 L 28 100 Z", rs))
    p.append(path("M 24 82 L 102 70 L 106 88 L 28 100 Z", "none"))
    p.append(line(32, 82, 96, 72, OUTLINE))
    # livro de cima, inclinado para a esquerda
    p.append(path_fill("M 34 56 L 96 64 L 92 80 L 30 72 Z", g))
    p.append(path_fill("M 31 66 L 93 74 L 92 80 L 30 72 Z", gs))
    p.append(path("M 34 56 L 96 64 L 92 80 L 30 72 Z", "none"))
    p.append(line(40, 62, 88, 68, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 bookmark
def bookmark():
    r, rs, rl = FAM["vermelho"]
    p = []
    p.append(path_fill("M 42 10 L 86 10 L 86 106 L 64 90 L 42 106 Z", r))
    p.append(path_fill("M 42 88 L 64 74 L 86 88 L 86 106 L 64 90 L 42 106 Z", rs))
    p.append(light_line(50, 22, 56, 16, rl, sw=8))
    p.append(rect_fill(42, 18, 44, 8, 3, FAM["amarelo"][0]))
    p.append(circ_fill(64, 42, 9, FAM["amarelo"][0]))
    p.append(circ(64, 42, 9, "none", sw=4))
    p.append(path("M 42 10 L 86 10 L 86 106 L 64 90 L 42 106 Z", "none"))
    p.append(line(64, 58, 64, 74, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 bookmark-ribbon
def bookmark_ribbon():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(30, 14, 68, 100, 8, b, bs, bl)
    p.append(cout(30, 14, 68, 100, 8))
    p.append(tlines(40, 34, 28, 3))
    p.append(rect_fill(40, 76, 28, 12, 4, FAM["amarelo"][0]))
    p.append(rect(40, 76, 28, 12, 4, "none", sw=4))
    # fita pendurada na borda direita da capa
    p.append(path_fill("M 76 14 L 92 14 L 92 96 L 84 88 L 76 96 Z", FAM["vermelho"][0]))
    p.append(path("M 76 14 L 92 14 L 92 96 L 84 88 L 76 96 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 library
def library():
    r, rs, rl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # frontão triangular + janela redonda
    p.append(polygon("14,52 64,18 114,52", r))
    p.append(circ_fill(64, 40, 7, WHITE))
    p.append(circ(64, 40, 7, "none", sw=4))
    # friso
    p.append(rect_fill(20, 52, 88, 10, 3, a))
    p.append(rect(20, 52, 88, 10, 3, "none", sw=4))
    # três colunas
    for x in (28, 58, 88):
        p.append(rect_fill(x, 62, 12, 30, 3, WHITE))
        p.append(rect(x, 62, 12, 30, 3, "none", sw=4))
    # degraus
    p.append(rect_fill(18, 92, 92, 8, 3, NEUTRAL_MID))
    p.append(rect(18, 92, 92, 8, 3, "none", sw=4))
    p.append(rect_fill(12, 100, 104, 10, 3, NEUTRAL_DARK))
    p.append(rect(12, 100, 104, 10, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 library-card
def library_card():
    r, rs, rl = FAM["vermelho"]
    p = []
    p += cbase(14, 30, 100, 68, 8, WHITE, NEUTRAL_MID, WHITE)
    p.append(path_fill("M 14 38 Q 14 30 22 30 L 106 30 Q 114 30 114 38 L 114 46 L 14 46 Z", r))
    p.append(cout(14, 30, 100, 68, 8))
    p.append(tlines(24, 58, 56, 3))
    p.append(circ_fill(96, 82, 10, FAM["azul"][2]))
    p.append(circ(96, 82, 10, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 reading
def reading():
    b, bs, bl = FAM["azul"]
    p = []
    # cabeça da pessoa leitora
    p.append(circ_fill(64, 36, 24, FAM["laranja"][2]))
    p.append(shadow_cap_circle(64, 36, 24, 36 + 11, FAM["laranja"][0]))
    p.append(light_line(48, 24, 56, 18, WHITE, sw=8))
    p.append(path_fill("M 40 34 Q 40 12 64 12 Q 88 12 88 34 Q 78 24 64 24 Q 50 24 40 34 Z", OUTLINE))
    p.append(circ(64, 36, 24, "none"))
    p.append(circ_fill(54, 38, 3, OUTLINE))
    p.append(circ_fill(74, 38, 3, OUTLINE))
    # livro aberto nas mãos
    p.append(path_fill("M 16 74 Q 40 66 64 76 Q 88 66 112 74 L 112 102 Q 88 94 64 104 Q 40 94 16 102 Z", b))
    p.append(path_fill("M 16 94 Q 40 88 64 96 Q 88 88 112 94 L 112 102 Q 88 94 64 104 Q 40 94 16 102 Z", bs))
    p.append(path("M 16 74 Q 40 66 64 76 Q 88 66 112 74 L 112 102 Q 88 94 64 104 Q 40 94 16 102 Z", "none"))
    p.append(path_fill("M 23 79 Q 42 73 60 81 L 60 96 Q 42 90 23 94 Z", WHITE))
    p.append(path("M 23 79 Q 42 73 60 81 L 60 96 Q 42 90 23 94 Z", "none", sw=4))
    p.append(path_fill("M 105 79 Q 86 73 68 81 L 68 96 Q 86 90 105 94 Z", WHITE))
    p.append(path("M 105 79 Q 86 73 68 81 L 68 96 Q 86 90 105 94 Z", "none", sw=4))
    p.append(line(64, 79, 64, 102, OUTLINE))
    p.append(tlines(30, 84, 20, 2, gap=8))
    p.append(tlines(78, 84, 20, 2, gap=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 reading-glasses
def reading_glasses():
    b, bs, bl = FAM["azul"]
    p = []
    for cx in (40, 88):
        p.append(circ_fill(cx, 64, 22, bl))
        p.append(shadow_cap_circle(cx, 64, 22, 64 + 10, bs))
        p.append(light_line(cx - 12, 50, cx - 4, 44, WHITE, sw=8))
        p.append(circ(cx, 64, 22, "none"))
    # ponte + hastes
    p.append(path("M 60 58 Q 64 52 68 58", "none", sw=5, stroke=OUTLINE))
    p.append(line(20, 58, 10, 50, OUTLINE, sw=5))
    p.append(line(108, 58, 118, 50, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 reading-lamp
def reading_lamp():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # base
    p.append(rect_fill(16, 104, 48, 10, 5, NEUTRAL_DARK))
    p.append(rect(16, 104, 48, 10, 5, "none", sw=4))
    # braço curvo
    p.append(double_path("M 40 104 C 40 78 56 66 72 56", b, w=10, ow=18))
    # cúpula
    p.append(polygon("62,42 104,16 118,36 78,58", a))
    p.append(circ_fill(88, 62, 6, WHITE))
    p.append(circ(88, 62, 6, "none", sw=4))
    # raios de luz
    p.append(line(80, 74, 74, 88, a_s, sw=4))
    p.append(line(90, 76, 90, 90, a_s, sw=4))
    p.append(line(100, 72, 106, 86, a_s, sw=4))
    p.append(sp(112, 96, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 novel
def novel():
    v, vs, vl = FAM["roxo"]
    p = []
    p += cbase(32, 14, 64, 100, 8, v, vs, vl)
    p.append(rect_fill(35, 30, 58, 10, 3, FAM["amarelo"][0]))
    p.append(cout(32, 14, 64, 100, 8))
    # fita-marcador pendurada no centro
    p.append(path_fill("M 58 14 L 70 14 L 70 60 L 64 52 L 58 60 Z", FAM["vermelho"][0]))
    p.append(path("M 58 14 L 70 14 L 70 60 L 64 52 L 58 60 Z", "none", sw=4))
    p.append(tlines(42, 74, 44, 2))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 novel-cover
def novel_cover():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(34, 14, 60, 100, 8, b, bs, bl)
    p.append(circ_fill(64, 46, 11, FAM["amarelo"][0]))
    p.append(circ(64, 46, 11, "none", sw=4))
    p.append(path_fill("M 34 78 Q 50 64 64 76 Q 78 64 94 78 L 94 114 L 34 114 Z", FAM["verde"][0]))
    p.append(path("M 34 78 Q 50 64 64 76 Q 78 64 94 78", "none", sw=4, stroke=OUTLINE))
    p.append(cout(34, 14, 60, 100, 8))
    p.append(tlines(44, 26, 40, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 poetry
def poetry():
    g, gs, gl = FAM["verde"]
    p = []
    p += cbase(32, 16, 64, 96, 8, g, gs, gl)
    p.append(heart(64, 56, 16, FAM["rosa"][0]))
    p.append(cout(32, 16, 64, 96, 8))
    p.append(tlines(44, 92, 40, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 poetry-book
def poetry_book():
    v, vs, vl = FAM["roxo"]
    p = open_book_parts(v, vs, vl)
    # versos ondulados em vez de linhas retas
    p.append(path("M 32 58 Q 38 52 44 58 Q 50 64 56 58", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 32 70 Q 38 64 44 70 Q 50 76 56 70", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 72 58 Q 78 52 84 58 Q 90 64 96 58", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 72 70 Q 78 64 84 70 Q 90 76 96 70", "none", sw=4, stroke=OUTLINE))
    # florzinha acima do vinco
    for (fx, fy) in [(64, 20), (72, 28), (64, 36), (56, 28)]:
        p.append(circ_fill(fx, fy, 5, FAM["rosa"][2]))
        p.append(circ(fx, fy, 5, "none", sw=4))
    p.append(circ_fill(64, 28, 4, FAM["amarelo"][0]))
    p.append(circ(64, 28, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 comic
def comic():
    r, rs, rl = FAM["vermelho"]
    p = []
    p += cbase(26, 34, 62, 78, 8, r, rs, rl)
    p.append(cout(26, 34, 62, 78, 8))
    p.append(tlines(36, 52, 42, 2))
    p.append(rect_fill(36, 76, 42, 12, 4, FAM["amarelo"][0]))
    p.append(rect(36, 76, 42, 12, 4, "none", sw=4))
    # balão de fala com estrela
    p.append(rect_fill(64, 14, 48, 38, 12, WHITE))
    p.append(polygon("76,52 84,66 92,52", WHITE, sw=4))
    p.append(rect(64, 14, 48, 38, 12, "none", sw=4))
    d, _pts = star5_path(88, 33, 12, 5)
    p.append(path(d, FAM["amarelo"][0], sw=4))
    p.append(sp(20, 20))
    return "".join(p)

# ---------------------------------------------------------------- 20 comic-book
def comic_book():
    b, bs, bl = FAM["azul"]
    p = open_book_parts(b, bs, bl)
    # painéis de quadrinhos nas páginas
    panels = [(28, 48, FAM["amarelo"][2]), (28, 70, FAM["verde"][2]),
              (72, 48, FAM["rosa"][2]), (72, 70, FAM["ciano"][2])]
    for (x, y, fill) in panels:
        p.append(rect_fill(x, y, 28, 18, 3, fill))
        p.append(rect(x, y, 28, 18, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 manga
def manga():
    v, vs, vl = FAM["roxo"]
    p = []
    p += cbase(32, 14, 64, 100, 8, v, vs, vl)
    # olho grande estilo mangá
    p.append('<ellipse cx="64" cy="52" rx="18" ry="14" fill="#FFFFFF" stroke="#1B2433" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(circ_fill(64, 52, 7, OUTLINE))
    p.append(circ_fill(61, 49, 2, WHITE))
    p.append(cout(32, 14, 64, 100, 8))
    p.append(tlines(42, 86, 44, 2, gap=9))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 manga-book
def manga_book():
    r, rs, rl = FAM["vermelho"]
    p = open_book_parts(r, rs, rl)
    # estrela de ação na página esquerda, linhas de velocidade na direita
    d, _pts = star5_path(44, 66, 11, 5)
    p.append(path(d, FAM["amarelo"][0], sw=4))
    p.append(line(76, 52, 100, 42, OUTLINE))
    p.append(line(76, 62, 100, 58, OUTLINE))
    p.append(line(76, 72, 98, 80, OUTLINE))
    p.append(tlines(32, 84, 20, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 magazine
def magazine():
    c, cs, cl = FAM["ciano"]
    p = []
    p += cbase(32, 12, 64, 104, 8, c, cs, cl)
    # foto da capa: céu, sol e morro
    p.append(rect_fill(40, 30, 48, 40, 4, FAM["azul"][0]))
    p.append(rect(40, 30, 48, 40, 4, "none", sw=4))
    p.append(circ_fill(76, 42, 7, FAM["amarelo"][0]))
    p.append(circ(76, 42, 7, "none", sw=4))
    p.append(path("M 40 62 Q 54 52 64 60 Q 74 52 88 60", "none", sw=4, stroke=FAM["verde"][0]))
    p.append(cout(32, 12, 64, 104, 8))
    p.append(tlines(40, 80, 48, 2, gap=9))
    # código de barras no rodapé
    for x in (78, 83, 88, 93):
        p.append(line(x, 96, x, 108, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 newspaper
def newspaper():
    p = []
    p += cbase(14, 30, 100, 68, 8, WHITE, NEUTRAL_MID, WHITE)
    p.append(path_fill("M 14 38 Q 14 30 22 30 L 106 30 Q 114 30 114 38 L 114 44 L 14 44 Z", OUTLINE))
    p.append(line(24, 37, 104, 37, WHITE, sw=4))
    p.append(cout(14, 30, 100, 68, 8))
    p.append(line(64, 44, 64, 98, OUTLINE))
    p.append(tlines(22, 56, 34, 3, gap=9))
    p.append(tlines(72, 56, 34, 3, gap=9))
    p.append(rect_fill(22, 84, 34, 10, 3, FAM["azul"][2]))
    p.append(rect(22, 84, 34, 10, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 newspaper-stand
def newspaper_stand():
    r, rs, rl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    # toldo listrado
    p.append(polygon("14,46 114,46 104,24 24,24", r))
    for x in (38, 60, 82):
        p.append(polygon(f"{x},46 {x+8},46 {x+6},24 {x-2},24", WHITE))
    p.append(polygon("14,46 114,46 104,24 24,24", "none"))
    # jornais sobre o balcão
    for x in (28, 76):
        p.append(rect_fill(x, 52, 24, 14, 3, WHITE))
        p.append(rect(x, 52, 24, 14, 3, "none", sw=4))
        p.append(line(x + 4, 59, x + 20, 59, OUTLINE))
    # balcão + pernas
    p += cbase(18, 68, 92, 32, 6, b, bs, bl)
    p.append(cout(18, 68, 92, 32, 6))
    p.append(rect_fill(24, 100, 10, 12, 2, NEUTRAL_DARK))
    p.append(rect(24, 100, 10, 12, 2, "none", sw=4))
    p.append(rect_fill(94, 100, 10, 12, 2, NEUTRAL_DARK))
    p.append(rect(94, 100, 10, 12, 2, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 journal
def journal():
    o, os_, ol = FAM["laranja"]
    p = []
    p += cbase(32, 14, 64, 100, 8, o, os_, ol)
    # elástico vertical à direita
    p.append(rect_fill(82, 14, 8, 100, 4, NEUTRAL_DARK))
    p.append(cout(32, 14, 64, 100, 8))
    # etiqueta central
    p.append(rect_fill(42, 52, 32, 18, 4, WHITE))
    p.append(rect(42, 52, 32, 18, 4, "none", sw=4))
    p.append(line(48, 61, 68, 61, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 diary
def diary():
    r, rs, rl = FAM["rosa"]
    p = []
    p += cbase(32, 14, 64, 100, 8, r, rs, rl)
    p.append(heart(64, 44, 13, FAM["vermelho"][0]))
    # cadeadinho no rodapé da capa
    p.append(path("M 56 84 A 8 8 0 0 1 72 84", "none", sw=5, stroke=OUTLINE))
    p.append(rect_fill(52, 84, 24, 18, 4, FAM["amarelo"][0]))
    p.append(rect(52, 84, 24, 18, 4, "none", sw=4))
    p.append(circ_fill(64, 93, 3, OUTLINE))
    p.append(cout(32, 14, 64, 100, 8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 diary-lock
def diary_lock():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += cbase(24, 26, 80, 80, 8, b, bs, bl)
    p.append(cout(24, 26, 80, 80, 8))
    # cadeado grande ao centro
    p.append(path("M 50 64 A 14 14 0 0 1 78 64", "none", sw=8, stroke=OUTLINE))
    p.append(rect_fill(42, 64, 44, 38, 8, a))
    p.append(rect_fill(45, 92, 38, 7, 3, a_s))
    p.append(light_line(50, 70, 56, 66, a_l, sw=8))
    p.append(rect(42, 64, 44, 38, 8, "none"))
    p.append(circ_fill(64, 80, 4, OUTLINE))
    p.append(line(64, 84, 64, 92, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 notebook
def notebook():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(30, 14, 68, 100, 8, b, bs, bl)
    p.append(cout(30, 14, 68, 100, 8))
    # etiqueta superior + linhas brancas na capa
    p.append(rect_fill(40, 26, 48, 18, 4, WHITE))
    p.append(rect(40, 26, 48, 18, 4, "none", sw=4))
    p.append(line(48, 35, 80, 35, OUTLINE))
    p.append(tlines(40, 58, 48, 3, color=WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 notebook-spiral
def notebook_spiral():
    g, gs, gl = FAM["verde"]
    p = []
    p += cbase(30, 14, 80, 100, 8, g, gs, gl)
    p.append(cout(30, 14, 80, 100, 8))
    # argolas da espiral na borda esquerda
    for y in (28, 46, 64, 82, 100):
        p.append(circ(30, y, 6, WHITE, sw=4))
    p.append(tlines(48, 34, 48, 4, color=WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 notepad
def notepad():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(28, 20, 72, 90, 8, WHITE, NEUTRAL_MID, WHITE)
    p.append(path_fill("M 28 28 Q 28 20 36 20 L 92 20 Q 100 20 100 28 L 100 34 L 28 34 Z", b))
    # presilha no topo
    p.append(rect_fill(56, 14, 16, 12, 4, NEUTRAL_DARK))
    p.append(rect(56, 14, 16, 12, 4, "none", sw=4))
    p.append(cout(28, 20, 72, 90, 8))
    p.append(tlines(38, 48, 52, 4, gap=11))
    # canto inferior dobrado
    p.append(path_fill("M 100 94 L 88 110 L 100 110 Z", NEUTRAL_MID))
    p.append(path("M 100 94 L 88 110 L 100 110 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 notepad-lines
def notepad_lines():
    p = []
    p += cbase(28, 14, 72, 100, 8, WHITE, NEUTRAL_MID, WHITE)
    # margem vermelha vertical
    p.append(line(42, 20, 42, 108, FAM["vermelho"][0], sw=4))
    p.append(cout(28, 14, 72, 100, 8))
    p.append(tlines(50, 28, 42, 6, gap=11))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 pen
def pen():
    b, bs, bl = FAM["azul"]
    p = []
    # corpo diagonal
    p.append(double_path("M 38 94 L 90 42", b, w=14, ow=24))
    # ponta cônica + bolinha
    p.append(polygon("28,104 44,96 38,86", NEUTRAL_MID, sw=4))
    p.append(circ_fill(28, 104, 3, OUTLINE))
    # botão de clique na ponta superior
    p.append(double_line(90, 42, 100, 32, FAM["vermelho"][0], w=8, ow=16))
    # anel dourado perto do topo
    p.append(line(82, 38, 90, 46, OUTLINE, sw=10))
    p.append(line(82, 38, 90, 46, FAM["amarelo"][0], sw=6))
    p.append(sp(18, 20))
    return "".join(p)

# ---------------------------------------------------------------- 34 fountain-pen
def fountain_pen():
    v, vs, vl = FAM["roxo"]
    p = []
    # corpo diagonal
    p.append(double_path("M 40 92 L 96 36", v, w=14, ow=24))
    # pena dourada (nib) na ponta inferior
    p.append(path_fill("M 28 104 Q 40 100 48 86 Q 44 76 36 80 Q 28 90 28 104 Z", FAM["amarelo"][0]))
    p.append(path("M 28 104 Q 40 100 48 86 Q 44 76 36 80 Q 28 90 28 104 Z", "none", sw=4))
    p.append(line(32, 100, 44, 84, OUTLINE))
    p.append(circ_fill(40, 88, 3, OUTLINE))
    # anel dourado + arremate no topo
    p.append(line(84, 38, 92, 46, OUTLINE, sw=10))
    p.append(line(84, 38, 92, 46, FAM["amarelo"][0], sw=6))
    p.append(circ_fill(98, 34, 5, FAM["amarelo"][0]))
    p.append(circ(98, 34, 5, "none", sw=4))
    p.append(sp(18, 20))
    return "".join(p)

# ---------------------------------------------------------------- 35 ballpoint
def ballpoint():
    b, bs, bl = FAM["azul"]
    p = []
    # folha atrás da caneta
    p += cbase(18, 24, 92, 84, 8, WHITE, NEUTRAL_MID, WHITE)
    p.append(cout(18, 24, 92, 84, 8))
    p.append(tlines(28, 40, 40, 4, gap=12))
    # caneta vertical à direita
    p.append(rect_fill(76, 26, 18, 62, 7, b))
    p.append(rect_fill(79, 70, 12, 15, 4, bs))
    p.append(light_line(80, 32, 84, 28, bl, sw=6))
    p.append(rect(76, 26, 18, 62, 7, "none"))
    p.append(polygon("76,88 94,88 85,106", NEUTRAL_MID, sw=4))
    p.append(circ_fill(85, 106, 3, OUTLINE))
    p.append(rect_fill(80, 12, 10, 14, 3, FAM["vermelho"][0]))
    p.append(rect(80, 12, 10, 14, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 highlighter
def highlighter():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # faixa de destaque ao fundo
    p.append(rect_fill(20, 96, 88, 12, 6, a_l))
    p.append(rect(20, 96, 88, 12, 6, "none", sw=4))
    # marcador diagonal com ponta de cinzel
    p.append(double_path("M 40 88 L 92 36", a, w=22, ow=32))
    p.append(polygon("28,100 48,96 42,80 30,86", a_l, sw=4))
    # tampa: faixa escura perto do topo
    p.append(line(84, 32, 92, 40, OUTLINE, sw=10))
    p.append(line(84, 32, 92, 40, a_s, sw=6))
    p.append(sp(18, 20))
    return "".join(p)

# ---------------------------------------------------------------- 37 highlighter-pen
def highlighter_pen():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # linhas de texto + faixa destacada
    p.append(tlines(20, 24, 88, 2, gap=10))
    p.append(rect_fill(20, 40, 88, 14, 6, a_l))
    p.append(rect(20, 40, 88, 14, 6, "none", sw=4))
    # marcador horizontal desenhando a faixa
    p.append(rect_fill(20, 70, 72, 20, 8, a))
    p.append(rect_fill(23, 82, 66, 5, 2, a_s))
    p.append(light_line(28, 76, 40, 73, a_l, sw=6))
    p.append(rect(20, 70, 72, 20, 8, "none"))
    p.append(polygon("92,70 108,75 108,85 92,90", a_l, sw=4))
    p.append(line(92, 72, 92, 88, OUTLINE, sw=4))
    p.append(rect_fill(20, 70, 12, 20, 6, NEUTRAL_DARK))
    p.append(tlines(20, 102, 88, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 eraser
def eraser():
    b, bs, bl = FAM["azul"]
    p = []
    # bloco clássico deitado: corpo branco + cinta azul à direita
    p += cbase(16, 46, 96, 36, 8, WHITE, NEUTRAL_MID, WHITE)
    p.append(path_fill("M 68 46 L 104 46 Q 112 46 112 54 L 112 74 Q 112 82 104 82 L 68 82 Z", b))
    p.append(path_fill("M 68 68 L 112 68 L 112 74 Q 112 82 104 82 L 68 82 Z", bs))
    p.append(path("M 68 46 L 104 46 Q 112 46 112 54 L 112 74 Q 112 82 104 82 L 68 82 Z", "none", sw=4))
    p.append(cout(16, 46, 96, 36, 8))
    p.append(line(76, 56, 100, 56, WHITE, sw=4))
    # apara enrolada embaixo
    p.append(path("M 28 92 Q 34 84 40 92", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 eraser-pink
def eraser_pink():
    r, rs, rl = FAM["rosa"]
    p = []
    # bloco 3D: face superior clara + face frontal rosa
    p.append(path_fill("M 20 36 L 96 36 L 112 54 L 36 54 Z", rl))
    p.append(path("M 20 36 L 96 36 L 112 54 L 36 54 Z", "none", sw=4))
    p.append(path_fill("M 36 54 L 112 54 L 112 96 L 36 96 Z", r))
    p.append(path_fill("M 36 82 L 112 82 L 112 96 L 36 96 Z", rs))
    p.append(path("M 36 54 L 112 54 L 112 96 L 36 96 Z", "none"))
    p.append(line(48, 68, 100, 68, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 sharpener
def sharpener():
    p = []
    # lápis entrando por cima
    p.append(rect_fill(56, 12, 16, 18, 4, FAM["amarelo"][0]))
    p.append(rect(56, 12, 16, 18, 4, "none", sw=4))
    p.append(polygon("56,30 72,30 64,44", FAM["laranja"][2], sw=4))
    p.append(polygon("61,38 67,38 64,44", OUTLINE, sw=4))
    # corpo em trapézio (mais largo embaixo)
    p.append(path_fill("M 30 44 L 98 44 L 108 92 L 20 92 Z", NEUTRAL_MID))
    p.append(path_fill("M 30 44 L 98 44 L 94 56 L 34 56 Z", NEUTRAL_LIGHT))
    p.append(path_fill("M 20 80 L 108 80 L 108 92 L 20 92 Z", NEUTRAL_DARK))
    p.append(path("M 30 44 L 98 44 L 108 92 L 20 92 Z", "none"))
    # furo + parafuso
    p.append(circ_fill(64, 70, 11, OUTLINE))
    p.append(circ_fill(64, 70, 5, NEUTRAL_DARK))
    p.append(circ_fill(36, 70, 4, OUTLINE))
    # aparas embaixo
    p.append(polygon("26,102 34,94 42,102", FAM["amarelo"][2], sw=4))
    p.append(polygon("88,102 96,94 104,102", FAM["amarelo"][2], sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 pencil-case
def pencil_case():
    v, vs, vl = FAM["roxo"]
    p = []
    # lápis espiando por cima do estojo (corpo + ponta de madeira)
    p.append(rect_fill(30, 30, 12, 16, 3, FAM["amarelo"][0]))
    p.append(rect(30, 30, 12, 16, 3, "none", sw=4))
    p.append(polygon("30,30 42,30 36,14", FAM["laranja"][2], sw=4))
    p.append(rect_fill(74, 34, 12, 12, 3, FAM["verde"][0]))
    p.append(rect(74, 34, 12, 12, 3, "none", sw=4))
    p.append(polygon("74,34 86,34 80,20", FAM["laranja"][2], sw=4))
    # estojo com zíper
    p += cbase(14, 46, 100, 36, 16, v, vs, vl)
    p.append(line(20, 56, 104, 56, OUTLINE))
    p.append(rect_fill(100, 51, 10, 10, 3, FAM["amarelo"][0]))
    p.append(rect(100, 51, 10, 10, 3, "none", sw=4))
    p.append(circ(114, 56, 5, OUTLINE, sw=4))
    p.append(cout(14, 46, 100, 36, 16))
    p.append(path("M 24 70 Q 64 78 104 70", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 school-bag
def school_bag():
    r, rs, rl = FAM["vermelho"]
    p = []
    # alça
    p.append(path("M 54 34 A 10 10 0 0 1 74 34", "none", sw=6, stroke=OUTLINE))
    # bolsos laterais
    p.append(rect_fill(12, 66, 12, 22, 4, rs))
    p.append(rect(12, 66, 12, 22, 4, "none", sw=4))
    p.append(rect_fill(104, 66, 12, 22, 4, rs))
    p.append(rect(104, 66, 12, 22, 4, "none", sw=4))
    # corpo
    p += cbase(20, 34, 88, 76, 14, r, rs, rl)
    # aba superior
    p.append(path_fill("M 20 56 Q 20 34 48 34 L 80 34 Q 108 34 108 56 L 108 64 Q 64 76 20 64 Z", rs))
    p.append(path("M 20 56 Q 20 34 48 34 L 80 34 Q 108 34 108 56 L 108 64 Q 64 76 20 64 Z", "none", sw=4))
    p.append(cout(20, 34, 88, 76, 14))
    # bolso frontal
    p.append(rect_fill(44, 72, 40, 28, 8, rl))
    p.append(rect(44, 72, 40, 28, 8, "none", sw=4))
    p.append(line(52, 84, 76, 84, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 dictionary
def dictionary():
    g, gs, gl = FAM["verde"]
    p = []
    p += cbase(20, 16, 76, 96, 8, g, gs, gl)
    # páginas na borda direita + abas coloridas
    p.append(rect_fill(88, 22, 10, 84, 3, WHITE))
    p.append(rect(88, 22, 10, 84, 3, "none", sw=4))
    for (y, fill) in [(30, FAM["amarelo"][0]), (52, FAM["rosa"][0]), (74, FAM["azul"][0])]:
        p.append(rect_fill(96, y, 12, 12, 3, fill))
        p.append(rect(96, y, 12, 12, 3, "none", sw=4))
    p.append(cout(20, 16, 76, 96, 8))
    p.append(tlines(30, 36, 44, 2))
    p.append(rect_fill(30, 62, 44, 12, 4, FAM["amarelo"][0]))
    p.append(rect(30, 62, 44, 12, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 encyclopedia
def encyclopedia():
    cols = [("azul", 18, 20, 92), ("vermelho", 50, 14, 98), ("verde", 82, 20, 92)]
    p = []
    for (fam, x, y, h) in cols:
        base, sh, li = FAM[fam]
        p += cbase(x, y, 28, h, 6, base, sh, li)
        p.append(rect_fill(x + 3, y + 14, 22, 8, 3, FAM["amarelo"][0]))
        p.append(cout(x, y, 28, h, 6))
        p.append(tlines(x + 6, y + 40, 16, 2, gap=9))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 atlas
def atlas():
    b, bs, bl = FAM["azul"]
    p = []
    p += cbase(22, 14, 84, 100, 8, b, bs, bl)
    # globo na capa
    p.append(circ_fill(64, 56, 24, FAM["ciano"][0]))
    p.append(shadow_cap_circle(64, 56, 24, 56 + 11, FAM["ciano"][1]))
    p.append(light_line(48, 42, 56, 36, FAM["ciano"][2], sw=8))
    p.append(circ_fill(56, 50, 6, FAM["verde"][0]))
    p.append(circ_fill(72, 62, 5, FAM["verde"][0]))
    p.append(circ(64, 56, 24, "none"))
    p.append(rect_fill(50, 86, 28, 8, 4, NEUTRAL_DARK))
    p.append(rect(50, 86, 28, 8, 4, "none", sw=4))
    p.append(cout(22, 14, 84, 100, 8))
    p.append(tlines(40, 102, 48, 1))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 atlas-map
def atlas_map():
    p = []
    p += cbase(16, 30, 96, 68, 6, FAM["amarelo"][2], FAM["amarelo"][0], WHITE)
    # dobras do mapa
    p.append(line(48, 30, 48, 98, OUTLINE))
    p.append(line(80, 30, 80, 98, OUTLINE))
    p.append(cout(16, 30, 96, 68, 6))
    # rio + montanhas
    p.append(double_path("M 24 62 Q 48 52 64 66 Q 80 80 104 70", FAM["ciano"][0], w=6, ow=12))
    p.append(polygon("30,88 38,74 46,88", FAM["verde"][0], sw=4))
    p.append(polygon("52,88 60,74 68,88", FAM["verde"][0], sw=4))
    # rosa-dos-ventos + rota tracejada com X
    d, _pts = star5_path(94, 46, 9, 4)
    p.append(path(d, FAM["amarelo"][0], sw=4))
    p.append(line(28, 90, 96, 90, FAM["vermelho"][0], sw=4, dash="8 6"))
    p.append(line(98, 84, 106, 92, OUTLINE))
    p.append(line(106, 84, 98, 92, OUTLINE))
    p.append(circ_fill(30, 48, 5, FAM["vermelho"][0]))
    p.append(circ(30, 48, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 scroll
def scroll():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # folha + rolos nas pontas
    p.append(rect_fill(28, 44, 72, 40, 6, a_l))
    p.append(rect_fill(28, 72, 72, 12, 6, a))
    p.append(rect(28, 44, 72, 40, 6, "none"))
    p.append(rect_fill(16, 38, 16, 52, 8, a_s))
    p.append(rect(16, 38, 16, 52, 8, "none"))
    p.append(rect_fill(96, 38, 16, 52, 8, a_s))
    p.append(rect(96, 38, 16, 52, 8, "none"))
    p.append(tlines(40, 56, 48, 2))
    # fita pendurada no centro
    p.append(path_fill("M 58 84 L 70 84 L 70 104 L 64 96 L 58 104 Z", FAM["vermelho"][0]))
    p.append(path("M 58 84 L 70 84 L 70 104 L 64 96 L 58 104 Z", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 scroll-old
def scroll_old():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # folha vertical + rolos em cima e embaixo
    p.append(rect_fill(36, 26, 56, 76, 6, a_l))
    p.append(rect(36, 26, 56, 76, 6, "none"))
    p.append(rect_fill(24, 16, 80, 14, 7, a_s))
    p.append(rect(24, 16, 80, 14, 7, "none"))
    p.append(rect_fill(24, 96, 80, 14, 7, a_s))
    p.append(rect(24, 96, 80, 14, 7, "none"))
    p.append(tlines(46, 36, 36, 1))
    # faixa com laço + selo de cera
    p.append(rect_fill(36, 58, 56, 10, 4, FAM["vermelho"][0]))
    p.append(rect(36, 58, 56, 10, 4, "none", sw=4))
    p.append(circ_fill(64, 86, 8, FAM["vermelho"][0]))
    p.append(circ(64, 86, 8, "none", sw=4))
    p.append(circ_fill(64, 86, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 feather-pen
def feather_pen():
    b, bs, bl = FAM["azul"]
    p = []
    # pena (vane) em diagonal
    p.append(path_fill("M 30 100 Q 24 58 50 32 Q 78 8 106 18 Q 98 50 76 68 Q 54 86 30 100 Z", WHITE))
    p.append(path_fill("M 30 100 Q 54 86 76 68 L 70 78 Q 50 92 30 100 Z", NEUTRAL_MID))
    p.append(path("M 30 100 Q 24 58 50 32 Q 78 8 106 18 Q 98 50 76 68 Q 54 86 30 100 Z", "none"))
    # cálamo (haste) + barbas
    p.append(double_path("M 32 98 Q 62 68 100 28", NEUTRAL_DARK, w=6, ow=12))
    p.append(line(56, 76, 44, 66, OUTLINE))
    p.append(line(70, 62, 60, 50, OUTLINE))
    p.append(line(84, 48, 76, 36, OUTLINE))
    # tinteiro embaixo, onde a ponta mergulha
    p.append(rect_fill(14, 94, 30, 16, 6, b))
    p.append(rect_fill(18, 94, 22, 6, 3, OUTLINE))
    p.append(rect(14, 94, 30, 16, 6, "none"))
    p.append(sp(110, 48))
    return "".join(p)

# ---------------------------------------------------------------- 50 typewriter
def typewriter():
    b, bs, bl = FAM["azul"]
    p = []
    # folha saindo por cima
    p.append(rect_fill(44, 12, 40, 30, 4, WHITE))
    p.append(rect(44, 12, 40, 30, 4, "none", sw=4))
    p.append(tlines(50, 20, 28, 2, gap=8))
    # rolo
    p.append(rect_fill(28, 40, 72, 10, 5, NEUTRAL_DARK))
    p.append(rect(28, 40, 72, 10, 5, "none", sw=4))
    # corpo
    p += cbase(20, 50, 88, 48, 10, b, bs, bl)
    p.append(cout(20, 50, 88, 48, 10))
    # teclas
    for x in (28, 42, 56, 70, 84):
        p.append(rect_fill(x, 60, 12, 10, 3, WHITE))
        p.append(rect(x, 60, 12, 10, 3, "none", sw=4))
    for x in (35, 49, 63, 77):
        p.append(rect_fill(x, 74, 12, 10, 3, WHITE))
        p.append(rect(x, 74, 12, 10, 3, "none", sw=4))
    p.append(rect_fill(40, 88, 48, 6, 3, WHITE))
    p.append(rect(40, 88, 48, 6, 3, "none", sw=4))
    p.append(sp())
    return "".join(p)

ICONS = [
    ("open-book", open_book), ("closed-book", closed_book),
    ("book-open-pages", book_open_pages), ("book-cover", book_cover),
    ("book-spine", book_spine), ("book-stack", book_stack),
    ("book-pile", book_pile), ("bookmark", bookmark),
    ("bookmark-ribbon", bookmark_ribbon), ("library", library),
    ("library-card", library_card), ("reading", reading),
    ("reading-glasses", reading_glasses), ("reading-lamp", reading_lamp),
    ("novel", novel), ("novel-cover", novel_cover),
    ("poetry", poetry), ("poetry-book", poetry_book),
    ("comic", comic), ("comic-book", comic_book),
    ("manga", manga), ("manga-book", manga_book),
    ("magazine", magazine), ("newspaper", newspaper),
    ("newspaper-stand", newspaper_stand), ("journal", journal),
    ("diary", diary), ("diary-lock", diary_lock),
    ("notebook", notebook), ("notebook-spiral", notebook_spiral),
    ("notepad", notepad), ("notepad-lines", notepad_lines),
    ("pen", pen), ("fountain-pen", fountain_pen),
    ("ballpoint", ballpoint), ("highlighter", highlighter),
    ("highlighter-pen", highlighter_pen), ("eraser", eraser),
    ("eraser-pink", eraser_pink), ("sharpener", sharpener),
    ("pencil-case", pencil_case), ("school-bag", school_bag),
    ("dictionary", dictionary), ("encyclopedia", encyclopedia),
    ("atlas", atlas), ("atlas-map", atlas_map),
    ("scroll", scroll), ("scroll-old", scroll_old),
    ("feather-pen", feather_pen), ("typewriter", typewriter),
]

if __name__ == "__main__":
    assert len(ICONS) == 50, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
