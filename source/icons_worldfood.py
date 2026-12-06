#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de COMIDAS DO MUNDO (source).
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO 100-112, conteúdo em 8-120.
Camadas: base sem traço -> sombra -> luz -> contorno (fill none) ->
detalhes -> 1 faísca amarela.
Pratos: recipiente + conteúdo característico.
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
        print("EXISTE — não sobrescrito:", name)
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True


def bowl(fill, sh, li, top=56, bot=104):
    """Tigela larga 14..114: base + sombra + luz + contorno."""
    d = (f"M 14 {top} H 114 C 114 {top + 36} 96 {bot} 64 {bot} "
         f"C 32 {bot} 14 {top + 36} 14 {top} Z")
    return [path_fill(d, fill),
            f'<ellipse cx="64" cy="{bot - 10}" rx="30" ry="8" fill="{sh}"/>',
            light_line(24, top + 10, 38, top + 10, li, sw=6),
            path(d, "none")]


def surface(fill, top=56, rx=50):
    """Superfície (caldo/molho) da tigela: elipse com contorno fino."""
    return (f'<ellipse cx="64" cy="{top}" rx="{rx}" ry="10" fill="{fill}"/>'
            f'<ellipse cx="64" cy="{top}" rx="{rx}" ry="10" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" '
            'stroke-linejoin="round"/>')


def plate(cy=88):
    """Prato branco largo 12..116."""
    return [f'<ellipse cx="64" cy="{cy}" rx="52" ry="14" fill="{WHITE}"/>',
            f'<ellipse cx="64" cy="{cy + 4}" rx="40" ry="7" fill="{NEUTRAL_LIGHT}"/>',
            f'<ellipse cx="64" cy="{cy}" rx="52" ry="14" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>']


def steam(x1=48, x2=66):
    """Duas colunas de vapor acima da tigela (y 16..48)."""
    return [path(f"M {x1} 48 Q {x1 - 6} 38 {x1} 28 Q {x1 + 6} 20 {x1} 14",
                 "none", sw=4, stroke=OUTLINE),
            path(f"M {x2} 48 Q {x2 + 6} 38 {x2} 28 Q {x2 - 6} 20 {x2} 14",
                 "none", sw=4, stroke=OUTLINE)]


def chopsticks():
    """Dois hashis apoiados na borda superior direita da tigela."""
    return [line(82, 16, 106, 52, OUTLINE, sw=5),
            line(92, 12, 114, 48, OUTLINE, sw=5)]


def leaf(x, y, w, h):
    """Folha verde apontando para cima-direita, base em (x, y)."""
    g, gs, gl = FAM["verde"]
    d = (f"M {x} {y} Q {x + w * 0.4} {y - h} {x + w} {y - h * 0.7} "
         f"Q {x + w * 0.7} {y + h * 0.2} {x} {y} Z")
    return path(d, g, sw=4)


# ---------------------------------------------------------------- 1 sashimi
def sashimi():
    o, o_s, o_l = FAM["laranja"]
    p = plate()
    # 3 fatias de salmão inclinadas sobre o prato
    for (x1, y1) in [(30, 56), (54, 50), (78, 56)]:
        d = (f"M {x1} {y1} L {x1 + 20} {y1 - 8} L {x1 + 26} {y1 + 14} "
             f"L {x1 + 6} {y1 + 22} Z")
        p.append(path_fill(d, o))
        p.append(path(d, "none", sw=5))
        p.append(line(x1 + 6, y1 + 6, x1 + 20, y1, WHITE, sw=4))
        p.append(line(x1 + 8, y1 + 14, x1 + 22, y1 + 8, WHITE, sw=4))
    p.append(circ(98, 80, 7, FAM["verde"][0], sw=4))  # wasabi
    p.append(light_line(24, 80, 38, 80, NEUTRAL_LIGHT, sw=6))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 2 tempura
def tempura():
    o, o_s, o_l = FAM["laranja"]
    p = plate()
    # camarão em C deitado: corpo curvo + rabo à direita
    p.append(double_path("M 32 82 Q 30 54 54 46 Q 76 40 84 58", o, w=13, ow=23))
    p.append(line(84, 58, 98, 50, OUTLINE, sw=5))
    p.append(line(84, 58, 98, 66, OUTLINE, sw=5))
    p.append(light_line(42, 56, 52, 48, o_l, sw=6))
    # segundo camarão menor atrás
    p.append(double_path("M 46 84 Q 48 66 62 62 Q 76 60 80 74", o_s, w=10, ow=20))
    p.append(line(80, 74, 90, 68, OUTLINE, sw=4))
    p.append(leaf(96, 84, 20, 10))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 3 miso-soup
def miso_soup():
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    p = steam()
    p += bowl(b, bs, bl)
    p.append(surface(o_l))
    # tofu: 2 cubos brancos no caldo
    p.append(rect(40, 50, 16, 12, 3, WHITE, sw=4))
    p.append(rect(70, 52, 16, 12, 3, WHITE, sw=4))
    # cebolinha verde + alga
    for cx, cy in [(58, 54), (92, 54), (30, 56)]:
        p.append(circ_fill(cx, cy, 4, FAM["verde"][0]))
    p.append(path("M 44 62 Q 52 56 60 62", "none", sw=4, stroke=FAM["verde"][1]))
    p += chopsticks()
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 4 bento
def bento():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(14, 30, 100, 76, 10, v))
    p.append(rect_fill(14, 92, 100, 14, 7, vs))
    p.append(light_line(22, 38, 38, 38, vl, sw=6))
    p.append(rect(14, 30, 100, 76, 10, "none"))
    # divisórias
    p.append(line(64, 30, 64, 106, OUTLINE, sw=4))
    p.append(line(14, 68, 114, 68, OUTLINE, sw=4))
    # arroz branco (sup. esq.)
    p.append(rect_fill(20, 36, 38, 26, 6, WHITE))
    p.append(rect(20, 36, 38, 26, 6, "none", sw=4))
    p.append(circ_fill(34, 48, 4, FAM["rosa"][0]))
    # salmão (sup. dir.)
    p.append(rect_fill(70, 36, 38, 26, 6, FAM["laranja"][0]))
    p.append(rect(70, 36, 38, 26, 6, "none", sw=4))
    p.append(line(76, 50, 102, 46, WHITE, sw=4))
    # legumes verdes (inf. esq.)
    p.append(rect_fill(20, 74, 38, 26, 6, g))
    p.append(rect(20, 74, 38, 26, 6, "none", sw=4))
    p.append(line(28, 88, 50, 84, gl, sw=4))
    # ovo / tamago amarelo (inf. dir.)
    p.append(rect_fill(70, 74, 38, 26, 6, a))
    p.append(rect(70, 74, 38, 26, 6, "none", sw=4))
    p.append(circ_fill(89, 87, 6, WHITE))
    p.append(spark(16, 16, 7))
    return "".join(p)


