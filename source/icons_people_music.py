#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de PESSOAS, PROFISSÕES e MÚSICA (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Pessoas: mesma pessoa padrão (cabeça círculo + ombros), variando só
chapéu/ferramenta/cor.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

WHITE_FAM = (WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
JUDGE_FAM = (NEUTRAL_DARK, "#1B2433", NEUTRAL_MID)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def person(fam, hair="short", hair_c="#8A97B1", skin=NEUTRAL_LIGHT):
    """Pessoa padrão: ombros em cúpula + cabeça círculo + rosto.
    fam = tupla (base, sombra, luz) da camisa. hair: short/long/curly/none."""
    shirt, shirt_s, shirt_l = fam
    p = []
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", shirt))   # ombros
    p.append(rect_fill(30, 100, 68, 12, 6, shirt_s))               # sombra ombros
    p.append(light_line(34, 82, 50, 82, shirt_l, sw=6))            # luz ombros
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))       # contorno ombros
    p.append(circ_fill(64, 46, 23, skin))                          # cabeça
    p.append(shadow_cap_circle(64, 46, 23, 54, NEUTRAL_DARK))      # sombra cabeça
    p.append(light_line(48, 32, 58, 26, WHITE, sw=6))               # luz cabeça
    p.append(circ(64, 46, 23, "none"))                             # contorno cabeça
    if hair == "short":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
    elif hair == "long":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
        p.append(rect(38, 44, 10, 46, 5, hair_c, sw=4))
        p.append(rect(80, 44, 10, 46, 5, hair_c, sw=4))
    elif hair == "curly":
        p.append(circ(64, 22, 6, hair_c, sw=4))
    p.append(circ_fill(56, 44, 3, OUTLINE))                        # olhos
    p.append(circ_fill(72, 44, 3, OUTLINE))
    p.append(path("M 57 55 Q 64 61 71 55", "none", sw=4, stroke=OUTLINE))  # sorriso
    return p

