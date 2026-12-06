#!/usr/bin/env python3
"""ICONOTECA — 50 icones-fonte de PROFISSOES RESTANTES (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada funcao retorna o inner SVG; save() grava source/svg/<nome>.svg.
Pessoas: mesma pessoa padrao (cabeca circulo + ombros), variando so
chapeu/ferramenta/cor — cada profissao com um traco distintivo claro.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

WHITE_FAM = (WHITE, NEUTRAL_MID, NEUTRAL_LIGHT)
DARK_FAM = (NEUTRAL_DARK, "#1B2433", NEUTRAL_MID)
GREY_FAM = (NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("PULAR (ja existe):", name)
        return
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
    """Pessoa padrao: ombros em cupula + cabeca circulo + rosto.
    fam = tupla (base, sombra, luz) da camisa."""
    shirt, shirt_s, shirt_l = fam
    p = []
    p.append(path_fill("M 22 112 A 42 42 0 0 1 106 112 Z", shirt))
    p.append(rect_fill(30, 100, 68, 12, 6, shirt_s))
    p.append(light_line(34, 82, 50, 82, shirt_l, sw=6))
    p.append(path("M 22 112 A 42 42 0 0 1 106 112 Z", "none"))
    p.append(circ_fill(64, 46, 23, skin))
    p.append(shadow_cap_circle(64, 46, 23, 54, NEUTRAL_DARK))
    p.append(light_line(48, 32, 58, 26, WHITE, sw=6))
    p.append(circ(64, 46, 23, "none"))
    if hair == "short":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
    elif hair == "long":
        p.append(path("M 41 46 A 23 23 0 0 1 87 46 Q 64 36 41 46 Z", hair_c, sw=4))
        p.append(rect(38, 44, 10, 46, 5, hair_c, sw=4))
        p.append(rect(80, 44, 10, 46, 5, hair_c, sw=4))
    elif hair == "curly":
        p.append(circ(64, 22, 6, hair_c, sw=4))
    p.append(circ_fill(56, 44, 3, OUTLINE))
    p.append(circ_fill(72, 44, 3, OUTLINE))
    p.append(path("M 57 55 Q 64 61 71 55", "none", sw=4, stroke=OUTLINE))
    return p

def small_star(cx, cy, r, fill):
    d, _ = star5_path(cx, cy, r, max(4, r // 2))
    return path(d, fill, sw=4)

def fedora(fill, band):
    """Chapeu fedora sobre a cabeca: cupula + aba."""
    return [path_fill("M 42 32 A 22 22 0 0 1 86 32 Z", fill),
            path("M 42 32 A 22 22 0 0 1 86 32 Z", "none", sw=4),
            rect_fill(34, 30, 60, 8, 4, band),
            rect(34, 30, 60, 8, 4, "none", sw=4)]

def glasses(r=7):
    return [circ(56, 44, r, "none", sw=4),
            circ(72, 44, r, "none", sw=4),
            line(63, 44, 65, 44, OUTLINE, sw=4),
            line(49, 42, 40, 38, OUTLINE, sw=4),
            line(79, 42, 88, 38, OUTLINE, sw=4)]

# ---------------------------------------------------------------- astronomer
def astronomer():
    p = person(FAM["roxo"], hair="short")
    # telescopio diagonal a direita
    p.append(polygon("88,78 112,48 118,54 94,86", NEUTRAL_DARK))
    p.append(circ_fill(115, 51, 5, FAM["ciano"][2]))
    p.append(circ(115, 51, 5, "none", sw=4))
    p.append(line(88, 86, 96, 104, NEUTRAL_DARK, sw=5))
    p.append(line(94, 84, 84, 104, NEUTRAL_DARK, sw=5))
    p.append(small_star(106, 24, 7, FAM["amarelo"][0]))
    p.append(spark(18, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- geologist
def geologist():
    p = person(FAM["laranja"], hair="short")
    # rocha a esquerda
    p.append(polygon("14,112 20,94 36,88 48,100 44,112", NEUTRAL_MID))
    p.append(line(24, 102, 34, 98, OUTLINE, sw=4))
    # martelo a direita
    p.append(line(100, 66, 112, 98, NEUTRAL_DARK, sw=6))
    p.append(rect(94, 56, 18, 11, 3, NEUTRAL_DARK, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- archaeologist
def archaeologist():
    p = person(FAM["amarelo"], hair="none")
    p.extend(fedora(FAM["laranja"][0], FAM["laranja"][1]))
    # pincel a direita
    p.append(line(102, 76, 114, 96, NEUTRAL_DARK, sw=5))
    p.append(rect(108, 92, 12, 9, 3, FAM["amarelo"][0], sw=4))
    # osso a esquerda
    p.append(line(20, 100, 38, 100, WHITE, sw=7))
    p.append(circ_fill(20, 96, 4, WHITE))
    p.append(circ_fill(20, 104, 4, WHITE))
    p.append(circ_fill(38, 96, 4, WHITE))
    p.append(circ_fill(38, 104, 4, WHITE))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- historian
def historian():
    p = person(FAM["azul"], hair="short")
    # pergaminho enrolado no peito
    p.append(rect_fill(34, 88, 60, 20, 6, WHITE))
    p.append(rect(34, 88, 60, 20, 6, "none", sw=4))
    p.append(circ_fill(34, 98, 9, NEUTRAL_MID))
    p.append(circ(34, 98, 9, "none", sw=4))
    p.append(circ_fill(94, 98, 9, NEUTRAL_MID))
    p.append(circ(94, 98, 9, "none", sw=4))
    p.append(line(48, 94, 80, 94, OUTLINE, sw=4))
    p.append(line(48, 102, 72, 102, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- librarian
def librarian():
    p = person(FAM["verde"], hair="long")
    p.extend(glasses())
    # livro no peito
    p.append(rect(42, 88, 44, 20, 4, FAM["azul"][0], sw=4))
    p.append(line(64, 88, 64, 108, OUTLINE, sw=4))
    p.append(line(48, 94, 60, 94, OUTLINE, sw=4))
    p.append(line(48, 101, 60, 101, OUTLINE, sw=4))
    p.append(line(68, 94, 80, 94, OUTLINE, sw=4))
    p.append(line(68, 101, 80, 101, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- archivist
def archivist():
    p = person(FAM["ciano"], hair="short")
    p.extend(glasses())
    # caixa de arquivo no peito
    p.append(rect(38, 88, 52, 22, 4, NEUTRAL_MID, sw=4))
    p.append(rect_fill(54, 94, 20, 10, 2, WHITE))
    p.append(line(58, 99, 70, 99, OUTLINE, sw=4))
    p.append(line(46, 88, 46, 80, OUTLINE, sw=4))
    p.append(line(82, 88, 82, 80, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- curator
def curator():
    p = person(FAM["roxo"], hair="long")
    # quadro com arte segurado a direita
    p.append(rect(84, 62, 34, 30, 4, WHITE, sw=4))
    p.append(rect_fill(90, 68, 22, 18, 2, FAM["amarelo"][0]))
    p.append(circ_fill(96, 74, 4, FAM["laranja"][0]))
    p.append(polyline("90,86 98,78 104,84 108,80 112,86", OUTLINE, 4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- photographer
def photographer():
    p = person(FAM["azul"], hair="short")
    # camera no peito
    p.append(rect(38, 86, 52, 24, 6, NEUTRAL_DARK, sw=4))
    p.append(circ(64, 98, 9, FAM["ciano"][0], sw=4))
    p.append(circ_fill(64, 98, 4, FAM["ciano"][2]))
    p.append(circ_fill(82, 92, 3, WHITE))
    p.append(rect_fill(52, 80, 14, 7, 3, NEUTRAL_DARK))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- videographer
def videographer():
    p = person(FAM["vermelho"], hair="short")
    # filmadora no peito
    p.append(rect(34, 88, 48, 22, 6, NEUTRAL_DARK, sw=4))
    p.append(circ(86, 99, 8, FAM["ciano"][0], sw=4))
    p.append(circ_fill(86, 99, 3, FAM["ciano"][2]))
    p.append(rect_fill(28, 92, 8, 12, 2, NEUTRAL_MID))
    p.append(rect(28, 92, 8, 12, 2, "none", sw=4))
    p.append(line(44, 88, 44, 80, OUTLINE, sw=4))
    p.append(line(44, 80, 62, 80, OUTLINE, sw=4))
    p.append(circ_fill(52, 99, 3, FAM["vermelho"][2]))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- designer
def designer():
    p = person(FAM["rosa"], hair="short")
    # paleta de cores a direita
    p.append(circ_fill(100, 92, 15, WHITE))
    p.append(circ(100, 92, 15, "none", sw=4))
    p.append(circ_fill(94, 84, 4, FAM["vermelho"][0]))
    p.append(circ_fill(106, 84, 4, FAM["amarelo"][0]))
    p.append(circ_fill(108, 96, 4, FAM["azul"][0]))
    p.append(circ_fill(94, 98, 4, FAM["verde"][0]))
    p.append(circ_fill(100, 96, 4, NEUTRAL_DARK))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- architect
def architect():
    p = person(FAM["ciano"], hair="short")
    # esquadro triangular a direita
    p.append(polygon("84,62 118,100 84,100", FAM["amarelo"][0]))
    p.append(polygon("92,92 104,92 92,78", "none", sw=4))
    # lapis a esquerda (vertical, maior)
    p.append(polygon("16,78 26,78 28,100 14,100", FAM["laranja"][0], sw=4))
    p.append(polygon("14,100 28,100 21,110", NEUTRAL_DARK, sw=4))
    p.append(rect_fill(16, 72, 10, 6, 2, FAM["rosa"][0]))
    p.append(rect(16, 72, 10, 6, 2, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- carpenter
def carpenter():
    p = person(FAM["laranja"], hair="short")
    # serrote a direita
    p.append(polygon("86,82 118,90 118,102 86,102", NEUTRAL_MID))
    p.append(line(92, 102, 96, 96, OUTLINE, sw=4))
    p.append(line(100, 102, 104, 96, OUTLINE, sw=4))
    p.append(line(108, 102, 112, 96, OUTLINE, sw=4))
    p.append(rect(78, 84, 10, 16, 3, FAM["laranja"][1], sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- electrician
def electrician():
    p = person(FAM["amarelo"], hair="short")
    # raio a direita
    p.append(polygon("102,58 88,86 98,86 92,108 112,78 101,78", FAM["amarelo"][0]))
    # plugue a esquerda
    p.append(rect(16, 88, 14, 18, 4, NEUTRAL_DARK, sw=4))
    p.append(line(20, 88, 20, 80, OUTLINE, sw=4))
    p.append(line(26, 88, 26, 80, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- plumber
def plumber():
    p = person(FAM["azul"], hair="short")
    # chave de boca (anel) a direita
    p.append(circ(100, 62, 9, "none", sw=5))
    p.append(line(104, 70, 114, 100, NEUTRAL_DARK, sw=7))
    # cano a esquerda
    p.append(rect(16, 82, 14, 28, 4, FAM["ciano"][0], sw=4))
    p.append(rect_fill(14, 78, 18, 8, 3, FAM["ciano"][1]))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- mechanic
def mechanic():
    p = person(FAM["azul"], hair="short")
    # engrenagem a direita
    d, _ = star5_path(104, 86, 16, 11)
    p.append(path(d, NEUTRAL_MID, sw=4))
    p.append(circ_fill(104, 86, 6, NEUTRAL_DARK))
    p.append(circ(104, 86, 6, "none", sw=4))
    # chave de boca a esquerda
    p.append(line(18, 84, 34, 104, NEUTRAL_DARK, sw=6))
    p.append(path("M 14 82 A 7 7 0 1 1 26 76", "none", sw=5, stroke=OUTLINE))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- blacksmith
def blacksmith():
    p = person(FAM["vermelho"], hair="short")
    # martelo a direita
    p.append(line(100, 62, 110, 98, NEUTRAL_DARK, sw=6))
    p.append(rect(90, 54, 20, 11, 3, NEUTRAL_DARK, sw=4))
    # bigorna a esquerda
    p.append(path_fill("M 12 98 H 42 V 104 H 34 V 112 H 20 V 104 H 12 Z", NEUTRAL_DARK))
    p.append(path("M 12 98 H 42 V 104 H 34 V 112 H 20 V 104 H 12 Z", "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- jeweler
def jeweler():
    p = person(FAM["roxo"], hair="long")
    # diamante no peito
    p.append(polygon("64,82 80,94 64,112 48,94", FAM["ciano"][0]))
    p.append(line(48, 94, 80, 94, OUTLINE, sw=4))
    p.append(line(64, 82, 64, 112, OUTLINE, sw=4))
    # lupa a direita
    p.append(circ(102, 68, 10, "none", sw=5))
    p.append(line(109, 76, 118, 88, NEUTRAL_DARK, sw=6))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- tailor
def tailor():
    p = person(FAM["rosa"], hair="short")
    # tesoura a direita
    p.append(circ(100, 66, 5, "none", sw=4))
    p.append(circ(112, 66, 5, "none", sw=4))
    p.append(line(102, 70, 108, 96, OUTLINE, sw=4))
    p.append(line(110, 70, 104, 96, OUTLINE, sw=4))
    # carretel de linha a esquerda
    p.append(rect(16, 90, 16, 18, 3, FAM["rosa"][0], sw=4))
    p.append(line(16, 95, 32, 95, OUTLINE, sw=4))
    p.append(line(16, 103, 32, 103, OUTLINE, sw=4))
    p.append(path("M 24 90 Q 30 78 40 80", "none", sw=4, stroke=FAM["rosa"][1]))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- barber
def barber():
    p = person(FAM["azul"], hair="short")
    # tesoura a direita
    p.append(circ(100, 66, 5, "none", sw=4))
    p.append(circ(112, 66, 5, "none", sw=4))
    p.append(line(102, 70, 108, 96, OUTLINE, sw=4))
    p.append(line(110, 70, 104, 96, OUTLINE, sw=4))
    # pente a esquerda
    p.append(rect(14, 78, 10, 26, 3, NEUTRAL_DARK, sw=4))
    p.append(line(24, 84, 34, 84, OUTLINE, sw=4))
    p.append(line(24, 92, 34, 92, OUTLINE, sw=4))
    p.append(line(24, 100, 34, 100, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- hairdresser
def hairdresser():
    p = person(FAM["rosa"], hair="long")
    # secador a direita
    p.append(path_fill("M 90 76 H 116 V 92 H 104 V 106 H 96 V 92 Z", FAM["roxo"][0]))
    p.append(path("M 90 76 H 116 V 92 H 104 V 106 H 96 V 92 Z", "none", sw=4))
    p.append(line(90, 84, 84, 84, OUTLINE, sw=4))
    p.append(circ_fill(110, 84, 3, WHITE))
    # escova a esquerda
    p.append(rect(18, 78, 8, 18, 4, FAM["laranja"][0], sw=4))
    p.append(line(22, 96, 22, 108, NEUTRAL_DARK, sw=5))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- makeup_artist
def makeup_artist():
    p = person(FAM["rosa"], hair="long")
    # batom a direita
    p.append(rect(98, 96, 16, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(100, 76, 12, 20, 3, FAM["vermelho"][1], sw=4))
    p.append(polygon("100,76 112,76 109,64 103,64", FAM["vermelho"][0], sw=4))
    # pincel de po a esquerda
    p.append(line(22, 96, 26, 78, NEUTRAL_DARK, sw=5))
    p.append(circ_fill(27, 72, 8, FAM["rosa"][2]))
    p.append(circ(27, 72, 8, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- nail_technician
def nail_technician():
    p = person(FAM["rosa"], hair="long")
    # vidro de esmalte a direita
    p.append(rect(96, 84, 18, 22, 5, FAM["vermelho"][0], sw=4))
    p.append(rect(101, 72, 8, 12, 2, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(100, 92, 10, 6, 2, WHITE))
    # pincel de unha a esquerda
    p.append(line(20, 100, 28, 82, NEUTRAL_DARK, sw=5))
    p.append(polygon("28,82 32,82 30,70 26,72", FAM["vermelho"][0], sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- masseuse
def masseuse():
    p = person(FAM["verde"], hair="long")
    # frasco de oleo a direita
    p.append(rect(96, 84, 16, 22, 5, FAM["verde"][0], sw=4))
    p.append(rect(101, 74, 6, 10, 2, NEUTRAL_DARK, sw=4))
    p.append(path("M 104 92 Q 108 98 104 102 Q 100 98 104 92 Z", FAM["verde"][2], sw=4))
    # folha a esquerda
    p.append(path_fill("M 14 106 Q 24 90 40 98 Q 30 112 14 106 Z", FAM["verde"][0]))
    p.append(path("M 14 106 Q 24 90 40 98 Q 30 112 14 106 Z", "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- physiotherapist
def physiotherapist():
    p = person(FAM["verde"], hair="short")
    # haltere a direita
    p.append(rect(96, 78, 6, 20, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(110, 78, 6, 20, 3, NEUTRAL_DARK, sw=4))
    p.append(line(99, 88, 113, 88, NEUTRAL_DARK, sw=5))
    # bola de exercicio a esquerda
    p.append(circ_fill(24, 100, 12, FAM["ciano"][0]))
    p.append(circ(24, 100, 12, "none", sw=4))
    p.append(path("M 14 96 Q 24 90 34 96", "none", sw=4, stroke=FAM["ciano"][2]))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- pharmacist
def pharmacist():
    p = person(FAM["verde"], hair="short")
    # frasco de remedio a direita
    p.append(rect(92, 78, 24, 28, 5, WHITE, sw=4))
    p.append(rect(96, 70, 16, 8, 2, FAM["laranja"][0], sw=4))
    p.append(line(104, 88, 104, 98, FAM["verde"][1], sw=4))
    p.append(line(99, 93, 109, 93, FAM["verde"][1], sw=4))
    # capsula a esquerda
    p.append(ell(24, 96, 12, 7, FAM["amarelo"][0], sw=4))
    p.append(line(24, 89, 24, 103, OUTLINE, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- dentist
def dentist():
    p = person(FAM["azul"], hair="short")
    # dente a direita
    p.append(path_fill("M 92 64 A 10 10 0 0 1 112 64 L 112 78 Q 112 92 106 92 Q 104 92 104 84 Q 104 78 102 78 Q 100 78 100 84 Q 100 92 98 92 Q 92 92 92 78 Z", WHITE))
    p.append(path("M 92 64 A 10 10 0 0 1 112 64 L 112 78 Q 112 92 106 92 Q 104 92 104 84 Q 104 78 102 78 Q 100 78 100 84 Q 100 92 98 92 Q 92 92 92 78 Z", "none", sw=4))
    # espelho odontologico a esquerda
    p.append(circ_fill(24, 82, 8, FAM["ciano"][2]))
    p.append(circ(24, 82, 8, "none", sw=4))
    p.append(line(28, 89, 36, 104, NEUTRAL_DARK, sw=5))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- optometrist
def optometrist():
    p = person(FAM["ciano"], hair="short")
    # oculos grandes
    p.append(circ(55, 44, 10, WHITE, sw=4))
    p.append(circ(73, 44, 10, WHITE, sw=4))
    p.append(line(65, 44, 63, 44, OUTLINE, sw=4))
    p.append(line(45, 42, 38, 38, OUTLINE, sw=4))
    p.append(line(83, 42, 90, 38, OUTLINE, sw=4))
    # tabela de visao a direita
    p.append(rect(94, 80, 22, 26, 4, WHITE, sw=4))
    p.append(line(99, 86, 111, 86, OUTLINE, sw=4))
    p.append(line(100, 92, 109, 92, OUTLINE, sw=4))
    p.append(line(101, 98, 107, 98, OUTLINE, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- veterinarian
def veterinarian():
    p = person(FAM["verde"], hair="short")
    # estetoscopio no peito
    p.append(path("M 42 84 Q 42 104 56 104 Q 72 104 72 88", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(72, 88, 5, NEUTRAL_DARK))
    p.append(circ(72, 88, 5, "none", sw=4))
    # pata a direita
    p.append(ell_fill(106, 92, 8, 6, FAM["verde"][1]))
    p.append(circ_fill(97, 82, 4, FAM["verde"][1]))
    p.append(circ_fill(105, 79, 4, FAM["verde"][1]))
    p.append(circ_fill(113, 82, 4, FAM["verde"][1]))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- zoologist
def zoologist():
    p = person(FAM["laranja"], hair="short")
    # binoculo no peito
    p.append(circ(54, 96, 9, NEUTRAL_DARK, sw=4))
    p.append(circ(74, 96, 9, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(60, 92, 8, 7, 2, NEUTRAL_DARK))
    p.append(line(54, 88, 46, 76, OUTLINE, sw=4))
    p.append(line(74, 88, 82, 76, OUTLINE, sw=4))
    # pata pequena a direita
    p.append(ell_fill(110, 82, 7, 5, FAM["laranja"][1]))
    p.append(circ_fill(103, 74, 3, FAM["laranja"][1]))
    p.append(circ_fill(110, 72, 3, FAM["laranja"][1]))
    p.append(circ_fill(117, 74, 3, FAM["laranja"][1]))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- botanist
def botanist():
    p = person(FAM["verde"], hair="short")
    # planta a direita
    p.append(line(104, 112, 104, 84, FAM["verde"][1], sw=5))
    p.append(ell_fill(95, 94, 9, 5, FAM["verde"][0]))
    p.append(ell_fill(112, 94, 8, 5, FAM["verde"][0]))
    p.append(circ_fill(104, 78, 6, FAM["rosa"][0]))
    p.append(circ(104, 78, 6, "none", sw=4))
    # lupa a esquerda
    p.append(circ(24, 84, 10, "none", sw=5))
    p.append(line(31, 91, 40, 102, NEUTRAL_DARK, sw=6))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- marine_biologist
def marine_biologist():
    p = person(FAM["ciano"], hair="short")
    # peixe a direita
    p.append(path_fill("M 88 92 Q 100 80 114 92 Q 100 104 88 92 Z", FAM["laranja"][0]))
    p.append(path("M 88 92 Q 100 80 114 92 Q 100 104 88 92 Z", "none", sw=4))
    p.append(polygon("88,92 78,84 78,100", FAM["laranja"][1], sw=4))
    p.append(circ_fill(106, 90, 2, OUTLINE))
    # ondas a esquerda
    p.append(path("M 12 92 Q 20 86 28 92 Q 36 98 44 92", "none", sw=4, stroke=FAM["azul"][0]))
    p.append(path("M 12 104 Q 20 98 28 104 Q 36 110 44 104", "none", sw=4, stroke=FAM["azul"][0]))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- meteorologist
def meteorologist():
    p = person(FAM["azul"], hair="short")
    # nuvem com chuva a direita
    p.append(circ_fill(96, 80, 8, WHITE))
    p.append(circ_fill(106, 74, 9, WHITE))
    p.append(circ_fill(112, 82, 7, WHITE))
    p.append(circ(96, 80, 8, "none", sw=4))
    p.append(circ(106, 74, 9, "none", sw=4))
    p.append(circ(112, 82, 7, "none", sw=4))
    p.append(line(98, 94, 98, 102, FAM["azul"][0], sw=4))
    p.append(line(106, 96, 106, 104, FAM["azul"][0], sw=4))
    p.append(line(114, 94, 114, 102, FAM["azul"][0], sw=4))
    # sol pequeno a esquerda
    p.append(circ_fill(22, 84, 7, FAM["amarelo"][0]))
    p.append(circ(22, 84, 7, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- co_pilot
def co_pilot():
    p = person(FAM["azul"], hair="none")
    # quepe de piloto
    p.append(path_fill("M 42 34 A 22 22 0 0 1 86 34 Z", NEUTRAL_DARK))
    p.append(path("M 42 34 A 22 22 0 0 1 86 34 Z", "none", sw=4))
    p.append(rect_fill(38, 32, 52, 7, 3, NEUTRAL_DARK))
    p.append(rect(38, 32, 52, 7, 3, "none", sw=4))
    p.append(circ_fill(64, 27, 4, FAM["amarelo"][0]))
    # fone de ouvido
    p.append(path("M 42 46 A 22 22 0 0 1 86 46", "none", sw=4, stroke=OUTLINE))
    p.append(rect(38, 44, 8, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(82, 44, 8, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- flight_attendant
def flight_attendant():
    p = person(FAM["vermelho"], hair="long")
    # lenco no pescoco
    p.append(rect_fill(50, 76, 28, 10, 5, FAM["vermelho"][1]))
    p.append(rect(50, 76, 28, 10, 5, "none", sw=4))
    p.append(circ_fill(64, 90, 5, FAM["vermelho"][1]))
    p.append(circ(64, 90, 5, "none", sw=4))
    # chapeuzinho
    p.append(path_fill("M 46 30 A 18 18 0 0 1 82 30 Z", FAM["vermelho"][1]))
    p.append(path("M 46 30 A 18 18 0 0 1 82 30 Z", "none", sw=4))
    # bandeja a direita
    p.append(rect(92, 88, 26, 6, 3, NEUTRAL_MID, sw=4))
    p.append(circ_fill(102, 82, 5, WHITE))
    p.append(circ(102, 82, 5, "none", sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- captain
def captain():
    p = person(FAM["azul"], hair="none")
    # quepe de capitao branco
    p.append(path_fill("M 40 32 A 24 24 0 0 1 88 32 Z", WHITE))
    p.append(path("M 40 32 A 24 24 0 0 1 88 32 Z", "none", sw=4))
    p.append(rect_fill(40, 30, 48, 7, 3, NEUTRAL_DARK))
    p.append(rect(40, 30, 48, 7, 3, "none", sw=4))
    p.append(rect_fill(34, 36, 60, 7, 3, NEUTRAL_DARK))
    p.append(rect(34, 36, 60, 7, 3, "none", sw=4))
    # ancora a direita
    p.append(circ(106, 72, 5, "none", sw=4))
    p.append(line(106, 77, 106, 100, OUTLINE, sw=4))
    p.append(line(98, 84, 114, 84, OUTLINE, sw=4))
    p.append(path("M 98 98 Q 100 108 106 104 Q 112 108 114 98", "none", sw=4, stroke=OUTLINE))
    p.append(spark(18, 20, 7))
    return "".join(p)
# ---------------------------------------------------------------- florist
def florist():
    p = person(FAM["rosa"], hair="long")
    # buque a direita
    p.append(circ_fill(98, 78, 6, FAM["rosa"][0]))
    p.append(circ(98, 78, 6, "none", sw=4))
    p.append(circ_fill(110, 74, 6, FAM["vermelho"][0]))
    p.append(circ(110, 74, 6, "none", sw=4))
    p.append(circ_fill(104, 88, 6, FAM["amarelo"][0]))
    p.append(circ(104, 88, 6, "none", sw=4))
    p.append(line(98, 84, 104, 102, FAM["verde"][1], sw=4))
    p.append(line(110, 80, 104, 102, FAM["verde"][1], sw=4))
    p.append(polygon("94,96 114,96 108,112 100,112", FAM["verde"][0], sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- baker
def baker():
    p = person(FAM["amarelo"], hair="none")
    # chapeu de cozinheiro
    p.append(circ_fill(50, 26, 9, WHITE))
    p.append(circ(50, 26, 9, "none", sw=4))
    p.append(circ_fill(64, 20, 11, WHITE))
    p.append(circ(64, 20, 11, "none", sw=4))
    p.append(circ_fill(78, 26, 9, WHITE))
    p.append(circ(78, 26, 9, "none", sw=4))
    p.append(rect_fill(44, 30, 40, 8, 4, WHITE))
    p.append(rect(44, 30, 40, 8, 4, "none", sw=4))
    # rolo de massa a direita
    p.append(rect(94, 86, 22, 9, 4, FAM["laranja"][2], sw=4))
    p.append(line(88, 90, 94, 90, NEUTRAL_DARK, sw=4))
    p.append(line(116, 90, 120, 90, NEUTRAL_DARK, sw=4))
    # pao a esquerda
    p.append(ell_fill(24, 100, 12, 8, FAM["laranja"][0]))
    p.append(ell(24, 100, 12, 8, "none", sw=4))
    p.append(line(18, 98, 24, 96, OUTLINE, sw=4))
    p.append(line(24, 100, 30, 98, OUTLINE, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- fisherman
def fisherman():
    p = person(FAM["verde"], hair="none")
    # chapeu de pescador
    p.append(path_fill("M 42 32 A 22 22 0 0 1 86 32 Z", FAM["laranja"][0]))
    p.append(path("M 42 32 A 22 22 0 0 1 86 32 Z", "none", sw=4))
    p.append(rect_fill(34, 30, 60, 8, 4, FAM["laranja"][1]))
    p.append(rect(34, 30, 60, 8, 4, "none", sw=4))
    # vara de pescar a direita
    p.append(line(92, 84, 120, 20, NEUTRAL_DARK, sw=5))
    p.append(line(120, 20, 120, 32, OUTLINE, sw=4))
    p.append(path_fill("M 112 40 Q 118 34 120 40 Q 116 46 112 40 Z", FAM["ciano"][0]))
    # peixe a esquerda
    p.append(path_fill("M 14 98 Q 24 90 34 98 Q 24 106 14 98 Z", FAM["ciano"][0]))
    p.append(polygon("14,98 8,92 8,104", FAM["ciano"][1], sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- hunter
def hunter():
    p = person(FAM["laranja"], hair="none")
    # chapeu de cacador verde
    p.append(path_fill("M 42 32 A 22 22 0 0 1 86 32 Z", FAM["verde"][0]))
    p.append(path("M 42 32 A 22 22 0 0 1 86 32 Z", "none", sw=4))
    p.append(rect_fill(34, 30, 60, 8, 4, FAM["verde"][1]))
    p.append(rect(34, 30, 60, 8, 4, "none", sw=4))
    # binoculo no peito
    p.append(circ(54, 96, 9, NEUTRAL_DARK, sw=4))
    p.append(circ(74, 96, 9, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(60, 92, 8, 7, 2, NEUTRAL_DARK))
    # colete: duas faixas
    p.append(line(40, 80, 40, 112, FAM["verde"][1], sw=6))
    p.append(line(88, 80, 88, 112, FAM["verde"][1], sw=6))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- ranger
def ranger():
    p = person(FAM["verde"], hair="none")
    # chapeu de abas largas
    p.append(path_fill("M 42 32 A 22 22 0 0 1 86 32 Z", FAM["laranja"][0]))
    p.append(path("M 42 32 A 22 22 0 0 1 86 32 Z", "none", sw=4))
    p.append(rect_fill(32, 30, 64, 8, 4, FAM["laranja"][1]))
    p.append(rect(32, 30, 64, 8, 4, "none", sw=4))
    # distintivo estrela no peito
    p.append(small_star(64, 96, 9, FAM["amarelo"][0]))
    # arvore pequena a direita
    p.append(polygon("106,74 116,90 96,90", FAM["verde"][0], sw=4))
    p.append(rect_fill(103, 90, 6, 10, 2, NEUTRAL_DARK))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- lifeguard
def lifeguard():
    p = person(FAM["vermelho"], hair="short")
    # boia a direita
    p.append(circ_fill(104, 88, 13, FAM["vermelho"][0]))
    p.append(circ(104, 88, 13, "none", sw=4))
    p.append(circ_fill(104, 88, 6, WHITE))
    p.append(circ(104, 88, 6, "none", sw=4))
    # apito a esquerda
    p.append(rect(14, 92, 16, 9, 3, NEUTRAL_DARK, sw=4))
    p.append(circ_fill(32, 96, 4, NEUTRAL_DARK))
    p.append(line(20, 92, 20, 86, OUTLINE, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- security_guard
def security_guard():
    p = person(DARK_FAM, hair="none")
    # quepe de seguranca
    p.append(path_fill("M 42 34 A 22 22 0 0 1 86 34 Z", NEUTRAL_DARK))
    p.append(path("M 42 34 A 22 22 0 0 1 86 34 Z", "none", sw=4))
    p.append(rect_fill(38, 32, 52, 7, 3, NEUTRAL_DARK))
    p.append(rect(38, 32, 52, 7, 3, "none", sw=4))
    # distintivo no peito
    p.append(small_star(64, 96, 8, FAM["amarelo"][0]))
    # radio a direita
    p.append(rect(98, 78, 14, 22, 3, NEUTRAL_DARK, sw=4))
    p.append(line(104, 78, 104, 66, OUTLINE, sw=4))
    p.append(circ_fill(105, 86, 2, FAM["verde"][0]))
    p.append(circ_fill(105, 93, 2, FAM["vermelho"][0]))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- detective
def detective():
    p = person(GREY_FAM, hair="none")
    p.extend(fedora(NEUTRAL_DARK, OUTLINE))
    # lupa a direita
    p.append(circ(100, 78, 11, "none", sw=5))
    p.append(line(108, 86, 118, 98, NEUTRAL_DARK, sw=6))
    # gravata
    p.append(polygon("60,78 68,78 66,96 64,104 62,96", FAM["vermelho"][0], sw=4))
    p.append(rect_fill(60, 76, 8, 6, 2, FAM["vermelho"][1]))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- spy
def spy():
    p = person(DARK_FAM, hair="none")
    p.extend(fedora(NEUTRAL_DARK, OUTLINE))
    # oculos escuros
    p.append(rect(46, 40, 18, 9, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(64, 40, 18, 9, 4, NEUTRAL_DARK, sw=4))
    # gola levantada
    p.append(polygon("44,78 56,72 52,88", NEUTRAL_DARK, sw=4))
    p.append(polygon("84,78 72,72 76,88", NEUTRAL_DARK, sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)


# ---------------------------------------------------------------- lawyer
def lawyer():
    p = person(GREY_FAM, hair="short")
    # gravata
    p.append(polygon("60,78 68,78 66,96 64,104 62,96", FAM["vermelho"][0], sw=4))
    p.append(rect_fill(60, 76, 8, 6, 2, FAM["vermelho"][1]))
    # balanca a direita
    p.append(line(106, 64, 106, 100, OUTLINE, sw=4))
    p.append(line(96, 70, 116, 70, OUTLINE, sw=4))
    p.append(path_fill("M 96 70 L 92 80 H 100 Z", FAM["amarelo"][0]))
    p.append(path_fill("M 116 70 L 112 80 H 120 Z", FAM["amarelo"][0]))
    p.append(line(100, 100, 112, 100, OUTLINE, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- notary
def notary():
    p = person(FAM["azul"], hair="short")
    # carimbo a direita
    p.append(rect(102, 62, 8, 10, 2, NEUTRAL_DARK, sw=4))
    p.append(rect(98, 72, 16, 10, 2, NEUTRAL_DARK, sw=4))
    p.append(rect(94, 82, 24, 8, 2, FAM["vermelho"][0], sw=4))
    # documento a esquerda
    p.append(rect(14, 82, 22, 26, 3, WHITE, sw=4))
    p.append(line(19, 90, 31, 90, OUTLINE, sw=4))
    p.append(line(19, 97, 31, 97, OUTLINE, sw=4))
    p.append(circ_fill(25, 103, 4, FAM["vermelho"][0]))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- accountant
def accountant():
    p = person(FAM["verde"], hair="short")
    p.extend(glasses())
    # calculadora a direita
    p.append(rect(92, 76, 24, 28, 4, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(96, 80, 16, 8, 2, FAM["ciano"][2]))
    p.append(circ_fill(98, 94, 2, WHITE))
    p.append(circ_fill(104, 94, 2, WHITE))
    p.append(circ_fill(110, 94, 2, WHITE))
    p.append(circ_fill(98, 100, 2, WHITE))
    p.append(circ_fill(104, 100, 2, WHITE))
    p.append(circ_fill(110, 100, 2, WHITE))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- banker
def banker():
    p = person(FAM["azul"], hair="short")
    # gravata
    p.append(polygon("60,78 68,78 66,96 64,104 62,96", FAM["vermelho"][0], sw=4))
    p.append(rect_fill(60, 76, 8, 6, 2, FAM["vermelho"][1]))
    # saco de dinheiro a direita
    p.append(path_fill("M 104 76 Q 98 86 100 98 Q 102 108 112 108 Q 118 108 116 96 Q 114 86 108 76 Z", FAM["verde"][0]))
    p.append(path("M 104 76 Q 98 86 100 98 Q 102 108 112 108 Q 118 108 116 96 Q 114 86 108 76 Z", "none", sw=4))
    p.append(line(102, 78, 110, 78, OUTLINE, sw=4))
    # moedas a esquerda
    p.append(circ_fill(22, 96, 7, FAM["amarelo"][0]))
    p.append(circ(22, 96, 7, "none", sw=4))
    p.append(circ_fill(34, 104, 6, FAM["amarelo"][0]))
    p.append(circ(34, 104, 6, "none", sw=4))
    p.append(spark(108, 18, 8))
    return "".join(p)

# ---------------------------------------------------------------- cashier
def cashier():
    p = person(FAM["laranja"], hair="short")
    # caixa registradora a direita
    p.append(rect(92, 80, 24, 24, 4, NEUTRAL_DARK, sw=4))
    p.append(rect_fill(96, 84, 16, 8, 2, FAM["verde"][2]))
    p.append(circ_fill(99, 97, 2, WHITE))
    p.append(circ_fill(105, 97, 2, WHITE))
    p.append(circ_fill(111, 97, 2, WHITE))
    # avental
    p.append(path_fill("M 48 80 H 80 V 112 H 48 Z", NEUTRAL_LIGHT))
    p.append(path("M 48 80 H 80 V 112 H 48 Z", "none", sw=4))
    p.append(line(52, 80, 52, 72, OUTLINE, sw=4))
    p.append(line(76, 80, 76, 72, OUTLINE, sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- shopkeeper
def shopkeeper():
    p = person(FAM["amarelo"], hair="short")
    # cesta de compras a direita
    p.append(path_fill("M 92 92 H 120 L 116 110 H 96 Z", FAM["laranja"][0]))
    p.append(path("M 92 92 H 120 L 116 110 H 96 Z", "none", sw=4))
    p.append(path("M 96 92 Q 106 78 116 92", "none", sw=4, stroke=OUTLINE))
    p.append(circ_fill(100, 88, 4, FAM["verde"][0]))
    p.append(circ_fill(110, 86, 4, FAM["vermelho"][0]))
    # avental
    p.append(path_fill("M 48 80 H 80 V 112 H 48 Z", WHITE))
    p.append(path("M 48 80 H 80 V 112 H 48 Z", "none", sw=4))
    p.append(spark(18, 20, 7))
    return "".join(p)

PROFESSIONS = [
    ("astronomer", astronomer), ("geologist", geologist),
    ("archaeologist", archaeologist), ("historian", historian),
    ("librarian", librarian), ("archivist", archivist),
    ("curator", curator), ("photographer", photographer),
    ("videographer", videographer), ("designer", designer),
    ("architect", architect), ("carpenter", carpenter),
    ("electrician", electrician), ("plumber", plumber),
    ("mechanic", mechanic), ("blacksmith", blacksmith),
    ("jeweler", jeweler), ("tailor", tailor),
    ("barber", barber), ("hairdresser", hairdresser),
    ("makeup-artist", makeup_artist), ("nail-technician", nail_technician),
    ("masseuse", masseuse), ("physiotherapist", physiotherapist),
    ("pharmacist", pharmacist), ("dentist", dentist),
    ("optometrist", optometrist), ("veterinarian", veterinarian),
    ("zoologist", zoologist), ("botanist", botanist),
    ("marine-biologist", marine_biologist), ("meteorologist", meteorologist),
    ("co-pilot", co_pilot), ("flight-attendant", flight_attendant),
    ("captain", captain), ("fisherman", fisherman),
    ("hunter", hunter), ("ranger", ranger),
    ("lifeguard", lifeguard), ("security-guard", security_guard),
    ("detective", detective), ("spy", spy),
    ("lawyer", lawyer), ("notary", notary),
    ("accountant", accountant), ("banker", banker),
    ("cashier", cashier), ("shopkeeper", shopkeeper),
    ("florist", florist), ("baker", baker),
]

if __name__ == "__main__":
    for name, fn in PROFESSIONS:
        save(name, fn())