# ---------------------------------------------------------------- 5 onigiri
def onigiri():
    r, rs, rl = FAM["rosa"]
    d = "M 64 16 L 110 96 Q 112 106 102 106 H 26 Q 16 106 18 96 Z"
    p = []
    p.append(path_fill(d, WHITE))
    p.append(path_fill("M 30 86 H 98 L 102 106 H 26 Z", NEUTRAL_LIGHT))
    p.append(light_line(38, 34, 50, 52, WHITE, sw=6))
    p.append(path(d, "none"))
    # nori: faixa escura na base
    p.append(rect_fill(40, 82, 48, 24, 6, OUTLINE))
    p.append(circ(64, 52, 7, r, sw=4))  # umeboshi
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 6 kimchi
def kimchi():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    # folhas saindo do pote
    p.append(polygon("30,28 20,8 40,20", g, sw=4))
    p.append(polygon("98,28 108,8 88,20", g, sw=4))
    # pote de vidro com kimchi vermelho
    p.append(rect_fill(20, 36, 88, 70, 10, WHITE))
    p.append(rect_fill(26, 54, 76, 46, 6, v))
    p.append(rect_fill(26, 92, 76, 14, 7, vs))
    p.append(light_line(28, 44, 28, 58, NEUTRAL_LIGHT, sw=6))
    p.append(rect(20, 36, 88, 70, 10, "none"))
    # folhas de repolho: traços brancos no recheio
    p.append(line(34, 62, 52, 74, WHITE, sw=4))
    p.append(line(76, 62, 94, 74, WHITE, sw=4))
    p.append(line(46, 84, 64, 94, WHITE, sw=4))
    p.append(circ_fill(64, 66, 4, g))
    p.append(circ_fill(84, 86, 4, g))
    # tampa verde
    p.append(rect_fill(16, 24, 96, 14, 6, g))
    p.append(rect(16, 24, 96, 14, 6, "none", sw=4))
    p.append(spark(14, 110, 6))
    return "".join(p)