def small_star(cx, cy, r, fill):
    d, _ = star5_path(cx, cy, r, max(4, r // 2))
    return path(d, fill, sw=4)

# ---------------------------------------------------------------- baby
def baby():
    p = person(FAM["amarelo"], hair="curly", hair_c="#8A97B1")
    p.append(circ(64, 64, 7, FAM["ciano"][0]))          # chupeta
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- boy
def boy():
    p = person(FAM["verde"], hair="none")
    p.append(path_fill("M 42 46 A 22 22 0 0 1 86 46 Z", FAM["verde"][0]))  # boné
    p.append(path("M 42 46 A 22 22 0 0 1 86 46 Z", "none", sw=4))
    p.append(rect_fill(36, 44, 56, 9, 4, FAM["verde"][1]))                # aba
    p.append(rect(36, 44, 56, 9, 4, "none", sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- girl
def girl():
    p = person(FAM["rosa"], hair="long", hair_c="#1B2433")
    p.append(polygon("86,26 98,18 98,34", FAM["rosa"][0], sw=4))   # laço
    p.append(polygon("86,26 74,18 74,34", FAM["rosa"][0], sw=4))
    p.append(circ_fill(86, 26, 4, FAM["rosa"][1]))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- man
def man():
    p = person(FAM["azul"], hair="short", hair_c="#1B2433")
    p.append(path_fill("M 50 56 Q 64 78 78 56 Q 64 66 50 56 Z", "#1B2433"))  # barba
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- woman
def woman():
    p = person(FAM["rosa"], hair="long", hair_c="#1B2433")
    p.append(circ_fill(43, 60, 3, FAM["amarelo"][0]))   # brincos
    p.append(circ_fill(85, 60, 3, FAM["amarelo"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- family
def family():
    p = []
    # adulto esquerda (azul)
    p.append(path_fill("M 12 108 A 28 28 0 0 1 68 108 Z", FAM["azul"][0]))
    p.append(path("M 12 108 A 28 28 0 0 1 68 108 Z", "none"))
    p.append(circ_fill(40, 44, 17, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(40, 44, 17, 52, NEUTRAL_DARK))
    p.append(circ(40, 44, 17, "none"))
    p.append(path("M 26 44 A 17 17 0 0 1 54 44 Q 40 37 26 44 Z", "#8A97B1", sw=4))
    p.append(circ_fill(34, 42, 3, OUTLINE))
    p.append(circ_fill(46, 42, 3, OUTLINE))
    # adulto direita (rosa)
    p.append(path_fill("M 60 108 A 28 28 0 0 1 116 108 Z", FAM["rosa"][0]))
    p.append(path("M 60 108 A 28 28 0 0 1 116 108 Z", "none"))
    p.append(circ_fill(88, 44, 17, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(88, 44, 17, 52, NEUTRAL_DARK))
    p.append(circ(88, 44, 17, "none"))
    p.append(path("M 74 44 A 17 17 0 0 1 102 44 Q 88 37 74 44 Z", "#1B2433", sw=4))
    p.append(rect(74, 44, 8, 30, 4, "#1B2433", sw=4))
    p.append(rect(94, 44, 8, 30, 4, "#1B2433", sw=4))
    p.append(circ_fill(82, 42, 3, OUTLINE))
    p.append(circ_fill(94, 42, 3, OUTLINE))
    # criança na frente (verde)
    p.append(path_fill("M 42 112 A 22 22 0 0 1 86 112 Z", FAM["verde"][0]))
    p.append(path("M 42 112 A 22 22 0 0 1 86 112 Z", "none"))
    p.append(circ_fill(64, 76, 14, NEUTRAL_LIGHT))
    p.append(shadow_cap_circle(64, 76, 14, 82, NEUTRAL_DARK))
    p.append(circ(64, 76, 14, "none"))
    p.append(circ(64, 62, 4, "#8A97B1", sw=4))
    p.append(circ_fill(59, 74, 3, OUTLINE))
    p.append(circ_fill(69, 74, 3, OUTLINE))
    p.append(path("M 60 81 Q 64 85 68 81", "none", sw=4, stroke=OUTLINE))
    p.append(spark(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- doctor
def doctor():
    p = person(WHITE_FAM, hair="short", hair_c="#8A97B1")
    p.append(double_path("M 50 84 A 14 14 0 0 0 78 84", FAM["ciano"][0], w=6, ow=12))  # estetoscópio
    p.append(circ(64, 102, 6, FAM["ciano"][0]))
    p.append(circ(64, 24, 7, NEUTRAL_MID))                      # espelho na testa
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- nurse
def nurse():
    p = person(WHITE_FAM, hair="long", hair_c="#1B2433")
    p.append(path_fill("M 46 34 L 82 34 L 78 20 L 50 20 Z", WHITE))   # touca
    p.append(path("M 46 34 L 82 34 L 78 20 L 50 20 Z", "none", sw=4))
    p.append(line(64, 23, 64, 31, FAM["vermelho"][0], sw=5))          # cruz
    p.append(line(60, 27, 68, 27, FAM["vermelho"][0], sw=5))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- teacher
def teacher():
    p = person(FAM["azul"], hair="short", hair_c="#8A97B1")
    p.append(circ(56, 44, 8, "none", sw=4))                    # óculos
    p.append(circ(72, 44, 8, "none", sw=4))
    p.append(rect_fill(38, 94, 52, 20, 6, FAM["amarelo"][0]))   # livro
    p.append(rect(38, 94, 52, 20, 6, "none"))
    p.append(line(64, 94, 64, 114, OUTLINE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- chef
def chef():
    p = person(WHITE_FAM, hair="none")
    p.append(circ(48, 26, 10, WHITE, sw=4))                    # chapéu de chef
    p.append(circ(64, 20, 12, WHITE, sw=4))
    p.append(circ(80, 26, 10, WHITE, sw=4))
    p.append(rect_fill(44, 30, 40, 12, 6, WHITE))
    p.append(rect(44, 30, 40, 12, 6, "none", sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- police
def police():
    p = person(FAM["azul"], hair="none")
    p.append(path_fill("M 42 46 A 22 22 0 0 1 86 46 Z", FAM["azul"][0]))  # quepe
    p.append(path("M 42 46 A 22 22 0 0 1 86 46 Z", "none", sw=4))
    p.append(rect_fill(36, 44, 56, 9, 4, FAM["azul"][1]))                # aba
    p.append(rect(36, 44, 56, 9, 4, "none", sw=4))
    p.append(small_star(64, 98, 9, FAM["amarelo"][0]))                   # distintivo
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- firefighter
def firefighter():
    p = person(FAM["vermelho"], hair="none")
    p.append(path_fill("M 40 46 A 24 24 0 0 1 88 46 Z", FAM["vermelho"][0]))  # capacete
    p.append(path("M 40 46 A 24 24 0 0 1 88 46 Z", "none", sw=4))
    p.append(rect_fill(32, 44, 64, 10, 5, FAM["vermelho"][1]))               # aba
    p.append(rect(32, 44, 64, 10, 5, "none", sw=4))
    p.append(small_star(64, 98, 9, FAM["amarelo"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- farmer
def farmer():
    p = person(FAM["verde"], hair="short", hair_c="#8A97B1")
    p.append(path_fill("M 48 32 A 16 16 0 0 1 80 32 Z", FAM["amarelo"][0]))  # chapéu de palha
    p.append(path("M 48 32 A 16 16 0 0 1 80 32 Z", "none", sw=4))
    p.append(ell(64, 32, 36, 11, FAM["amarelo"][0], sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- pilot
def pilot():
    p = person(FAM["azul"], hair="none")
    p.append(path_fill("M 42 46 A 22 22 0 0 1 86 46 Z", FAM["azul"][0]))  # quepe
    p.append(path("M 42 46 A 22 22 0 0 1 86 46 Z", "none", sw=4))
    p.append(rect_fill(36, 44, 56, 9, 4, FAM["azul"][1]))
    p.append(rect(36, 44, 56, 9, 4, "none", sw=4))
    p.append(polygon("52,34 58,28 58,38", FAM["amarelo"][0], sw=4))     # asas
    p.append(polygon("76,34 70,28 70,38", FAM["amarelo"][0], sw=4))
    p.append(rect_fill(28, 88, 16, 7, 3, FAM["amarelo"][0]))            # ombreiras
    p.append(rect_fill(84, 88, 16, 7, 3, FAM["amarelo"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- artist
def artist():
    p = person(FAM["roxo"], hair="short", hair_c="#1B2433")
    p.append(ell(64, 28, 28, 10, FAM["rosa"][0], sw=4))                 # boina
    p.append(line(64, 18, 64, 12, OUTLINE, sw=4))
    p.append(circ(98, 96, 13, NEUTRAL_LIGHT))                          # paleta
    p.append(circ_fill(94, 92, 3, FAM["vermelho"][0]))
    p.append(circ_fill(102, 92, 3, FAM["azul"][0]))
    p.append(circ_fill(98, 101, 3, FAM["verde"][0]))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- singer
def singer():
    p = person(FAM["rosa"], hair="long", hair_c="#1B2433")
    p.append(circ(90, 58, 10, NEUTRAL_DARK))                           # microfone
    p.append(double_line(90, 68, 98, 96, NEUTRAL_DARK, w=6, ow=12))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- scientist
def scientist():
    p = person(WHITE_FAM, hair="short", hair_c="#8A97B1")
    p.append(circ(56, 44, 9, "none", sw=4))                            # óculos de proteção
    p.append(circ(72, 44, 9, "none", sw=4))
    p.append(polygon("92,86 104,86 108,104 88,104", FAM["ciano"][0], sw=4))  # frasco
    p.append(line(96, 78, 100, 86, OUTLINE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- engineer
def engineer():
    p = person(FAM["azul"], hair="none")
    p.append(path_fill("M 40 46 A 24 24 0 0 1 88 46 Z", FAM["amarelo"][0]))  # capacete
    p.append(path("M 40 46 A 24 24 0 0 1 88 46 Z", "none", sw=4))
    p.append(rect_fill(32, 44, 64, 10, 5, FAM["amarelo"][1]))
    p.append(rect(32, 44, 64, 10, 5, "none", sw=4))
    p.append(line(64, 24, 64, 44, OUTLINE, sw=4))                      # crista
    p.append(rect_fill(84, 96, 24, 14, 7, WHITE))                      # rolo de planta
    p.append(rect(84, 96, 24, 14, 7, "none", sw=4))
    p.append(line(92, 96, 92, 110, OUTLINE, sw=4))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- construction-worker
def construction_worker():
    p = person(FAM["laranja"], hair="none")
    p.append(path_fill("M 40 46 A 24 24 0 0 1 88 46 Z", FAM["amarelo"][0]))  # capacete
    p.append(path("M 40 46 A 24 24 0 0 1 88 46 Z", "none", sw=4))
    p.append(rect_fill(32, 44, 64, 10, 5, FAM["amarelo"][1]))
    p.append(rect(32, 44, 64, 10, 5, "none", sw=4))
    p.append(rect_fill(86, 74, 18, 10, 3, NEUTRAL_DARK))               # martelo
    p.append(rect(86, 74, 18, 10, 3, "none", sw=4))
    p.append(double_line(95, 84, 104, 106, NEUTRAL_DARK, w=6, ow=12))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- judge
def judge():
    p = person(JUDGE_FAM, hair="none")
    p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", WHITE, sw=4))  # peruca
    p.append(circ(42, 52, 10, WHITE, sw=4))
    p.append(circ(86, 52, 10, WHITE, sw=4))
    p.append(rect_fill(80, 76, 20, 12, 4, FAM["laranja"][0]))          # malhete
    p.append(rect(80, 76, 20, 12, 4, "none", sw=4))
    p.append(double_line(88, 88, 104, 108, FAM["laranja"][0], w=6, ow=12))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- king
def king():
    p = []
    p.append(path_fill("M 26 78 L 102 78 L 112 112 L 16 112 Z", FAM["vermelho"][0]))  # capa
    p.append(path("M 26 78 L 102 78 L 112 112 L 16 112 Z", "none"))
    p += person(FAM["roxo"], hair="none")
    p.append(polygon("44,34 44,14 54,24 64,10 74,24 84,14 84,34", FAM["amarelo"][0], sw=4))  # coroa
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- queen
def queen():
    p = person(FAM["rosa"], hair="long", hair_c="#1B2433")
    p.append(polygon("48,32 48,18 56,26 64,14 72,26 80,18 80,32", FAM["amarelo"][0], sw=4))  # coroa
    p.append(path("M 50 92 Q 64 100 78 92", "none", sw=4, stroke=FAM["amarelo"][0]))        # colar
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- superhero
def superhero():
    p = []
    p.append(path_fill("M 24 76 L 104 76 L 114 112 L 14 112 Z", FAM["vermelho"][0]))  # capa
    p.append(path("M 24 76 L 104 76 L 114 112 L 14 112 Z", "none"))
    p += person(FAM["azul"], hair="short", hair_c="#1B2433")
    p.append(rect(42, 38, 44, 12, 6, FAM["vermelho"][0], sw=4))        # máscara
    p.append(circ_fill(56, 44, 3, WHITE))                             # olhos na máscara
    p.append(circ_fill(72, 44, 3, WHITE))
    p.append(small_star(64, 98, 10, FAM["amarelo"][0]))                # emblema
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- pirate
def pirate():
    p = person(FAM["vermelho"], hair="none")
    p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", FAM["vermelho"][0], sw=4))  # bandana
    p.append(polygon("88,38 98,32 98,44", FAM["vermelho"][0], sw=4))                       # nó
    p.append(line(50, 38, 76, 48, OUTLINE, sw=4))                      # tapa-olho
    p.append(circ_fill(72, 46, 6, OUTLINE))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- wizard
def wizard():
    p = person(FAM["roxo"], hair="none")
    p.append(polygon("64,8 40,46 88,46", FAM["roxo"][0]))               # chapéu pontudo
    p.append(ell(64, 46, 34, 9, FAM["roxo"][1], sw=4))                 # aba
    p.append(path_fill("M 52 60 L 76 60 L 64 92 Z", WHITE))             # barba
    p.append(path("M 52 60 L 76 60 L 64 92 Z", "none", sw=4))
    p.append(double_line(88, 80, 108, 108, FAM["laranja"][0], w=6, ow=12))  # varinha
    p.append(spark(86, 74, 7))
    return "".join(p)

# ---------------------------------------------------------------- guitar
def guitar():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(58, 14, 12, 36, 5, o))                          # braço
    p.append(rect(58, 14, 12, 36, 5, "none"))
    p.append(rect_fill(54, 8, 20, 10, 4, o_s))                        # mão
    p.append(rect(54, 8, 20, 10, 4, "none", sw=4))
    p.append(circ_fill(64, 58, 18, o))                                # corpo superior
    p.append(circ(64, 58, 18, "none"))
    p.append(circ_fill(64, 88, 28, o))                                # corpo inferior
    p.append(shadow_cap_circle(64, 88, 28, 102, o_s))
    p.append(light_line(44, 72, 56, 64, o_l, sw=7))
    p.append(circ(64, 88, 28, "none"))
    p.append(circ(64, 86, 12, "none", sw=4, stroke=FAM["amarelo"][0]))  # boca
    p.append(circ_fill(64, 86, 9, OUTLINE))
    p.append(line(60, 18, 60, 96, OUTLINE, sw=4))                     # cordas
    p.append(line(64, 18, 64, 96, OUTLINE, sw=4))
    p.append(line(68, 18, 68, 96, OUTLINE, sw=4))
    p.append(rect_fill(48, 98, 32, 8, 4, o_s))                        # cavalete
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- piano
def piano():
    p = []
    p.append(rect_fill(18, 26, 92, 14, 7, NEUTRAL_MID))               # tampa
    p.append(rect(18, 26, 92, 14, 7, "none"))
    p.append(light_line(26, 33, 42, 33, WHITE, sw=6))
    p.append(rect_fill(18, 40, 92, 64, 8, NEUTRAL_DARK))             # corpo
    p.append(rect_fill(18, 88, 92, 16, 8, "#1B2433"))                 # sombra
    p.append(rect(18, 40, 92, 64, 8, "none"))
    p.append(rect_fill(26, 72, 76, 20, 4, WHITE))                    # teclas
    p.append(rect(26, 72, 76, 20, 4, "none", sw=4))
    for x in (38, 50, 62, 74, 86):
        p.append(line(x, 72, x, 84, OUTLINE, sw=4))
    p.append(rect_fill(24, 104, 10, 10, 3, NEUTRAL_DARK))            # pés
    p.append(rect_fill(94, 104, 10, 10, 3, NEUTRAL_DARK))
    p.append(spark(110, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- drum
def drum():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(double_line(34, 18, 58, 44, FAM["laranja"][0], w=7, ow=13))  # baquetas
    p.append(double_line(94, 18, 70, 44, FAM["laranja"][0], w=7, ow=13))
    p.append(circ_fill(34, 18, 4, FAM["laranja"][0]))
    p.append(circ_fill(94, 18, 4, FAM["laranja"][0]))
    p.append(path_fill("M 24 46 L 104 46 L 104 88 A 10 10 0 0 1 94 98 L 34 98 A 10 10 0 0 1 24 88 Z", v))
    p.append(rect_fill(24, 84, 80, 14, 7, v_s))
    p.append(light_line(32, 56, 48, 56, v_l, sw=6))
    p.append(path("M 24 46 L 104 46 L 104 88 A 10 10 0 0 1 94 98 L 34 98 A 10 10 0 0 1 24 88 Z", "none"))
    p.append(polyline("24,66 36,74 48,66 60,74 72,66 84,74 96,66", OUTLINE, 4))
    p.append(ell_fill(64, 46, 40, 13, WHITE))                        # pele
    p.append(ell(64, 46, 40, 13, "none"))
    p.append(spark(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- violin
def violin():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(60, 12, 8, 30, 4, o_s))                       # braço
    p.append(rect(60, 12, 8, 30, 4, "none", sw=4))
    p.append(circ_fill(64, 12, 6, o_s))                              # voluta
    p.append(circ_fill(64, 50, 16, o))                               # corpo superior
    p.append(circ(64, 50, 16, "none"))
    p.append(circ_fill(64, 86, 24, o))                               # corpo inferior
    p.append(shadow_cap_circle(64, 86, 24, 100, o_s))
    p.append(light_line(48, 40, 58, 34, o_l, sw=6))
    p.append(circ(64, 86, 24, "none"))
    p.append(line(61, 16, 61, 92, OUTLINE, sw=4))                    # cordas
    p.append(line(64, 16, 64, 92, OUTLINE, sw=4))
    p.append(line(67, 16, 67, 92, OUTLINE, sw=4))
    p.append(line(52, 84, 76, 84, OUTLINE, sw=4))                    # cavalete
    p.append(path("M 50 78 Q 54 84 50 90", "none", sw=4, stroke=OUTLINE))  # efes
    p.append(path("M 78 78 Q 74 84 78 90", "none", sw=4, stroke=OUTLINE))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- trumpet
def trumpet():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 24 64 L 92 64", a, w=10, ow=20))          # tubo
    p.append(polygon("92,50 114,38 114,90 92,78", a))                 # campânula com borda
    p.append(line(114, 38, 114, 90, OUTLINE, sw=6))
    for x in (48, 62, 76):
        p.append(rect_fill(x, 38, 10, 20, 3, a_s))                   # pistões
        p.append(rect(x, 38, 10, 20, 3, "none", sw=4))
    p.append(rect_fill(10, 60, 12, 8, 3, a_s))                       # bocal
    p.append(spark(108, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- saxophone
def saxophone():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 82 14 V 58 A 26 26 0 0 1 56 84", a, w=14, ow=24))  # corpo curvo
    p.append(polygon("38,76 74,76 84,104 28,104", a))                 # campânula larga
    p.append(rect_fill(76, 10, 12, 10, 4, NEUTRAL_DARK))             # boquilha
    p.append(circ_fill(74, 40, 4, OUTLINE))                          # chaves
    p.append(circ_fill(70, 56, 4, OUTLINE))
    p.append(circ_fill(64, 70, 4, OUTLINE))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- flute
def flute():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(double_path("M 16 64 L 106 64", c, w=10, ow=20))
    for x in (36, 52, 68, 84):
        p.append(circ_fill(x, 64, 3, OUTLINE))                       # furos
    p.append(circ_fill(24, 64, 4, OUTLINE))                          # embocadura
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- harp
def harp():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 32 104 L 32 20 L 100 104 Z", a))             # armação
    p.append(path_fill("M 32 88 L 100 104 L 32 104 Z", a_s))
    p.append(light_line(38, 30, 48, 44, a_l, sw=6))
    p.append(path("M 32 104 L 32 20 L 100 104 Z", "none"))
    for x, y0 in ((44, 38), (56, 52), (68, 66), (80, 80)):
        p.append(line(x, y0, x, 100, OUTLINE, sw=4))                 # cordas
    p.append(rect_fill(24, 100, 84, 10, 5, a_s))                     # base
    p.append(rect(24, 100, 84, 10, 5, "none", sw=4))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- accordion
def accordion():
    v, v_s, v_l = FAM["vermelho"]
    ro, ro_s, ro_l = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 44, 28, 52, 8, v))                        # caixa esquerda
    p.append(rect_fill(16, 80, 28, 16, 8, v_s))
    p.append(light_line(22, 52, 32, 52, v_l, sw=6))
    p.append(rect(16, 44, 28, 52, 8, "none"))
    p.append(rect_fill(84, 44, 28, 52, 8, ro))                      # caixa direita
    p.append(rect_fill(84, 80, 28, 16, 8, ro_s))
    p.append(light_line(90, 52, 100, 52, ro_l, sw=6))
    p.append(rect(84, 44, 28, 52, 8, "none"))
    p.append(polyline("44,48 64,58 44,68 64,78 44,88 64,96", OUTLINE, 4))  # fole
    for y in (56, 72, 88):
        p.append(circ_fill(26, y, 3, WHITE))                         # botões graves
    for y in (54, 66, 78):
        p.append(rect_fill(94, y, 8, 10, 2, WHITE))                  # teclas
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- music-note
def music_note():
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(rect_fill(40, 20, 56, 12, 6, b))                        # barra
    p.append(rect(40, 20, 56, 12, 6, "none"))
    p.append(light_line(46, 24, 58, 24, b_l, sw=5))
    p.append(rect_fill(40, 32, 8, 58, 3, b))                         # hastes
    p.append(rect(40, 32, 8, 58, 3, "none", sw=4))
    p.append(rect_fill(88, 32, 8, 58, 3, b))
    p.append(rect(88, 32, 8, 58, 3, "none", sw=4))
    p.append(ell_fill(44, 96, 13, 9, b))                             # cabeças
    p.append(ell(44, 96, 13, 9, "none"))
    p.append(ell_fill(92, 96, 13, 9, b))
    p.append(ell(92, 96, 13, 9, "none"))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- headphones-music
def headphones_music():
    c, c_s, c_l = FAM["ciano"]
    p = []
    p.append(double_path("M 28 86 A 36 36 0 0 1 100 86", c, w=12, ow=22))  # arco
    p.append(rect_fill(18, 80, 20, 30, 8, c))                        # conchas
    p.append(rect_fill(18, 96, 20, 14, 7, c_s))
    p.append(rect(18, 80, 20, 30, 8, "none"))
    p.append(rect_fill(90, 80, 20, 30, 8, c))
    p.append(rect_fill(90, 96, 20, 14, 7, c_s))
    p.append(rect(90, 80, 20, 30, 8, "none"))
    p.append(ell_fill(58, 60, 8, 6, FAM["azul"][0]))                 # notinha
    p.append(ell(58, 60, 8, 6, "none", sw=4))
    p.append(line(66, 42, 66, 58, OUTLINE, sw=4))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- microphone-stand
def microphone_stand():
    p = []
    p.append(circ_fill(64, 34, 19, NEUTRAL_DARK))                    # cabeça do microfone
    p.append(line(48, 28, 80, 28, NEUTRAL_MID, sw=4))                # grade
    p.append(line(46, 36, 82, 36, NEUTRAL_MID, sw=4))
    p.append(line(48, 44, 80, 44, NEUTRAL_MID, sw=4))
    p.append(circ(64, 34, 19, "none"))
    p.append(path_fill("M 54 50 L 74 50 L 70 66 L 58 66 Z", NEUTRAL_DARK))  # corpo
    p.append(path("M 54 50 L 74 50 L 70 66 L 58 66 Z", "none", sw=4))
    p.append(line(64, 66, 64, 106, OUTLINE, sw=6))                   # haste
    p.append(line(64, 104, 50, 114, OUTLINE, sw=6))                  # tripé
    p.append(line(64, 104, 78, 114, OUTLINE, sw=6))
    p.append(line(44, 108, 84, 108, OUTLINE, sw=6))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- speaker-box
def speaker_box():
    p = []
    p.append(rect_fill(28, 14, 72, 100, 10, NEUTRAL_DARK))           # caixa
    p.append(rect_fill(28, 96, 72, 18, 10, "#1B2433"))               # sombra
    p.append(light_line(36, 22, 52, 22, NEUTRAL_MID, sw=6))
    p.append(rect(28, 14, 72, 100, 10, "none"))
    p.append(circ(64, 84, 20, NEUTRAL_MID))                          # woofer
    p.append(circ_fill(64, 84, 8, NEUTRAL_DARK))
    p.append(circ(64, 38, 11, NEUTRAL_MID))                          # tweeter
    p.append(circ_fill(64, 38, 4, NEUTRAL_DARK))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- record
def record():
    p = []
    p.append(circ_fill(64, 64, 50, NEUTRAL_DARK))                    # vinil
    p.append(circ(64, 64, 40, "none", sw=4, stroke=NEUTRAL_MID))    # sulcos
    p.append(circ(64, 64, 30, "none", sw=4, stroke=NEUTRAL_MID))
    p.append(light_line(32, 36, 46, 28, NEUTRAL_MID, sw=7))
    p.append(circ(64, 64, 50, "none"))
    p.append(circ(64, 64, 18, FAM["vermelho"][0]))                   # rótulo
    p.append(circ_fill(64, 64, 5, WHITE))                            # furo central
    p.append(spark(110, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- cassette
def cassette():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(rect_fill(16, 42, 96, 48, 10, o))
    p.append(rect_fill(16, 76, 96, 14, 8, o_s))
    p.append(light_line(24, 50, 40, 50, o_l, sw=6))
    p.append(rect(16, 42, 96, 48, 10, "none"))
    p.append(rect_fill(40, 54, 48, 22, 6, WHITE))                    # janela
    p.append(rect(40, 54, 48, 22, 6, "none", sw=4))
    p.append(circ_fill(52, 65, 6, OUTLINE))                          # carretéis
    p.append(circ_fill(76, 65, 6, OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- radio
def radio():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(double_line(96, 46, 114, 18, NEUTRAL_DARK, w=6, ow=12))  # antena
    p.append(rect_fill(16, 46, 96, 54, 10, v))
    p.append(rect_fill(16, 86, 96, 14, 8, v_s))
    p.append(light_line(24, 54, 40, 54, v_l, sw=6))
    p.append(rect(16, 46, 96, 54, 10, "none"))
    p.append(circ(44, 74, 16, NEUTRAL_DARK))                         # alto-falante
    p.append(circ_fill(44, 74, 7, NEUTRAL_MID))
    p.append(rect_fill(72, 58, 28, 16, 4, WHITE))                    # mostrador
    p.append(rect(72, 58, 28, 16, 4, "none", sw=4))
    p.append(line(86, 58, 86, 74, OUTLINE, sw=4))
    p.append(circ_fill(76, 88, 4, OUTLINE))                          # botões
    p.append(circ_fill(92, 88, 4, OUTLINE))
    p.append(spark(16, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- concert
def concert():
    p = []
    p.append(polygon("14,12 30,12 56,96 46,96", "#FFE59A", sw=4))     # holofotes
    p.append(polygon("98,12 114,12 82,96 72,96", "#FFE59A", sw=4))
    p.append(circ_fill(64, 52, 12, NEUTRAL_DARK))                    # microfone no palco
    p.append(line(52, 46, 76, 46, NEUTRAL_MID, sw=4))
    p.append(circ(64, 52, 12, "none"))
    p.append(line(64, 64, 64, 96, OUTLINE, sw=6))                    # pedestal
    p.append(rect_fill(12, 96, 104, 16, 8, NEUTRAL_DARK))            # palco
    p.append(rect(12, 96, 104, 16, 8, "none"))
    p.append(spark(64, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- dance
def dance():
    ro, ro_s, ro_l = FAM["roxo"]
    p = []
    p.append(circ_fill(64, 32, 16, NEUTRAL_LIGHT))                   # cabeça
    p.append(light_line(54, 22, 62, 18, WHITE, sw=5))
    p.append(circ(64, 32, 16, "none"))
    p.append(circ_fill(58, 30, 3, OUTLINE))                          # rosto
    p.append(circ_fill(70, 30, 3, OUTLINE))
    p.append(path("M 58 38 Q 64 43 70 38", "none", sw=4, stroke=OUTLINE))
    p.append(double_line(64, 48, 62, 80, ro, w=12, ow=22))          # corpo
    p.append(double_line(62, 54, 42, 36, ro, w=9, ow=18))           # braço esquerdo p/ cima
    p.append(double_line(62, 54, 88, 44, ro, w=9, ow=18))           # braço direito p/ o lado
    p.append(double_line(62, 80, 44, 108, ro, w=10, ow=20))         # perna esquerda
    p.append(double_line(62, 80, 76, 94, ro, w=10, ow=20))          # perna direita dobrada
    p.append(double_line(76, 94, 72, 110, ro, w=10, ow=20))
    p.append(spark(108, 20, 8))
    return "".join(p)

# ---------------------------------------------------------------- ballet
def ballet():
    ro, ro_s, ro_l = FAM["rosa"]
    p = []
    p.append(circ_fill(64, 30, 15, NEUTRAL_LIGHT))                   # cabeça
    p.append(circ_fill(64, 14, 6, "#8A97B1"))                        # coque
    p.append(circ(64, 30, 15, "none"))
    p.append(circ_fill(58, 28, 3, OUTLINE))
    p.append(circ_fill(70, 28, 3, OUTLINE))
    p.append(double_path("M 64 52 Q 44 40 36 24", ro, w=8, ow=16))   # braços
    p.append(double_path("M 64 52 Q 84 40 92 24", ro, w=8, ow=16))
    p.append(double_line(64, 45, 64, 72, ro, w=11, ow=21))          # corpo
    p.append(path_fill("M 40 72 L 88 72 L 106 92 L 22 92 Z", ro))     # tutu
    p.append(path("M 40 72 L 88 72 L 106 92 L 22 92 Z", "none"))
    p.append(double_line(58, 92, 52, 112, NEUTRAL_LIGHT, w=8, ow=16))  # pernas
    p.append(double_line(70, 92, 78, 112, NEUTRAL_LIGHT, w=8, ow=16))
    p.append(circ_fill(52, 112, 4, ro))
    p.append(circ_fill(78, 112, 4, ro))
    p.append(spark(110, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- theater-masks
def theater_masks():
    a, a_s, a_l = FAM["amarelo"]
    b, b_s, b_l = FAM["azul"]
    p = []
    p.append(ell_fill(46, 66, 24, 30, a))                            # máscara feliz
    p.append(ell(46, 66, 24, 30, "none"))
    p.append(path("M 34 60 Q 40 54 46 60", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 48 60 Q 54 54 60 60", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 36 76 Q 46 86 56 76", "none", sw=4, stroke=OUTLINE))
    p.append(ell_fill(86, 66, 24, 30, b))                            # máscara triste
    p.append(ell(86, 66, 24, 30, "none"))
    p.append(circ_fill(78, 60, 3, OUTLINE))
    p.append(circ_fill(94, 60, 3, OUTLINE))
    p.append(path("M 78 84 Q 86 76 94 84", "none", sw=4, stroke=OUTLINE))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- film
def film():
    p = []
    p.append(rect_fill(20, 26, 88, 76, 8, NEUTRAL_DARK))             # tira de filme
    p.append(rect(20, 26, 88, 76, 8, "none"))
    for x in (26, 46, 66, 86):
        p.append(rect_fill(x, 32, 8, 10, 2, WHITE))                  # furos
        p.append(rect_fill(x, 86, 8, 10, 2, WHITE))
    p.append(polygon("52,48 52,80 80,64", WHITE, sw=4))              # play
    p.append(spark(110, 16, 6))
    return "".join(p)

# ---------------------------------------------------------------- popcorn-cinema
def popcorn_cinema():
    v, v_s, v_l = FAM["vermelho"]
    p = []
    p.append(circ(44, 48, 11, "#FFE59A", sw=4))                      # pipocas
    p.append(circ(64, 42, 13, "#FFE59A", sw=4))
    p.append(circ(84, 48, 11, "#FFE59A", sw=4))
    p.append(path_fill("M 32 56 L 96 56 L 88 108 L 40 108 Z", v))     # balde
    p.append(path_fill("M 48 56 L 52 56 L 50 108 L 44 108 Z", WHITE))
    p.append(path_fill("M 76 56 L 80 56 L 84 108 L 78 108 Z", WHITE))
    p.append(path_fill("M 40 96 L 88 96 L 86 108 L 42 108 Z", v_s))
    p.append(light_line(38, 64, 48, 64, v_l, sw=6))
    p.append(path("M 32 56 L 96 56 L 88 108 L 40 108 Z", "none"))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- ticket-show
def ticket_show():
    ro, ro_s, ro_l = FAM["roxo"]
    d_ticket = (
        "M 26 44 H 102 A 12 12 0 0 1 114 56 "
        "A 10 10 0 0 0 114 76 "
        "A 12 12 0 0 1 102 88 H 26 "
        "A 12 12 0 0 1 14 76 "
        "A 10 10 0 0 0 14 56 "
        "A 12 12 0 0 1 26 44 Z"
    )
    p = []
    p.append(path_fill(d_ticket, ro))
    p.append(rect_fill(22, 74, 58, 10, 5, ro_s))
    p.append(light_line(24, 52, 42, 52, ro_l, sw=7))
    p.append(path(d_ticket, "none"))
    p.append(line(86, 50, 86, 82, WHITE, sw=4, dash="1 9"))
    d, _ = star5_path(52, 66, 16, 7)
    p.append(path(d, FAM["amarelo"][0], sw=4))
    p.append(spark(16, 24, 8))
    return "".join(p)

# ---------------------------------------------------------------- magic-wand
def magic_wand():
    o, o_s, o_l = FAM["laranja"]
    p = []
    p.append(double_line(28, 102, 92, 38, o, w=10, ow=20))          # varinha
    p.append(spark(98, 30, 12))                                      # estrela na ponta
    p.append(spark(72, 64, 6))
    p.append(spark(52, 84, 5))
    return "".join(p)

# ---------------------------------------------------------------- party
def party():
    ro, ro_s, ro_l = FAM["rosa"]
    p = []
    p.append(polygon("64,14 40,84 88,84", ro))                       # chapéu de festa
    p.append(line(54, 44, 74, 44, OUTLINE, sw=4))
    p.append(line(48, 64, 80, 64, OUTLINE, sw=4))
    p.append(polygon("64,14 40,84 88,84", "none", sw=4))
    p.append(circ_fill(64, 14, 8, FAM["amarelo"][0]))                # pompom
    p.append(rect_fill(40, 84, 48, 10, 5, ro_s))                     # aba
    p.append(rect(40, 84, 48, 10, 5, "none", sw=4))
    p.append(circ_fill(24, 40, 4, FAM["azul"][0]))                   # confetes
    p.append(circ_fill(104, 44, 4, FAM["verde"][0]))
    p.append(circ_fill(100, 84, 4, FAM["vermelho"][0]))
    p.append(circ_fill(28, 88, 4, FAM["amarelo"][0]))
    p.append(spark(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- balloon
def balloon():
    ro, ro_s, ro_l = FAM["rosa"]
    p = []
    p.append(ell_fill(64, 52, 34, 40, ro))
    p.append(ell_fill(64, 76, 18, 10, ro_s))                         # sombra
    p.append(light_line(44, 32, 54, 26, ro_l, sw=6))
    p.append(ell(64, 52, 34, 40, "none"))
    p.append(polygon("58,92 70,92 64,100", ro_s, sw=4))              # nó
    p.append(path("M 64 100 Q 76 108 64 116", "none", sw=4, stroke=OUTLINE))  # barbante
    p.append(spark(108, 20, 8))
    return "".join(p)

ICONS = [
    ("baby", baby), ("boy", boy), ("girl", girl), ("man", man), ("woman", woman),
    ("family", family), ("doctor", doctor), ("nurse", nurse), ("teacher", teacher),
    ("chef", chef), ("police", police), ("firefighter", firefighter), ("farmer", farmer),
    ("pilot", pilot), ("artist", artist), ("singer", singer), ("scientist", scientist),
    ("engineer", engineer), ("construction-worker", construction_worker),
    ("judge", judge), ("king", king), ("queen", queen), ("superhero", superhero),
    ("pirate", pirate), ("wizard", wizard),
    ("guitar", guitar), ("piano", piano), ("drum", drum), ("violin", violin),
    ("trumpet", trumpet), ("saxophone", saxophone), ("flute", flute), ("harp", harp),
    ("accordion", accordion), ("music-note", music_note),
    ("headphones-music", headphones_music), ("microphone-stand", microphone_stand),
    ("speaker-box", speaker_box), ("record", record), ("cassette", cassette),
    ("radio", radio), ("concert", concert), ("dance", dance), ("ballet", ballet),
    ("theater-masks", theater_masks), ("film", film), ("popcorn-cinema", popcorn_cinema),
    ("ticket-show", ticket_show), ("magic-wand", magic_wand), ("party", party),
    ("balloon", balloon),
]

if __name__ == "__main__":
    # a lista da tarefa traz 51 nomes (25 pessoas/profissões + 26 música)
    assert len(ICONS) == 51, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
