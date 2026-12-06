#!/usr/bin/env python3
"""ICONOTECA — ícones-fonte: ESPORTES RADICAIS E INVERNO (50 ícones).
Estilo Lineal Color (Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada de kit.py. Objeto APERTADO (100-112), conteúdo em 8-120,
centrado em (64,64). Camadas: base sem traço -> sombra -> luz ->
contorno redesenhado -> detalhes -> 1 faísca amarela.
Pessoas: pessoa padrão (cabeça círculo + ombros/corpo) variando
equipamento e cor. Saída: source/svg/<nome>.svg (não sobrescreve).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT_SVG = os.path.join(BASE, "svg")
os.makedirs(OUT_SVG, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT_SVG, name + ".svg")
    if os.path.exists(p):
        print(f"PULADO {name}: já existe, não sobrescrito")
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

def head(cx, cy, r=13, skin=NEUTRAL_LIGHT, cap=None):
    """Cabeça padrão: círculo + sombra + luz + contorno (+ gorro opcional)."""
    p = [circ_fill(cx, cy, r, skin),
         shadow_cap_circle(cx, cy, r, cy + r // 2, NEUTRAL_DARK),
         light_line(cx - r + 4, cy - r + 8, cx - r + 14, cy - r - 2, WHITE, sw=5),
         circ(cx, cy, r, "none")]
    if cap:
        p.append(path(f"M {cx-r} {cy} A {r} {r} 0 0 1 {cx+r} {cy} Z", cap, sw=4))
        p.append(circ_fill(cx, cy - r, 4, WHITE))
    p.append(circ_fill(cx - 5, cy - 1, 4, OUTLINE))  # olhos (diam. 8)
    p.append(circ_fill(cx + 5, cy - 1, 4, OUTLINE))
    return "".join(p)

def limb(x1, y1, x2, y2, color, w=12):
    return double_path(f"M {x1} {y1} L {x2} {y2}", color, w=w)

def ski_pair(y1, y2, c1, c2):
    """Dois esquis paralelos horizontais com pontas levantadas."""
    p = [double_line(16, y1, 106, y1, c1, w=8, ow=18),
         double_line(16, y2, 106, y2, c2, w=8, ow=18),
         path("M 16 " + str(y1) + " Q 10 " + str(y1 - 2) + " 12 " + str(y1 - 8), "none", sw=5, stroke=c1),
         path("M 16 " + str(y2) + " Q 10 " + str(y2 - 2) + " 12 " + str(y2 - 8), "none", sw=5, stroke=c2)]
    return "".join(p)

def skate_blade(x1, x2, y=106):
    return line(x1, y, x2, y, NEUTRAL_MID, sw=5)

# ================================================================ 1 skier
def skier():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(head(54, 34, cap=v))
    p.append(limb(54, 48, 76, 74, b))            # tronco inclinado
    p.append(limb(76, 74, 64, 96, b))            # pernas
    p.append(limb(76, 74, 90, 94, b))
    p.append(line(72, 66, 100, 100, OUTLINE))    # bastões
    p.append(line(62, 62, 38, 100, OUTLINE))
    p.append(ski_pair(100, 110, v, b))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 2 snow-skier
def snow_skier():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(head(52, 36, cap=v))
    p.append(limb(52, 50, 60, 78, g))            # tronco
    p.append(limb(60, 78, 46, 100, g))           # pernas
    p.append(limb(60, 78, 76, 100, g))
    p.append(double_line(14, 106, 114, 106, v, w=8, ow=18))  # 1 esqui longo
    p.append(line(64, 72, 94, 104, OUTLINE))      # 1 bastão
    p.append(circ_fill(100, 40, 4, WHITE))       # neve
    p.append(circ_fill(20, 44, 4, WHITE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 3 ice-skater
def ice_skater():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(head(58, 34))
    p.append(limb(58, 48, 52, 76, r))            # tronco
    p.append(limb(52, 76, 86, 94, r))            # perna estendida p/ trás
    p.append(limb(52, 76, 44, 100, r))           # perna de apoio
    p.append(double_path("M 56 56 L 30 68", r, w=8, ow=18))   # braços abertos
    p.append(double_path("M 56 56 L 84 62", r, w=8, ow=18))
    p.append(rect(38, 94, 14, 10, 4, WHITE, sw=4))              # bota
    p.append(skate_blade(32, 58))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 4 figure-skater
def figure_skater():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(head(64, 28, 12))
    p.append(double_path("M 62 40 L 40 26", r, w=8, ow=18))   # braços p/ cima
    p.append(double_path("M 66 40 L 88 26", r, w=8, ow=18))
    d = "M 50 48 L 78 48 L 88 88 L 40 88 Z"       # vestido (saia rodada)
    p.append(path_fill(d, r))
    p.append(path_fill("M 40 88 L 88 88 L 86 80 L 42 80 Z", rs))
    p.append(light_line(54, 54, 62, 54, rl, sw=5))
    p.append(path(d, "none"))
    p.append(limb(64, 88, 64, 102, NEUTRAL_DARK, w=8))          # perna
    p.append(skate_blade(52, 78))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 5 hockey-player
def hockey_player():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(head(52, 36, cap=b))
    p.append(limb(52, 50, 58, 80, v))            # tronco
    p.append(limb(58, 80, 44, 102, v))           # pernas
    p.append(limb(58, 80, 74, 100, v))
    p.append(double_line(62, 64, 98, 100, NEUTRAL_DARK, w=8, ow=18))  # taco
    p.append(path_fill("M 98 100 L 108 100 L 108 110 L 98 110 Z", NEUTRAL_DARK))
    p.append(path("M 98 100 L 108 100 L 108 110 L 98 110 Z", "none", sw=4))
    p.append(rect_fill(84, 104, 20, 9, 4, OUTLINE))               # disco
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 6 hockey-stick
def hockey_stick():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(double_line(36, 14, 72, 92, NEUTRAL_DARK, w=10, ow=20))  # haste
    p.append(line(44, 34, 58, 40, WHITE, sw=4))                        # fita
    p.append(line(50, 52, 64, 58, WHITE, sw=4))
    d = "M 72 92 L 110 92 L 110 106 L 72 106 Z"                         # lâmina
    p.append(path_fill(d, o))
    p.append(rect_fill(72, 98, 38, 8, 4, os_))
    p.append(light_line(78, 96, 100, 96, ol, sw=5))
    p.append(path(d, "none"))
    p.append(rect_fill(18, 100, 24, 10, 5, OUTLINE))                  # disco
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 7 puck
def puck():
    p = []
    p.append(circ_fill(64, 64, 42, NEUTRAL_DARK))
    p.append(shadow_cap_circle(64, 64, 42, 82, OUTLINE))
    p.append(f'<ellipse cx="64" cy="48" rx="34" ry="12" fill="{NEUTRAL_MID}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(circ(64, 64, 42, "none"))
    p.append(line(28, 64, 100, 64, NEUTRAL_MID, sw=4))
    p.append(spark(108, 18, 7))
    return "".join(p)

# ================================================================ 8 bobsled
def bobsled():
    v, vs, vl = FAM["vermelho"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for cx, fam in ((40, b), (64, g), (88, a)):   # 3 capacetes
        p.append(circ_fill(cx, 52, 11, fam))
        p.append(circ(cx, 52, 11, "none", sw=4))
    d = "M 16 84 Q 16 62 38 62 L 98 62 Q 116 62 116 76 Q 116 90 100 90 L 24 90 Q 16 90 16 84 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(20, 82, 92, 8, 4, vs))
    p.append(light_line(26, 68, 44, 68, vl, sw=6))
    p.append(path(d, "none"))
    p.append(line(24, 98, 108, 98, NEUTRAL_DARK, sw=6))   # corredores
    p.append(line(36, 90, 36, 98, OUTLINE))
    p.append(line(92, 90, 92, 98, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 9 luge
def luge():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(head(32, 80, 11, cap=b))          # cabeça atrás (pés p/ frente)
    p.append(double_path("M 44 86 L 96 90", b, w=12, ow=22))   # corpo deitado
    p.append(double_path("M 96 90 L 110 78", b, w=10, ow=20))  # pés p/ cima
    p.append(double_line(14, 100, 114, 100, c, w=10, ow=20))   # trenó
    p.append(line(24, 100, 24, 110, OUTLINE))
    p.append(line(104, 100, 104, 110, OUTLINE))
    p.append(line(24, 110, 104, 110, NEUTRAL_DARK, sw=5))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 10 skeleton-sled
def skeleton_sled():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(head(96, 78, 11, cap=v))          # cabeça na frente
    p.append(double_path("M 84 84 L 34 88", v, w=12, ow=22))   # corpo deitado
    p.append(double_path("M 34 88 L 20 76", v, w=10, ow=20))   # pés atrás p/ cima
    p.append(double_line(14, 98, 114, 98, NEUTRAL_DARK, w=10, ow=20))  # trenó
    p.append(line(24, 98, 24, 108, OUTLINE))
    p.append(line(104, 98, 104, 108, OUTLINE))
    p.append(line(24, 108, 104, 108, NEUTRAL_DARK, sw=5))
    p.append(spark(18, 18, 7))
    return "".join(p)

# ================================================================ 11 curling-stone
def curling_stone():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(64, 72, 40, NEUTRAL_MID))
    p.append(shadow_cap_circle(64, 72, 40, 88, NEUTRAL_DARK))
    p.append(light_line(38, 52, 52, 40, WHITE, sw=8))
    p.append(circ(64, 72, 40, "none"))
    p.append(circ(64, 72, 26, WHITE, sw=4))      # anel interno
    p.append(line(28, 72, 100, 72, v, sw=8))   # faixa vermelha
    p.append(path("M 46 38 Q 64 18 82 38", "none", sw=6, stroke=OUTLINE))  # alça
    p.append(rect(56, 22, 16, 10, 5, v, sw=4))                        # pegada
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 12 curling-broom
def curling_broom():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(34, 98, 100, 20, NEUTRAL_DARK, w=10, ow=20))  # cabo
    d = "M 12 96 L 46 108 L 40 124 L 10 114 Z"     # cabeça da vassoura
    p.append(path_fill(d, a))
    p.append(path_fill("M 10 114 L 40 124 L 38 118 L 12 110 Z", a_s))
    p.append(light_line(18, 102, 32, 106, a_l, sw=5))
    p.append(path(d, "none"))
    p.append(line(20, 112, 30, 118, OUTLINE))     # cerdas
    p.append(line(26, 108, 36, 114, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 13 ski-jump
def ski_jump():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(double_path("M 14 108 Q 58 108 82 84 Q 98 68 106 44", b, w=14, ow=24))  # rampa
    p.append(line(14, 114, 114, 114, WHITE, sw=5))   # neve
    p.append(circ_fill(94, 26, 10, NEUTRAL_LIGHT))    # esquiador voando
    p.append(circ(94, 26, 10, "none", sw=4))
    p.append(double_path("M 92 38 L 80 54", v, w=9, ow=19))
    p.append(line(72, 58, 102, 46, v, sw=6))      # esquis em V
    p.append(line(72, 58, 104, 64, v, sw=6))
    p.append(spark(18, 18, 7))
    return "".join(p)

# ================================================================ 14 snowmobile
def snowmobile():
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 18 84 L 26 56 Q 28 48 38 48 L 88 48 Q 100 48 104 58 L 110 84 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(18, 76, 92, 8, 4, vs))
    p.append(light_line(28, 56, 44, 56, vl, sw=6))
    p.append(path(d, "none"))
    p.append(polygon("40,48 54,26 70,26 76,48", cl, sw=4))          # para-brisa
    p.append(circ_fill(100, 66, 5, WHITE))                            # farol
    p.append(rect_fill(22, 88, 62, 14, 7, OUTLINE))           # esteira
    p.append(line(32, 95, 74, 95, WHITE, sw=4))
    p.append(line(96, 92, 118, 84, NEUTRAL_MID, sw=5))        # esqui dianteiro
    p.append(line(88, 48, 100, 40, OUTLINE))                  # guidão
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 15 snowshoe
def snowshoe():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(f'<ellipse cx="64" cy="64" rx="36" ry="48" fill="{o}" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="64" cy="88" rx="30" ry="22" fill="{os_}"/>')
    p.append(f'<ellipse cx="64" cy="64" rx="22" ry="34" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(light_line(44, 30, 56, 24, ol, sw=6))
    p.append(line(48, 40, 80, 88, OUTLINE))                   # cadarço cruzado
    p.append(line(80, 40, 48, 88, OUTLINE))
    p.append(line(64, 34, 64, 94, OUTLINE))
    p.append(rect(52, 56, 24, 16, 6, OUTLINE, sw=4))          # fixação
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 16 ice-climbing
def ice_climbing():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 12 110 L 62 16 L 116 110 Z"             # parede de gelo
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path_fill("M 62 16 L 116 110 L 84 110 Z", cl))
    p.append(light_line(40, 60, 52, 40, WHITE, sw=6))
    p.append(path(d, "none"))
    p.append(line(30, 88, 58, 88, c, sw=4))
    p.append(head(80, 48, 9, cap=v))
    p.append(double_path("M 78 58 L 70 82", v, w=8, ow=18))   # alpinista
    p.append(double_path("M 70 82 L 60 100", v, w=8, ow=18))
    p.append(double_path("M 70 82 L 84 98", v, w=8, ow=18))
    p.append(line(72, 62, 58, 44, OUTLINE))                     # picaretas
    p.append(line(86, 62, 100, 46, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 17 avalanche
def avalanche():
    p = []
    d = "M 10 110 L 60 18 L 118 110 Z"             # montanha
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path_fill("M 60 18 L 118 110 L 88 110 Z", NEUTRAL_DARK))
    p.append(path_fill("M 48 40 L 60 18 L 72 40 L 64 34 L 56 40 Z", WHITE))
    p.append(path(d, "none"))
    for cx, cy, r in ((32, 98, 14), (54, 102, 16), (78, 100, 15), (98, 106, 12)):
        p.append(circ_fill(cx, cy, r, WHITE))     # nuvem de neve rolando
        p.append(circ(cx, cy, r, "none", sw=4))
    p.append(line(18, 76, 34, 76, WHITE, sw=4))
    p.append(line(96, 60, 112, 60, WHITE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 18 snow-cave
def snow_cave():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 12 110 A 52 52 0 0 1 116 110 Z"         # monte de neve
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path_fill("M 86 110 A 52 52 0 0 0 116 110 L 116 110 Z", NEUTRAL_MID))
    p.append(light_line(30, 44, 48, 32, cl, sw=7))
    p.append(path(d, "none"))
    p.append(path_fill("M 50 110 A 14 18 0 0 1 78 110 Z", OUTLINE))  # entrada escura
    p.append(path("M 50 110 A 14 18 0 0 1 78 110 Z", "none", sw=4))
    p.append(polygon("34,58 40,58 37,74", cl, sw=4))   # pingentes de gelo
    p.append(polygon("90,58 96,58 93,72", cl, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 19 igloo
def igloo():
    c, cs, cl = FAM["ciano"]
    p = []
    d = "M 16 110 A 48 48 0 0 1 112 110 Z"         # cúpula
    p.append(path_fill(d, NEUTRAL_LIGHT))
    p.append(path_fill("M 84 110 A 48 48 0 0 0 112 110 L 112 110 Z", NEUTRAL_MID))
    p.append(light_line(32, 46, 48, 34, WHITE, sw=7))
    p.append(path(d, "none"))
    p.append(path("M 20 86 A 48 48 0 0 1 108 86", "none", sw=4, stroke=OUTLINE))  # juntas
    p.append(line(64, 62, 64, 86, OUTLINE))
    p.append(line(40, 70, 40, 96, OUTLINE))
    p.append(line(88, 70, 88, 96, OUTLINE))
    p.append(rect(50, 86, 28, 24, 8, OUTLINE, sw=4))   # entrada
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 20 ice-fishing
def ice_fishing():
    o, os_, ol = FAM["laranja"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(f'<ellipse cx="64" cy="98" rx="50" ry="14" fill="{bl}" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="66" cy="94" rx="18" ry="8" fill="{bs}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(head(40, 50, 12, cap=o))
    p.append(limb(40, 64, 46, 88, o))             # pescador sentado
    p.append(double_line(48, 58, 106, 34, NEUTRAL_DARK, w=6, ow=16))  # vara
    p.append(line(106, 34, 74, 90, OUTLINE, dash="5 5"))              # linha
    p.append(polygon("66,90 78,94 66,98", WHITE, sw=4))               # peixe no buraco
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 21 parka
def parka():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 44 22 Q 64 10 84 22 L 96 42 L 108 104 Q 108 112 100 112 L 28 112 Q 20 112 20 104 L 32 42 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(20, 100, 88, 12, 6, vs))
    p.append(light_line(36, 46, 48, 46, vl, sw=6))
    p.append(path(d, "none"))
    p.append(circ(64, 32, 18, NEUTRAL_LIGHT))     # capuz com pele
    p.append(circ_fill(64, 34, 11, NEUTRAL_LIGHT))
    p.append(circ(64, 34, 11, "none", sw=4))
    p.append(line(64, 50, 64, 108, OUTLINE))      # zíper
    p.append(rect(30, 76, 18, 16, 5, vs, sw=4))   # bolsos
    p.append(rect(80, 76, 18, 16, 5, vs, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 22 snow-pants
def snow_pants():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect(38, 14, 52, 16, 7, bs))         # cós
    d = "M 38 30 L 90 30 L 94 110 L 68 110 L 64 62 L 60 110 L 34 110 Z"
    p.append(path_fill(d, b))
    p.append(rect_fill(34, 100, 60, 10, 5, bs))
    p.append(light_line(44, 40, 56, 40, bl, sw=6))
    p.append(path(d, "none"))
    p.append(rect_fill(34, 100, 26, 10, 5, WHITE))   # punhos com neve
    p.append(rect_fill(68, 100, 26, 10, 5, WHITE))
    p.append(line(64, 30, 64, 62, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 23 ski-goggles
def ski_goggles():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(10, 50, 108, 18, 9, OUTLINE))  # tira
    p.append(rect(18, 42, 42, 36, 13, c))          # lente esq.
    p.append(rect(68, 42, 42, 36, 13, c))          # lente dir.
    p.append(light_line(26, 50, 38, 50, cl, sw=6))
    p.append(light_line(76, 50, 88, 50, cl, sw=6))
    p.append(line(60, 56, 68, 56, OUTLINE))           # ponte
    p.append(line(28, 70, 50, 70, cs, sw=4))
    p.append(line(78, 70, 100, 70, cs, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 24 ski-helmet
def ski_helmet():
    v, vs, vl = FAM["vermelho"]
    p = []
    d = "M 20 86 A 44 42 0 0 1 108 86 L 108 94 L 20 94 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(20, 84, 88, 10, 5, vs))
    p.append(light_line(34, 40, 50, 30, vl, sw=7))
    p.append(path(d, "none"))
    p.append(rect_fill(20, 74, 14, 22, 6, OUTLINE))   # orelheiras
    p.append(rect_fill(94, 74, 14, 22, 6, OUTLINE))
    p.append(rect(20, 52, 88, 12, 6, OUTLINE, sw=4))  # tira dos óculos
    p.append(line(52, 28, 52, 38, OUTLINE))           # respiros
    p.append(line(64, 26, 64, 36, OUTLINE))
    p.append(line(76, 28, 76, 38, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 25 ski-boots
def ski_boots():
    b, bs, bl = FAM["azul"]
    p = []
    for x0, fam in ((18, b), (66, b)):
        d = (f"M {x0} 22 L {x0+24} 22 L {x0+24} 70 L {x0+42} 70 "
             f"L {x0+42} 96 L {x0} 96 Z")
        p.append(path_fill(d, fam))
        p.append(rect_fill(x0, 86, 42, 10, 5, bs))
        p.append(light_line(x0 + 6, 30, x0 + 6, 50, bl, sw=5))
        p.append(path(d, "none"))
        p.append(line(x0 + 4, 40, x0 + 20, 40, OUTLINE))   # fivelas
        p.append(line(x0 + 4, 56, x0 + 20, 56, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 26 snowboard-boots
def snowboard_boots():
    g, gs, gl = FAM["verde"]
    p = []
    d = "M 34 18 L 68 18 L 68 62 L 98 62 Q 104 62 104 70 L 104 96 L 34 96 Z"
    p.append(path_fill(d, g))
    p.append(rect_fill(34, 86, 70, 10, 5, gs))
    p.append(light_line(42, 26, 42, 50, gl, sw=6))
    p.append(path(d, "none"))
    p.append(line(40, 30, 62, 40, WHITE, sw=4))       # cadarços cruzados
    p.append(line(62, 30, 40, 40, WHITE, sw=4))
    p.append(line(40, 46, 62, 56, WHITE, sw=4))
    p.append(line(62, 46, 40, 56, WHITE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 27 bindings
def bindings():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect(26, 26, 22, 52, 8, b))          # highback
    p.append(light_line(32, 34, 42, 34, bl, sw=5))
    p.append(rect_fill(22, 78, 84, 20, 9, NEUTRAL_MID))  # base
    p.append(rect(22, 78, 84, 20, 9, "none"))
    p.append(double_path("M 30 84 L 98 92", o, w=9, ow=19))  # tiras
    p.append(double_path("M 98 84 L 30 92", o, w=9, ow=19))
    p.append(circ_fill(34, 88, 4, WHITE))
    p.append(circ_fill(94, 88, 4, WHITE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 28 ski-lift
def ski_lift():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(18, 18, 12, 94, 5, NEUTRAL_DARK))   # torre
    p.append(rect(18, 18, 12, 94, 5, "none"))
    p.append(line(10, 30, 54, 30, OUTLINE, sw=6))          # braço
    p.append(line(24, 30, 116, 30, OUTLINE, sw=4))         # cabo
    p.append(line(88, 30, 88, 54, OUTLINE, sw=5))          # pendural
    p.append(rect(74, 54, 10, 28, 4, v))                # encosto
    p.append(rect(74, 78, 36, 10, 4, v))                # assento
    p.append(line(74, 62, 110, 62, OUTLINE, sw=4))         # barra de segurança
    p.append(line(110, 62, 110, 80, OUTLINE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 29 gondola
def gondola():
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(line(10, 22, 118, 22, OUTLINE, sw=4))         # cabo
    p.append(line(52, 22, 52, 40, OUTLINE, sw=5))          # pendurais
    p.append(line(76, 22, 76, 40, OUTLINE, sw=5))
    d = "M 32 40 L 96 40 Q 104 40 104 52 L 104 96 Q 104 108 92 108 L 36 108 Q 24 108 24 96 L 24 52 Q 24 40 32 40 Z"
    p.append(path_fill(d, v))
    p.append(rect_fill(24, 96, 80, 12, 6, vs))
    p.append(light_line(32, 46, 48, 46, vl, sw=6))
    p.append(path(d, "none"))
    p.append(rect(38, 54, 52, 30, 9, cl))                  # janela
    p.append(line(64, 54, 64, 84, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 30 chairlift
def chairlift():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(line(10, 18, 118, 18, OUTLINE, sw=4))         # cabo
    p.append(line(64, 18, 64, 44, OUTLINE, sw=5))          # pendural
    p.append(rect(40, 44, 10, 42, 4, b))                # encosto
    p.append(rect(40, 82, 46, 10, 4, b))                # assento
    p.append(light_line(46, 52, 46, 72, bl, sw=5))
    p.append(path("M 40 60 L 86 60 L 86 78", "none", sw=5, stroke=OUTLINE))  # barra
    p.append(line(52, 92, 52, 106, OUTLINE, sw=4))         # apoio de pé
    p.append(line(52, 106, 76, 106, OUTLINE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 31 ski-pole
def ski_pole():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(double_line(46, 18, 88, 106, NEUTRAL_DARK, w=8, ow=18))  # haste
    p.append(rect(36, 12, 18, 22, 8, OUTLINE, sw=4))                  # punho
    p.append(f'<ellipse cx="90" cy="104" rx="13" ry="7" fill="{o}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(line(90, 104, 94, 114, OUTLINE, sw=4))                   # ponta
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 32 ski-mask
def ski_mask():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(f'<ellipse cx="64" cy="64" rx="42" ry="36" fill="{b}" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="64" cy="88" rx="34" ry="12" fill="{bs}"/>')
    p.append(f'<ellipse cx="46" cy="56" rx="11" ry="8" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="82" cy="56" rx="11" ry="8" fill="{WHITE}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(light_line(34, 36, 48, 30, bl, sw=6))
    p.append(line(64, 66, 64, 78, OUTLINE))           # nariz
    p.append(line(54, 92, 74, 92, OUTLINE))           # boca
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 33 balaclava
def balaclava():
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 22 110 A 42 46 0 0 1 106 110 Z"         # capuz
    p.append(path_fill(d, o))
    p.append(path_fill("M 84 110 A 42 46 0 0 0 106 110 L 106 110 Z", os_))
    p.append(light_line(34, 44, 48, 32, ol, sw=6))
    p.append(path(d, "none"))
    p.append(f'<ellipse cx="64" cy="60" rx="17" ry="21" fill="{NEUTRAL_LIGHT}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(circ_fill(58, 56, 4, OUTLINE))       # olhos
    p.append(circ_fill(70, 56, 4, OUTLINE))
    p.append(line(58, 72, 70, 72, OUTLINE))       # boca
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 34 hand-warmer
def hand_warmer():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path("M 42 30 Q 48 22 42 14", "none", sw=5, stroke=o))  # calor
    p.append(path("M 64 30 Q 70 22 64 14", "none", sw=5, stroke=o))
    p.append(path("M 86 30 Q 92 22 86 14", "none", sw=5, stroke=o))
    p.append(rect(28, 38, 72, 52, 16, v))      # sachê
    p.append(rect_fill(28, 76, 72, 14, 7, vs))
    p.append(light_line(38, 48, 54, 48, vl, sw=6))
    p.append(rect(44, 54, 40, 20, 7, WHITE, sw=4))  # rótulo
    p.append(line(52, 64, 76, 64, v, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 35 cocoa-mug
def cocoa_mug():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path("M 40 30 Q 46 22 40 14", "none", sw=5, stroke=o))  # vapor
    p.append(path("M 64 30 Q 70 22 64 14", "none", sw=5, stroke=o))
    p.append(rect(28, 42, 56, 58, 10, o))      # caneca
    p.append(rect_fill(28, 88, 56, 12, 6, os_))
    p.append(light_line(36, 52, 48, 52, ol, sw=6))
    p.append(path("M 84 54 Q 104 54 104 70 Q 104 86 84 86", "none", sw=6, stroke=OUTLINE))  # alça
    p.append(f'<ellipse cx="56" cy="42" rx="28" ry="8" fill="{os_}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(rect(42, 26, 16, 12, 5, WHITE, sw=4))   # marshmallows
    p.append(rect(60, 24, 16, 12, 5, WHITE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 36 hot-chocolate
def hot_chocolate():
    r, rs, rl = FAM["rosa"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(path("M 48 26 Q 54 18 48 10", "none", sw=5, stroke=o))  # vapor
    p.append(path("M 72 26 Q 78 18 72 10", "none", sw=5, stroke=o))
    p.append(rect(36, 34, 56, 68, 10, r))      # xícara alta
    p.append(rect_fill(36, 90, 56, 12, 6, rs))
    p.append(light_line(44, 44, 56, 44, rl, sw=6))
    p.append(f'<ellipse cx="64" cy="34" rx="28" ry="8" fill="{os_}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(line(48, 26, 82, 40, o, sw=5))    # canela
    p.append(f'<ellipse cx="64" cy="110" rx="44" ry="8" fill="{NEUTRAL_MID}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(rect(52, 22, 16, 10, 3, OUTLINE, sw=4))  # quadrado de chocolate
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 37 marshmallow
def marshmallow():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(line(24, 106, 104, 26, OUTLINE, sw=4))   # espeto
    p.append(rect(38, 66, 28, 20, 10, WHITE))         # marshmallow 1
    p.append(rect_fill(38, 76, 28, 10, 5, "#FFC9A3"))
    p.append(rect(62, 42, 28, 20, 10, WHITE))         # marshmallow 2
    p.append(rect_fill(62, 52, 28, 10, 5, "#FFC9A3"))
    p.append(line(44, 76, 60, 76, r, sw=4))        # faixa rosa
    p.append(line(68, 52, 84, 52, r, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 38 hearth
def hearth():
    v, vs, vl = FAM["vermelho"]
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect(14, 12, 100, 14, 6, v))      # manta
    p.append(rect(20, 26, 88, 86, 10, NEUTRAL_MID))   # lareira
    p.append(line(20, 54, 108, 54, OUTLINE))      # tijolos
    p.append(line(20, 82, 108, 82, OUTLINE))
    p.append(line(56, 26, 56, 54, OUTLINE))
    p.append(line(38, 54, 38, 82, OUTLINE))
    p.append(line(74, 54, 74, 82, OUTLINE))
    d = "M 40 112 L 40 66 A 24 24 0 0 1 88 66 L 88 112 Z"   # boca escura
    p.append(path_fill(d, OUTLINE))
    p.append(path(d, "none", sw=4))
    f = "M 64 106 Q 48 90 56 72 Q 60 80 64 68 Q 68 80 72 72 Q 80 90 64 106 Z"
    p.append(path_fill(f, a))                   # chama
    p.append(path(f, "none", sw=4))
    p.append(path_fill("M 64 106 Q 56 94 60 84 Q 64 90 68 84 Q 72 94 64 106 Z", o))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 39 firewood
def firewood():
    o, os_, ol = FAM["laranja"]
    p = []
    for cx, cy in ((64, 40), (51, 66), (77, 66), (38, 94), (64, 94), (90, 94)):
        p.append(circ_fill(cx, cy, 14, ol))       # pontas dos troncos
        p.append(circ(cx, cy, 14, "none", sw=4))
        p.append(circ(cx, cy, 7, os_, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 40 log
def log():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(14, 48, 88, 32, 16, o))
    p.append(rect_fill(14, 72, 88, 8, 4, os_))
    p.append(light_line(24, 56, 48, 56, ol, sw=6))
    p.append(rect(14, 48, 88, 32, 16, "none"))
    p.append(f'<ellipse cx="102" cy="64" rx="10" ry="16" fill="{ol}" stroke="{OUTLINE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<ellipse cx="102" cy="64" rx="5" ry="9" fill="none" stroke="{os_}" stroke-width="4"/>')
    p.append(line(34, 64, 62, 64, os_, sw=4))     # casca
    p.append(line(30, 40, 30, 48, OUTLINE))       # galhinho
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 41 snow-plow
def snow_plow():
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    d = "M 12 84 L 40 84 L 32 110 L 8 110 Z"       # lâmina
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(rect_fill(36, 56, 44, 26, 6, o))  # carroceria
    p.append(rect(36, 56, 44, 26, 6, "none"))
    p.append(rect(80, 42, 32, 40, 8, b))       # cabine
    p.append(rect_fill(86, 48, 20, 16, 4, bl))
    p.append(rect(86, 48, 20, 16, 4, "none", sw=4))
    p.append(light_line(42, 62, 58, 62, ol, sw=5))
    p.append(circ_fill(52, 92, 11, OUTLINE))      # rodas
    p.append(circ_fill(52, 92, 5, NEUTRAL_LIGHT))
    p.append(circ_fill(94, 92, 11, OUTLINE))
    p.append(circ_fill(94, 92, 5, NEUTRAL_LIGHT))
    p.append(line(14, 116, 50, 116, WHITE, sw=4))  # neve empurrada
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 42 salt-truck
def salt_truck():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(path_fill("M 24 50 Q 44 28 66 50 Z", WHITE))   # monte de sal
    p.append(path("M 24 50 Q 44 28 66 50 Z", "none", sw=4))
    d = "M 16 50 L 72 50 L 66 78 L 16 78 Z"       # caçamba
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(path(d, "none"))
    p.append(rect_fill(78, 40, 32, 38, 8, g))  # cabine
    p.append(rect(78, 40, 32, 38, 8, "none"))
    p.append(rect_fill(84, 46, 20, 14, 4, "#A6F0CC"))
    p.append(rect(84, 46, 20, 14, 4, "none", sw=4))
    p.append(rect_fill(10, 78, 10, 14, 3, OUTLINE))  # espalhador
    p.append(circ_fill(40, 88, 11, OUTLINE))
    p.append(circ_fill(40, 88, 5, NEUTRAL_LIGHT))
    p.append(circ_fill(92, 88, 11, OUTLINE))
    p.append(circ_fill(92, 88, 5, NEUTRAL_LIGHT))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 43 ice-scraper
def ice_scraper():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect(52, 14, 24, 56, 8, b))       # cabo
    p.append(line(58, 26, 70, 26, bl, sw=4))
    p.append(line(58, 38, 70, 38, bl, sw=4))
    d = "M 34 70 L 94 70 L 106 104 L 22 104 Z"    # lâmina
    p.append(path_fill(d, NEUTRAL_MID))
    p.append(rect_fill(22, 94, 84, 10, 4, NEUTRAL_DARK))
    p.append(light_line(42, 78, 60, 78, WHITE, sw=5))
    p.append(path(d, "none"))
    p.append(line(34, 104, 40, 114, OUTLINE))     # dentes
    p.append(line(52, 104, 58, 114, OUTLINE))
    p.append(line(70, 104, 76, 114, OUTLINE))
    p.append(line(88, 104, 94, 114, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 44 tire-chains
def tire_chains():
    p = []
    p.append(circ_fill(64, 64, 44, OUTLINE))
    p.append(circ_fill(64, 64, 30, WHITE))
    p.append(circ(64, 64, 30, "none"))
    p.append(circ_fill(64, 64, 10, NEUTRAL_MID))
    p.append(circ(64, 64, 10, "none", sw=4))
    p.append(line(34, 34, 94, 94, NEUTRAL_DARK, sw=6))   # correntes em X
    p.append(line(94, 34, 34, 94, NEUTRAL_DARK, sw=6))
    for cx, cy in ((48, 48), (80, 48), (48, 80), (80, 80)):
        p.append(circ_fill(cx, cy, 5, WHITE))
        p.append(circ(cx, cy, 5, "none", sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 45 winter-tires
def winter_tires():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(circ_fill(64, 64, 44, NEUTRAL_DARK))
    p.append(circ_fill(64, 64, 28, NEUTRAL_LIGHT))
    p.append(circ(64, 64, 28, "none"))
    p.append(circ(64, 64, 44, "none"))
    for ang in range(0, 360, 45):              # sulcos do pneu
        import math as _m
        a = _m.radians(ang)
        x1, y1 = 64 + 38 * _m.cos(a), 64 + 38 * _m.sin(a)
        x2, y2 = 64 + 44 * _m.cos(a), 64 + 44 * _m.sin(a)
        p.append(line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), OUTLINE, sw=4))
    p.append(line(64, 46, 64, 82, c, sw=4))   # floco de neve
    p.append(line(48, 55, 80, 73, c, sw=4))
    p.append(line(80, 55, 48, 73, c, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 46 ice-rink
def ice_rink():
    c, cs, cl = FAM["ciano"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect(12, 26, 104, 20, 8, NEUTRAL_MID))   # tabelas
    p.append(line(12, 104, 116, 104, OUTLINE, sw=6))
    p.append(f'<ellipse cx="64" cy="76" rx="52" ry="30" fill="{cl}" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(path("M 30 70 Q 50 62 70 70", "none", sw=4, stroke=c))  # marcas de patins
    p.append(path("M 40 86 Q 64 78 88 86", "none", sw=4, stroke=c))
    p.append(line(20, 26, 20, 12, OUTLINE))           # bandeirinhas
    p.append(polygon("20,12 34,16 20,20", v, sw=4))
    p.append(line(108, 26, 108, 12, OUTLINE))
    p.append(polygon("108,12 94,16 108,20", v, sw=4))
    p.append(spark(24, 60, 7))
    return "".join(p)

# ================================================================ 47 zamboni
def zamboni():
    v, vs, vl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(16, 54, 96, 34, 10, v))     # corpo
    p.append(rect(16, 54, 96, 34, 10, "none"))
    p.append(rect_fill(16, 78, 96, 10, 5, vs))
    p.append(polygon("76,54 84,28 108,28 108,54", cl, sw=4))  # cabine
    p.append(line(84, 28, 108, 28, OUTLINE, sw=6))
    p.append(rect_fill(10, 88, 22, 12, 4, OUTLINE))   # escova traseira
    p.append(circ_fill(38, 94, 10, OUTLINE))          # rodas
    p.append(circ_fill(38, 94, 4, NEUTRAL_LIGHT))
    p.append(circ_fill(92, 94, 10, OUTLINE))
    p.append(circ_fill(92, 94, 4, NEUTRAL_LIGHT))
    p.append(light_line(24, 62, 44, 62, vl, sw=6))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 48 speed-skater
def speed_skater():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(head(42, 38, 12, cap=g))
    p.append(limb(44, 50, 76, 58, g))             # tronco bem inclinado
    p.append(limb(70, 56, 98, 68, g, w=10))       # braço p/ trás
    p.append(limb(76, 58, 58, 96, g))             # pernas
    p.append(limb(76, 58, 94, 92, g))
    p.append(line(50, 104, 74, 104, NEUTRAL_MID, sw=5))   # lâminas longas
    p.append(line(86, 100, 110, 100, NEUTRAL_MID, sw=5))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ================================================================ 49 biathlon
def biathlon():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(100, 26, 12, WHITE))       # alvo
    p.append(circ(100, 26, 12, "none", sw=4))
    p.append(circ_fill(100, 26, 6, v))
    p.append(head(52, 36, cap=WHITE))
    p.append(limb(52, 50, 60, 78, b))             # tronco
    p.append(limb(60, 78, 46, 100, b))            # pernas
    p.append(limb(60, 78, 76, 100, b))
    p.append(double_line(38, 60, 86, 34, OUTLINE, w=6, ow=16))  # rifle nas costas
    p.append(double_line(16, 106, 112, 106, v, w=8, ow=18))  # esquis
    p.append(spark(18, 18, 7))
    return "".join(p)

# ================================================================ 50 archery
def archery():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(double_path("M 86 14 Q 42 64 86 114", o, w=10, ow=20))  # arco
    p.append(line(86, 14, 86, 114, OUTLINE, sw=4))                     # corda
    p.append(line(22, 64, 96, 64, NEUTRAL_DARK, sw=6))                 # flecha
    p.append(polygon("96,64 82,57 82,71", OUTLINE, sw=4))              # ponta
    p.append(line(22, 64, 34, 57, OUTLINE, sw=4))                     # penas
    p.append(line(22, 64, 34, 71, OUTLINE, sw=4))
    p.append(spark(110, 18, 7))
    return "".join(p)

WINTER = [
    ("skier", skier), ("snow-skier", snow_skier), ("ice-skater", ice_skater),
    ("figure-skater", figure_skater), ("hockey-player", hockey_player),
    ("hockey-stick", hockey_stick), ("puck", puck), ("bobsled", bobsled),
    ("luge", luge), ("skeleton-sled", skeleton_sled),
    ("curling-stone", curling_stone), ("curling-broom", curling_broom),
    ("ski-jump", ski_jump), ("snowmobile", snowmobile),
    ("snowshoe", snowshoe), ("ice-climbing", ice_climbing),
    ("avalanche", avalanche), ("snow-cave", snow_cave), ("igloo", igloo),
    ("ice-fishing", ice_fishing), ("parka", parka), ("snow-pants", snow_pants),
    ("ski-goggles", ski_goggles), ("ski-helmet", ski_helmet),
    ("ski-boots", ski_boots), ("snowboard-boots", snowboard_boots),
    ("bindings", bindings), ("ski-lift", ski_lift), ("gondola", gondola),
    ("chairlift", chairlift), ("ski-pole", ski_pole), ("ski-mask", ski_mask),
    ("balaclava", balaclava), ("hand-warmer", hand_warmer),
    ("cocoa-mug", cocoa_mug), ("hot-chocolate", hot_chocolate),
    ("marshmallow", marshmallow), ("hearth", hearth), ("firewood", firewood),
    ("log", log), ("snow-plow", snow_plow), ("salt-truck", salt_truck),
    ("ice-scraper", ice_scraper), ("tire-chains", tire_chains),
    ("winter-tires", winter_tires), ("ice-rink", ice_rink),
    ("zamboni", zamboni), ("speed-skater", speed_skater),
    ("biathlon", biathlon), ("archery", archery),
]

if __name__ == "__main__":
    n = 0
    for name, fn in WINTER:
        if save(name, fn()):
            n += 1
    print(f"{n}/{len(WINTER)} novos gravados")