# ---------------------------------------------------------------- 7 bibimbap
def bibimbap():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    p = steam(44, 62)
    p += bowl(v, vs, vl)
    p.append(surface(WHITE))
    # coberturas coloridas sobre o arroz
    p.append(circ_fill(40, 54, 6, g))
    p.append(circ_fill(88, 54, 6, v))
    p.append(rect(48, 58, 14, 8, 3, FAM["laranja"][0], sw=4))
    p.append(rect(76, 58, 14, 8, 3, FAM["laranja"][1], sw=4))
    # gema no centro
    p.append(circ(64, 54, 11, a, sw=4))
    p.append(circ_fill(60, 50, 4, a_l))
    p += chopsticks()
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 8 bulgogi
def bulgogi():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = plate()
    # tiras de carne grelhada onduladas
    p.append(double_path("M 26 74 Q 48 60 68 70 Q 88 80 104 66", o, w=11, ow=21))
    p.append(double_path("M 30 86 Q 52 74 72 82 Q 90 90 102 80", o_s, w=11, ow=21))
    p.append(double_path("M 34 60 Q 54 50 74 58 Q 90 64 100 56", o, w=11, ow=21))
    # cebolinha + gergelim
    for cx, cy in [(44, 66), (72, 74), (90, 60)]:
        p.append(circ_fill(cx, cy, 4, g))
    for cx, cy in [(56, 78), (84, 70), (38, 82)]:
        p.append(circ_fill(cx, cy, 3, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 9 pho
def pho():
    b, bs, bl = FAM["azul"]
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = steam()
    p += bowl(b, bs, bl)
    p.append(surface(o_l))
    # macarrão ondulado branco no caldo
    p.append(path("M 26 56 Q 34 50 42 56 T 58 56 T 74 56 T 90 56 T 102 56",
                  "none", sw=5, stroke=WHITE))
    # fatias de carne
    p.append(rect(34, 50, 16, 10, 3, o_s, sw=4))
    p.append(rect(78, 50, 16, 10, 3, o_s, sw=4))
    # ervas
    for cx, cy in [(58, 52), (70, 60), (46, 60)]:
        p.append(circ_fill(cx, cy, 4, g))
    p += chopsticks()
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 10 pad-thai
def pad_thai():
    o, o_s, o_l = FAM["laranja"]
    r, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    p = plate()
    # macarrão laranja ondulado, grosso e visível
    p.append(path("M 28 66 Q 38 58 48 66 T 68 66 T 88 66 T 102 66",
                  "none", sw=6, stroke=o))
    p.append(path("M 30 76 Q 40 68 50 76 T 70 76 T 90 76 T 100 76",
                  "none", sw=6, stroke=o_s))
    p.append(path("M 34 84 Q 44 78 54 84 T 74 84 T 94 84",
                  "none", sw=5, stroke=o))
    # camarão rosa em arco, maior
    p.append(double_path("M 66 62 Q 78 44 96 56", r, w=10, ow=20))
    p.append(line(96, 56, 106, 50, OUTLINE, sw=4))
    # gomo de limão verde (meia-lua)
    p.append(path("M 26 80 A 12 12 0 0 1 50 80 Z", g, sw=4))
    p.append(line(38, 80, 38, 70, WHITE, sw=4))
    # amendoim
    for cx, cy in [(56, 60), (62, 86), (92, 82)]:
        p.append(circ_fill(cx, cy, 3, FAM["amarelo"][0]))
    p.append(line(88, 22, 108, 52, OUTLINE, sw=5))
    p.append(line(96, 18, 114, 48, OUTLINE, sw=5))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 11 tom-yum
def tom_yum():
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["rosa"]
    p = steam()
    p += bowl(v, vs, vl)
    p.append(surface(FAM["laranja"][0]))
    # camarão rosa na superfície
    p.append(double_path("M 40 56 Q 52 44 66 54", r, w=9, ow=19))
    # cogumelo branco + capim-limão
    p.append(circ(84, 56, 8, WHITE, sw=4))
    p.append(line(30, 62, 52, 62, FAM["amarelo"][0], sw=5))
    p.append(line(76, 62, 98, 62, FAM["amarelo"][0], sw=5))
    # pimenta vermelha
    p.append(path("M 56 62 Q 64 68 72 62", "none", sw=5, stroke=vs))
    p += chopsticks()
    p.append(spark(16, 22, 7))
    return "".join(p)


# ---------------------------------------------------------------- 12 curry
def curry():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = steam()
    # monte de arroz branco atrás, à direita
    p.append(circ(94, 46, 16, WHITE, sw=5))
    p.append(light_line(86, 38, 92, 32, NEUTRAL_LIGHT, sw=5))
    p += bowl(b, bs, bl)
    p.append(surface(a))
    # redemoinho do curry + pimenta + coentro
    p.append(path("M 40 56 Q 52 48 64 56 Q 76 64 88 56", "none", sw=4,
                  stroke=a_s))
    p.append(circ_fill(48, 58, 4, v))
    p.append(circ_fill(80, 58, 4, g))
    p.append(circ_fill(64, 52, 3, v))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 13 naan
def naan():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    d = ("M 64 14 Q 100 30 102 66 Q 104 102 64 112 "
         "Q 24 102 26 66 Q 28 30 64 14 Z")
    p = []
    p.append(path_fill(d, o_l))
    p.append(f'<ellipse cx="64" cy="96" rx="28" ry="8" fill="{o}"/>')
    p.append(light_line(38, 32, 50, 46, WHITE, sw=6))
    p.append(path(d, "none"))
    # manchas tostadas + ervas
    for cx, cy in [(52, 58), (78, 66), (64, 84)]:
        p.append(circ_fill(cx, cy, 4, o_s))
    p.append(line(44, 74, 56, 70, g, sw=4))
    p.append(line(72, 48, 82, 44, g, sw=4))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 14 samosa
def samosa():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = plate(cy=92)
    d = "M 64 20 L 104 84 Q 106 92 98 92 H 30 Q 22 92 24 84 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 30 80 H 98 L 98 92 H 30 Z", a_s))
    p.append(light_line(48, 34, 58, 50, a_l, sw=6))
    p.append(path(d, "none"))
    # borda franzida: bolinhas ao longo das laterais
    for cx, cy in [(44, 48), (54, 34), (74, 34), (84, 48), (94, 66)]:
        p.append(circ_fill(cx, cy, 3, o_s))
    p.append(circ_fill(64, 66, 5, FAM["verde"][0]))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 15 tandoori
def tandoori():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = plate()
    # coxa: carne vermelha + osso branco
    p.append(circ_fill(56, 60, 26, v))
    p.append(path_fill("M 36 78 A 26 26 0 0 0 76 78 Z", vs))
    p.append(light_line(38, 44, 50, 36, vl, sw=6))
    p.append(circ(56, 60, 26, "none"))
    p.append(rect_fill(74, 52, 26, 12, 6, WHITE))
    p.append(rect(74, 52, 26, 12, 6, "none", sw=4))
    p.append(circ(102, 50, 6, WHITE, sw=4))
    p.append(circ(102, 66, 6, WHITE, sw=4))
    # marcas de grelha
    p.append(line(44, 50, 58, 64, OUTLINE, sw=4))
    p.append(line(58, 46, 72, 60, OUTLINE, sw=4))
    p.append(leaf(28, 84, 20, 10))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 16 biryani
def biryani():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = steam()
    # monte de arroz açafrão sobre a tigela
    d = "M 24 58 A 40 34 0 0 1 104 58 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 32 48 A 32 26 0 0 1 96 48 Z", a_l))
    p.append(path(d, "none"))
    for cx, cy, c in [(44, 44, v), (64, 38, g), (84, 44, v),
                      (54, 50, WHITE), (74, 50, WHITE)]:
        p.append(circ_fill(cx, cy, 3, c))
    p += bowl(b, bs, bl)
    p.append(light_line(24, 66, 38, 66, bl, sw=6))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 17 falafel
def falafel():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = plate()
    for cx, cy, r in [(40, 68, 17), (64, 58, 18), (88, 68, 17)]:
        p.append(circ_fill(cx, cy, r, o))
        p.append(f'<ellipse cx="{cx}" cy="{cy + r - 6}" rx="{r - 6}" '
                 f'ry="5" fill="{o_s}"/>')
        p.append(circ(cx, cy, r, "none", sw=5))
        p.append(circ_fill(cx - 5, cy - 5, 4, gl))
        p.append(circ_fill(cx + 6, cy + 4, 3, g))
    p.append(leaf(52, 84, 18, 9))
    p.append(leaf(84, 84, 18, 9))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 18 hummus
def hummus():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    # triângulo de pita saindo atrás, à direita
    p = [polygon("88,46 112,18 110,54", a, sw=4)]
    p += bowl(NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    p.append(surface(a_l))
    # redemoinho de azeite + páprica + erva
    p.append(path("M 44 56 Q 56 48 68 56 Q 80 64 92 56", "none", sw=4,
                  stroke=a_s))
    for cx, cy in [(48, 58), (64, 52), (82, 58)]:
        p.append(circ_fill(cx, cy, 3, v))
    p.append(circ_fill(72, 60, 4, g))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 19 shawarma
def shawarma():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    # rolo vertical: pão enrolado
    p.append(rect_fill(38, 20, 52, 88, 20, o_l))
    p.append(rect_fill(38, 88, 52, 20, 10, o))
    p.append(light_line(46, 34, 46, 52, WHITE, sw=6))
    p.append(rect(38, 20, 52, 88, 20, "none"))
    # boca do rolo: recheio visível
    p.append(f'<ellipse cx="64" cy="28" rx="26" ry="10" fill="{WHITE}"/>')
    p.append(f'<ellipse cx="64" cy="28" rx="26" ry="10" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    p.append(circ_fill(54, 28, 4, v))
    p.append(circ_fill(64, 28, 4, g))
    p.append(circ_fill(74, 28, 4, o_s))
    # papel alumínio na base
    p.append(rect_fill(38, 84, 52, 24, 10, NEUTRAL_MID))
    p.append(rect(38, 84, 52, 24, 10, "none", sw=4))
    p.append(line(52, 44, 52, 78, OUTLINE, sw=4))
    p.append(line(76, 44, 76, 78, OUTLINE, sw=4))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 20 kebab
def kebab():
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # espeto horizontal
    p.append(line(12, 64, 116, 64, OUTLINE, sw=5))
    # cubos no espeto: carne, cebola, pimentão, carne
    for x, fill in [(26, v), (48, WHITE), (70, g), (92, o)]:
        p.append(rect_fill(x, 50, 20, 28, 6, fill))
        p.append(rect(x, 50, 20, 28, 6, "none", sw=4))
    p.append(circ_fill(36, 58, 3, vs))
    p.append(circ_fill(80, 58, 3, gl))
    p.append(circ_fill(102, 72, 3, o_s))
    # chama sob o espeto
    p.append(path("M 52 96 Q 46 106 52 112 Q 58 106 52 96 Z", FAM["amarelo"][0],
                  sw=4))
    p.append(path("M 76 96 Q 70 106 76 112 Q 82 106 76 96 Z", o, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 21 pita
def pita():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    d = "M 20 84 A 44 40 0 0 1 108 84 Z"
    p = []
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 26 80 A 60 55 0 0 1 102 80 Z", o))
    p.append(light_line(32, 56, 46, 46, WHITE, sw=6))
    p.append(path(d, "none"))
    # abertura do bolso + recheio verde
    p.append(path("M 30 84 A 34 28 0 0 1 98 84", "none", sw=4, stroke=OUTLINE))
    for cx in (44, 64, 84):
        p.append(circ_fill(cx, 78, 4, g))
    for cx, cy in [(48, 56), (76, 52), (64, 66)]:
        p.append(circ_fill(cx, cy, 3, WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 22 couscous
def couscous():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = steam()
    d = "M 26 58 A 38 30 0 0 1 102 58 Z"
    p.append(path_fill(d, a))
    p.append(path_fill("M 34 48 A 30 22 0 0 1 94 48 Z", a_l))
    p.append(path(d, "none"))
    # grão-de-bico + passas + erva sobre o monte
    for cx, cy in [(46, 44), (66, 38), (84, 46)]:
        p.append(circ_fill(cx, cy, 4, o))
    for cx, cy in [(56, 50), (76, 50)]:
        p.append(circ_fill(cx, cy, 3, OUTLINE))
    p.append(circ_fill(64, 48, 3, g))
    p += bowl(b, bs, bl)
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 23 tagine
def tagine():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # base: travessa rasa
    p.append(f'<ellipse cx="64" cy="94" rx="54" ry="12" fill="{o}"/>')
    p.append(f'<ellipse cx="64" cy="98" rx="42" ry="7" fill="{o_s}"/>')
    p.append(f'<ellipse cx="64" cy="94" rx="54" ry="12" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    # tampa cônica
    d = "M 64 12 L 104 84 Q 106 92 98 92 H 30 Q 22 92 24 84 Z"
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 30 78 H 98 L 98 92 H 30 Z", o))
    p.append(light_line(48, 30, 58, 46, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(circ(64, 14, 7, v, sw=4))  # botão do topo
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 24 paella
def paella():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    p = steam(48, 66)
    # panela larga e rasa com alças
    p.append(rect_fill(8, 58, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(8, 58, 12, 10, 5, "none", sw=4))
    p.append(rect_fill(108, 58, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(108, 58, 12, 10, 5, "none", sw=4))
    d = "M 14 62 H 114 C 114 88 96 102 64 102 C 32 102 14 88 14 62 Z"
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path_fill("M 20 88 C 32 98 48 102 64 102 C 80 102 96 98 108 88 "
                       "C 96 96 80 98 64 98 C 48 98 32 96 20 88 Z", NEUTRAL_MID))
    p.append(path(d, "none"))
    # arroz amarelo na superfície
    p.append(surface(a, top=62, rx=50))
    # camarões, ervilhas, mexilhões
    p.append(double_path("M 40 60 Q 50 50 60 60", r, w=8, ow=18))
    p.append(double_path("M 72 60 Q 82 50 92 60", r, w=8, ow=18))
    for cx, cy in [(34, 62), (64, 56), (96, 62), (52, 64), (80, 64)]:
        p.append(circ_fill(cx, cy, 3, g))
    p.append(f'<ellipse cx="64" cy="64" rx="8" ry="5" fill="{OUTLINE}"/>')
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 25 tapas
def tapas():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    o, o_s, o_l = FAM["laranja"]
    p = plate()
    # fatia de pão com presunto
    p.append(rect_fill(28, 52, 28, 32, 6, o_l))
    p.append(rect(28, 52, 28, 32, 6, "none", sw=4))
    p.append(polygon("28,52 56,52 52,66 32,66", v, sw=4))
    p.append(circ_fill(42, 76, 4, o_s))
    # espeto de azeitonas
    p.append(line(62, 46, 106, 76, OUTLINE, sw=4))
    for cx, cy in [(70, 52), (84, 62), (98, 72)]:
        p.append(circ(cx, cy, 8, g, sw=4))
        p.append(circ_fill(cx, cy, 3, v))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 26 churros
def churros():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # dois churros cruzados em X
    p.append(double_line(30, 92, 92, 30, o, w=14, ow=24))
    p.append(double_line(38, 28, 98, 88, o, w=14, ow=24))
    # ranhuras dos churros
    p.append(line(46, 78, 54, 70, o_l, sw=4))
    p.append(line(62, 62, 70, 54, o_l, sw=4))
    p.append(line(74, 46, 82, 38, o_l, sw=4))
    # açúcar
    for cx, cy in [(40, 84), (58, 66), (78, 48), (88, 80)]:
        p.append(circ_fill(cx, cy, 3, WHITE))
    # copinho de chocolate
    p.append(rect_fill(84, 88, 28, 20, 6, WHITE))
    p.append(rect_fill(88, 88, 20, 8, 4, o_s))
    p.append(rect(84, 88, 28, 20, 6, "none", sw=4))
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 27 empanada
def empanada():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    # meia-lua grande, sem prato (o prato virava "anel de Saturno")
    d = "M 14 86 A 50 50 0 0 1 114 86 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 20 86 A 60 60 0 0 1 108 86 Z", a_s))
    p.append(light_line(32, 56, 44, 46, a_l, sw=6))
    p.append(path(d, "none"))
    # borda franzida: bolinhas ao longo do arco
    for cx, cy in [(28, 66), (40, 50), (56, 40), (72, 38), (88, 46),
                   (100, 62)]:
        p.append(circ_fill(cx, cy, 3, o_s))
    p.append(path("M 52 64 Q 64 58 76 64", "none", sw=4, stroke=OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 28 arepa
def arepa():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(f'<ellipse cx="64" cy="64" rx="46" ry="40" fill="{o_l}"/>')
    p.append(path_fill("M 24 84 A 46 40 0 0 0 104 84 Z", o))
    p.append(light_line(30, 44, 44, 34, WHITE, sw=7))
    p.append(f'<ellipse cx="64" cy="64" rx="46" ry="40" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    # recheio de queijo derretido no meio
    p.append(path("M 22 66 Q 34 58 46 66 T 70 66 T 94 66 T 106 66",
                  "none", sw=8, stroke=WHITE))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 29 ceviche
def ceviche():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    p += bowl(b, bs, bl)
    p.append(surface(cl))
    # cubos de peixe branco
    p.append(rect(38, 50, 14, 12, 3, WHITE, sw=4))
    p.append(rect(58, 52, 14, 12, 3, WHITE, sw=4))
    p.append(rect(78, 50, 14, 12, 3, WHITE, sw=4))
    # anéis de cebola roxa
    p.append(circ(48, 58, 6, FAM["rosa"][0], sw=4))
    p.append(circ(84, 58, 6, FAM["rosa"][0], sw=4))
    # pimenta + coentro
    p.append(circ_fill(64, 60, 3, v))
    p.append(circ_fill(36, 56, 3, g))
    p.append(circ_fill(94, 56, 3, g))
    # gomo de limão na borda
    p.append(path("M 96 44 A 12 12 0 0 1 112 56 L 96 56 Z", g, sw=4))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 30 feijoada
def feijoada():
    o, o_s, o_l = FAM["laranja"]
    p = steam()
    # monte de arroz branco atrás, à direita
    p.append(circ(94, 46, 15, WHITE, sw=5))
    p += bowl(NEUTRAL_DARK, OUTLINE, NEUTRAL_LIGHT)
    p.append(surface(NEUTRAL_MID))
    # feijões pretos
    for cx, cy in [(40, 54), (58, 58), (76, 54), (92, 58), (48, 60)]:
        p.append(circ_fill(cx, cy, 5, OUTLINE))
    # rodelas de linguiça laranja
    for cx, cy in [(34, 58), (68, 52), (88, 52)]:
        p.append(circ(cx, cy, 6, o, sw=4))
        p.append(circ_fill(cx, cy, 3, o_l))
    # fatia de laranja na borda
    p.append(path("M 22 44 A 12 12 0 0 1 40 56 L 22 56 Z", o, sw=4))
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 31 brigadeiro
def brigadeiro():
    r, rs, rl = FAM["rosa"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # forminha
    d = "M 44 72 L 84 72 L 78 106 L 50 106 Z"
    p.append(path_fill(d, r))
    p.append(rect_fill(50, 94, 28, 12, 6, rs))
    p.append(path(d, "none"))
    p.append(line(54, 76, 52, 102, WHITE, sw=4))
    p.append(line(74, 76, 76, 102, WHITE, sw=4))
    # trufa de chocolate com granulado
    p.append(circ_fill(64, 52, 22, o_s))
    p.append(path_fill("M 46 62 A 22 22 0 0 0 82 62 Z", o))
    p.append(light_line(48, 40, 56, 32, o_l, sw=6))
    p.append(circ(64, 52, 22, "none"))
    for cx, cy, c in [(52, 44, WHITE), (64, 38, FAM["amarelo"][0]),
                      (76, 44, FAM["verde"][0]), (58, 56, FAM["azul"][0]),
                      (72, 58, WHITE), (64, 66, FAM["amarelo"][0])]:
        p.append(circ_fill(cx, cy, 3, c))
    p.append(spark(112, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 32 pao-de-queijo
def pao_de_queijo():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    for cx, cy, r in [(42, 74, 20), (86, 74, 20), (64, 48, 22)]:
        p.append(circ_fill(cx, cy, r, a))
        p.append(path_fill(f"M {cx - r + 4} {cy + r - 12} "
                           f"A {r} {r} 0 0 0 {cx + r - 4} {cy + r - 12} Z",
                           a_s))
        p.append(light_line(cx - 12, cy - 12, cx - 4, cy - 16, a_l, sw=6))
        p.append(circ(cx, cy, r, "none", sw=5))
        p.append(circ_fill(cx + 6, cy + 6, 3, o_s))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 33 acaraje
def acaraje():
    o, o_s, o_l = FAM["laranja"]
    r, rs, rl = FAM["rosa"]
    g, gs, gl = FAM["verde"]
    p = plate(cy=90)
    # folha verde sob o bolinho
    p.append(polygon("28,88 20,100 40,96", g, sw=4))
    p.append(polygon("100,88 108,100 88,96", g, sw=4))
    # bolinho marrom
    p.append(f'<ellipse cx="64" cy="64" rx="34" ry="24" fill="{o_s}"/>')
    p.append(f'<ellipse cx="64" cy="76" rx="22" ry="7" fill="{o}"/>')
    p.append(light_line(40, 52, 50, 44, o_l, sw=6))
    p.append(f'<ellipse cx="64" cy="64" rx="34" ry="24" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    # camarão rosa por cima
    p.append(double_path("M 44 54 Q 64 38 84 54", r, w=9, ow=19))
    p.append(line(84, 54, 96, 48, OUTLINE, sw=4))
    # vatapá amarelo ao lado
    p.append(circ(92, 78, 8, FAM["amarelo"][0], sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 34 moqueca
def moqueca():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = steam()
    p += bowl(o, o_s, o_l)
    p.append(surface(o))
    # peixe branco + tomate + coentro no molho
    p.append(rect(40, 50, 16, 12, 3, WHITE, sw=4))
    p.append(rect(70, 52, 16, 12, 3, WHITE, sw=4))
    p.append(circ_fill(58, 58, 5, v))
    p.append(circ_fill(88, 58, 5, v))
    p.append(circ_fill(48, 60, 3, g))
    p.append(circ_fill(78, 60, 3, g))
    # redemoinho de azeite de dendê
    p.append(path("M 34 56 Q 48 50 64 56 Q 80 62 96 56", "none", sw=4,
                  stroke=vs))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 35 burrito
def burrito():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(18, 44, 92, 40, 20, o_l))
    p.append(rect_fill(18, 72, 92, 12, 6, o))
    p.append(light_line(30, 52, 44, 52, WHITE, sw=6))
    p.append(rect(18, 44, 92, 40, 20, "none"))
    # ponta cortada: recheio visível
    p.append(f'<ellipse cx="96" cy="64" rx="12" ry="20" fill="{WHITE}"/>')
    p.append(f'<ellipse cx="96" cy="64" rx="12" ry="20" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    p.append(circ_fill(96, 56, 3, v))
    p.append(circ_fill(96, 66, 3, g))
    p.append(circ_fill(96, 74, 3, FAM["amarelo"][0]))
    # papel alumínio na outra ponta
    p.append(rect_fill(18, 44, 26, 40, 10, NEUTRAL_MID))
    p.append(rect(18, 44, 26, 40, 10, "none", sw=4))
    p.append(line(30, 50, 30, 78, NEUTRAL_DARK, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 36 quesadilla
def quesadilla():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    # meia-lua grande, sem prato (o prato virava "anel de Saturno")
    d = "M 14 84 A 50 48 0 0 1 114 84 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 20 84 A 60 60 0 0 1 108 84 Z", a_s))
    p.append(light_line(32, 54, 44, 44, a_l, sw=6))
    p.append(path(d, "none"))
    # marcas de grelha
    for x1, y1, x2, y2 in [(42, 50, 54, 70), (60, 44, 72, 64), (78, 50, 90, 70)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    # queijo derretido pingando na base
    p.append(path("M 40 84 Q 40 94 46 94 Q 52 94 52 84", "none", sw=4,
                  stroke=FAM["amarelo"][0]))
    p.append(path("M 76 84 Q 76 94 82 94 Q 88 94 88 84", "none", sw=4,
                  stroke=FAM["amarelo"][0]))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 37 enchilada
def enchilada():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = plate(cy=92)
    # dois rolinhos com molho vermelho, um atrás do outro
    p.append(rect_fill(28, 40, 80, 28, 14, vl))
    p.append(rect(28, 40, 80, 28, 14, "none", sw=4))
    p.append(rect_fill(22, 54, 84, 30, 15, v))
    p.append(rect_fill(22, 74, 84, 10, 5, vs))
    p.append(light_line(30, 60, 44, 60, vl, sw=6))
    p.append(rect(22, 54, 84, 30, 15, "none"))
    # queijo branco por cima + coentro
    for x in (40, 58, 76, 94):
        p.append(line(x, 56, x, 80, WHITE, sw=4))
    for cx, cy in [(48, 68), (68, 62), (86, 70)]:
        p.append(circ_fill(cx, cy, 3, g))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 38 guacamole
def guacamole():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    # nacho espetado atrás, à direita
    p = [polygon("84,46 110,16 106,52", a, sw=4)]
    p += bowl(g, gs, gl)
    d = "M 26 58 A 38 28 0 0 1 102 58 Z"
    p.append(path_fill(d, gl))
    p.append(path(d, "none", sw=4))
    # tomate e cebola sobre o guacamole
    p.append(rect_fill(44, 46, 10, 8, 2, v))
    p.append(rect_fill(72, 46, 10, 8, 2, v))
    p.append(rect_fill(56, 50, 10, 8, 2, WHITE))
    p.append(circ_fill(64, 42, 3, g))
    p.append(light_line(36, 44, 46, 38, gl, sw=5))
    p.append(spark(14, 20, 7))
    return "".join(p)


# ---------------------------------------------------------------- 39 salsa
def salsa():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    # nacho espetado atrás, à esquerda
    p = [polygon("18,46 40,16 44,52", a, sw=4)]
    p += bowl(v, vs, vl)
    p.append(surface(v))
    # pedaços: tomate, cebola, coentro
    p.append(rect_fill(44, 50, 12, 10, 2, vs))
    p.append(rect_fill(70, 52, 12, 10, 2, vs))
    p.append(rect_fill(56, 56, 12, 8, 2, WHITE))
    for cx, cy in [(40, 58), (64, 50), (88, 58)]:
        p.append(circ_fill(cx, cy, 3, g))
    p.append(circ_fill(52, 54, 3, a))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 40 nachos
def nachos():
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = plate(cy=92)
    # chips triangulares sobrepostos
    p.append(polygon("28,86 52,48 72,86", a, sw=4))
    p.append(polygon("56,88 82,52 102,88", a_s, sw=4))
    p.append(polygon("40,88 64,62 90,90", a, sw=4))
    # molho de queijo + jalapeño + tomate
    p.append(path("M 34 80 Q 50 70 64 80 T 96 80", "none", sw=5,
                  stroke=FAM["amarelo"][0]))
    p.append(circ(58, 72, 6, g, sw=4))
    p.append(circ(84, 76, 6, g, sw=4))
    p.append(circ_fill(44, 84, 3, v))
    p.append(circ_fill(92, 84, 3, v))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 41 pretzel
def pretzel():
    o, o_s, o_l = FAM["laranja"]
    d = ("M 28 86 Q 20 50 40 38 Q 54 30 64 46 Q 74 30 88 38 "
         "Q 108 50 100 86 Q 94 104 64 100 Q 34 104 28 86 Z")
    p = []
    p.append(path_fill(d, o))
    p.append(path_fill("M 40 92 Q 52 102 64 98 Q 76 102 88 92 Q 64 98 40 92 Z",
                       o_s))
    p.append(light_line(36, 52, 46, 42, o_l, sw=6))
    p.append(path(d, "none"))
    # nó central: traço em X + laço
    p.append(line(48, 56, 80, 84, OUTLINE, sw=4))
    p.append(line(80, 56, 48, 84, OUTLINE, sw=4))
    p.append(path("M 48 62 Q 64 72 80 62", "none", sw=4, stroke=OUTLINE))
    # sal grosso
    for cx, cy in [(44, 44), (64, 36), (84, 44), (56, 88), (74, 88)]:
        p.append(circ_fill(cx, cy, 3, WHITE))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 42 bratwurst
def bratwurst():
    o, o_s, o_l = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    # pão
    p.append(rect_fill(16, 58, 96, 30, 15, o_l))
    p.append(rect_fill(16, 76, 96, 12, 6, o))
    p.append(light_line(24, 64, 40, 64, WHITE, sw=6))
    p.append(rect(16, 58, 96, 30, 15, "none"))
    # salsicha curva por cima do pão
    p.append(double_path("M 22 66 Q 64 52 106 66", o_s, w=13, ow=23))
    # mostarda em zigue-zague
    p.append(polyline("34,62 44,58 54,64 64,58 74,64 84,58 94,62", a, 4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 43 schnitzel
def schnitzel():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = plate(cy=92)
    d = ("M 22 68 Q 26 46 50 42 Q 80 38 100 52 Q 110 64 100 78 "
         "Q 80 92 50 90 Q 26 88 22 68 Z")
    p.append(path_fill(d, a))
    p.append(path_fill("M 28 80 Q 52 90 76 88 Q 96 86 100 78 Q 80 88 50 88 "
                       "Q 34 86 28 80 Z", a_s))
    p.append(light_line(32, 54, 46, 48, a_l, sw=6))
    p.append(path(d, "none"))
    # farelo crocante + limão + salsinha
    for cx, cy in [(44, 60), (64, 54), (84, 62), (56, 76), (76, 76)]:
        p.append(circ_fill(cx, cy, 3, o_s))
    p.append(path("M 84 78 A 12 12 0 0 1 108 78 Z", a_l, sw=4))
    p.append(line(90, 74, 102, 74, OUTLINE, sw=4))
    p.append(leaf(28, 84, 16, 8))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 44 fondue
def fondue():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = []
    # garfo com cubo de pão mergulhando
    p.append(line(92, 14, 78, 44, OUTLINE, sw=5))
    p.append(rect_fill(68, 42, 16, 16, 4, o_l))
    p.append(rect(68, 42, 16, 16, 4, "none", sw=4))
    # panela de fondue
    p.append(rect_fill(28, 48, 72, 38, 10, v))
    p.append(rect_fill(28, 74, 72, 12, 6, vs))
    p.append(light_line(36, 56, 50, 56, vl, sw=6))
    p.append(rect(28, 48, 72, 38, 10, "none"))
    # queijo derretido na boca
    p.append(f'<ellipse cx="64" cy="50" rx="36" ry="8" fill="{a}"/>')
    p.append(f'<ellipse cx="64" cy="50" rx="36" ry="8" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    # suporte + chama
    p.append(line(40, 86, 34, 104, OUTLINE, sw=5))
    p.append(line(88, 86, 94, 104, OUTLINE, sw=5))
    p.append(path("M 64 92 Q 56 102 64 112 Q 72 102 64 92 Z", o, sw=4))
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 45 raclette
def raclette():
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    # meia-roda de queijo grande, sem prato (o prato virava "anel de Saturno")
    d = "M 14 84 A 50 48 0 0 1 114 84 Z"
    p = []
    p.append(path_fill(d, a))
    p.append(path_fill("M 20 84 A 60 60 0 0 1 108 84 Z", a_s))
    p.append(light_line(32, 54, 44, 44, a_l, sw=6))
    p.append(path(d, "none"))
    # queijo derretido pingando
    p.append(path("M 50 84 L 50 96 Q 50 102 56 102 Q 62 102 62 96 L 62 84 Z",
                  a, sw=4))
    p.append(path("M 76 84 L 76 94 Q 76 100 82 100 Q 88 100 88 94 L 88 84 Z",
                  a, sw=4))
    # batatas ao lado da roda
    p.append(circ(28, 92, 8, WHITE, sw=4))
    p.append(circ(100, 92, 8, WHITE, sw=4))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 46 crepe
def crepe():
    o, o_s, o_l = FAM["laranja"]
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    p = plate(cy=92)
    d = "M 64 24 L 104 82 Q 106 90 98 90 H 30 Q 22 90 24 82 Z"
    p.append(path_fill(d, o_l))
    p.append(path_fill("M 30 80 H 98 L 98 90 H 30 Z", o))
    p.append(light_line(48, 34, 58, 50, WHITE, sw=6))
    p.append(path(d, "none"))
    # calda de chocolate em zigue-zague
    p.append(polyline("44,44 54,52 64,44 74,52 84,44", o_s, 4))
    p.append(polyline("44,62 54,70 64,62 74,70 84,62", o_s, 4))
    # morango
    p.append(circ(84, 76, 8, v, sw=4))
    p.append(leaf(86, 70, 12, 6))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 47 ratatouille
def ratatouille():
    v, vs, vl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    o, o_s, o_l = FAM["laranja"]
    p = steam(48, 66)
    # travessa rasa com alças
    p.append(rect_fill(8, 58, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(8, 58, 12, 10, 5, "none", sw=4))
    p.append(rect_fill(108, 58, 12, 10, 5, NEUTRAL_DARK))
    p.append(rect(108, 58, 12, 10, 5, "none", sw=4))
    d = "M 14 60 H 114 C 114 86 96 100 64 100 C 32 100 14 86 14 60 Z"
    p.append(path_fill(d, NEUTRAL_DARK))
    p.append(path(d, "none"))
    # fileira de legumes fatiados coloridos
    for cx, cy, fill in [(34, 58, v), (50, 54, g), (66, 58, r),
                         (82, 54, a), (98, 58, o)]:
        p.append(circ(cx, cy, 10, fill, sw=4))
        p.append(circ_fill(cx, cy, 4, WHITE))
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 48 escargot
def escargot():
    o, o_s, o_l = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    # antenas com olhinhos
    p.append(line(48, 32, 42, 16, OUTLINE, sw=4))
    p.append(line(62, 30, 64, 14, OUTLINE, sw=4))
    p.append(circ_fill(42, 14, 3, OUTLINE))
    p.append(circ_fill(64, 12, 3, OUTLINE))
    # concha espiral
    p.append(circ_fill(56, 58, 30, o))
    p.append(path_fill("M 34 74 A 30 30 0 0 0 78 74 Z", o_s))
    p.append(light_line(36, 42, 46, 34, o_l, sw=6))
    p.append(circ(56, 58, 30, "none"))
    p.append(path("M 56 58 m -15 0 a 15 15 0 1 1 15 15 "
                  "a 9 9 0 1 1 -9 -9 a 4 4 0 1 1 4 4",
                  "none", sw=4, stroke=OUTLINE))
    # corpo verde
    d = "M 30 92 L 30 82 Q 30 74 38 74 L 100 74 Q 108 74 108 82 L 108 92 Z"
    p.append(path_fill(d, g))
    p.append(path_fill("M 30 86 L 108 86 L 108 92 L 30 92 Z", gs))
    p.append(path(d, "none"))
    p.append(spark(112, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 49 baguette
def baguette():
    o, o_s, o_l = FAM["laranja"]
    p = []
    # pão comprido na diagonal
    p.append(double_path("M 20 98 Q 44 90 64 64 Q 84 40 108 28", o_l, w=18,
                         ow=28))
    # cortes diagonais
    for x1, y1, x2, y2 in [(42, 84, 52, 74), (60, 66, 70, 56),
                          (78, 48, 88, 38)]:
        p.append(line(x1, y1, x2, y2, OUTLINE, sw=4))
    # brilho ao longo do pão
    p.append(light_line(30, 92, 44, 80, WHITE, sw=6))
    p.append(spark(14, 18, 7))
    return "".join(p)


# ---------------------------------------------------------------- 50 macaron
def macaron():
    r, rs, rl = FAM["rosa"]
    p = []
    # casca inferior
    p.append(f'<ellipse cx="64" cy="84" rx="40" ry="16" fill="{r}"/>')
    p.append(f'<ellipse cx="64" cy="90" rx="30" ry="7" fill="{rs}"/>')
    p.append(f'<ellipse cx="64" cy="84" rx="40" ry="16" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    # recheio branco ondulado
    d = ("M 28 62 Q 40 54 52 62 T 76 62 T 100 62 L 100 72 L 28 72 Z")
    p.append(path_fill(d, WHITE))
    p.append(path(d, "none", sw=4))
    # casca superior
    p.append(f'<ellipse cx="64" cy="46" rx="40" ry="16" fill="{r}"/>')
    p.append(f'<ellipse cx="64" cy="40" rx="30" ry="6" fill="{rl}"/>')
    p.append(light_line(34, 40, 46, 34, rl, sw=6))
    p.append(f'<ellipse cx="64" cy="46" rx="40" ry="16" fill="none" '
            f'stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" '
            'stroke-linejoin="round"/>')
    p.append(spark(112, 18, 7))
    return "".join(p)


ICONS = [
    ("sashimi", sashimi), ("tempura", tempura), ("miso-soup", miso_soup),
    ("bento", bento), ("onigiri", onigiri), ("kimchi", kimchi),
    ("bibimbap", bibimbap), ("bulgogi", bulgogi), ("pho", pho),
    ("pad-thai", pad_thai), ("tom-yum", tom_yum), ("curry", curry),
    ("naan", naan), ("samosa", samosa), ("tandoori", tandoori),
    ("biryani", biryani), ("falafel", falafel), ("hummus", hummus),
    ("shawarma", shawarma), ("kebab", kebab), ("pita", pita),
    ("couscous", couscous), ("tagine", tagine), ("paella", paella),
    ("tapas", tapas), ("churros", churros), ("empanada", empanada),
    ("arepa", arepa), ("ceviche", ceviche), ("feijoada", feijoada),
    ("brigadeiro", brigadeiro), ("pao-de-queijo", pao_de_queijo),
    ("acaraje", acaraje), ("moqueca", moqueca), ("burrito", burrito),
    ("quesadilla", quesadilla), ("enchilada", enchilada),
    ("guacamole", guacamole), ("salsa", salsa), ("nachos", nachos),
    ("pretzel", pretzel), ("bratwurst", bratwurst), ("schnitzel", schnitzel),
    ("fondue", fondue), ("raclette", raclette), ("crepe", crepe),
    ("ratatouille", ratatouille), ("escargot", escargot),
    ("baguette", baguette), ("macaron", macaron),
]

if __name__ == "__main__":
    n = 0
    for name, fn in ICONS:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(ICONS)} ícones gravados")
