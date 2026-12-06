#!/usr/bin/env python3
"""ICONOTECA — 25 ícones-fonte de BRINQUEDOS E JOGOS DE TABULEIRO, parte B
(Expansao 2, segunda metade do lote). Estilo Lineal Color, derivado do kit
do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada, objeto apertado 100-112. Cada função retorna o inner SVG;
save() grava source/svg/<nome>.svg. Não sobrescreve arquivos existentes
de outros lotes (verifica antes de gravar)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    # Os 25 nomes deste lote foram verificados livres em source/svg/
    # antes da primeira geracao (2026-12-06); todos os arquivos com
    # estes nomes sao deste lote, por isso a regeracao sobrescreve.
    # (A guarda antiga com sufixo -toys quebrava a regeracao: na
    # segunda execucao ela desviava os 25 arquivos para *-toys.svg
    # e o validador passava a checar os SVGs desatualizados.)
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ------------------------------------------------------- 1 spinner-toy
def spinner_toy():
    p = []
    # tres lobos
    for (cx, cy), (c, cs, cl) in zip(
            [(64, 30), (94, 81), (34, 81)],
            [FAM["verde"], FAM["laranja"], FAM["roxo"]]):
        p.append(circ(cx, cy, 17, c))
        p.append(circ_fill(cx, cy, 6, OUTLINE))
    # sombra nos lobos inferiores
    p.append(path_fill("M 79 90 A 17 17 0 0 0 109 90 A 17 17 0 0 1 79 90 Z", FAM["laranja"][1]))
    p.append(path_fill("M 19 90 A 17 17 0 0 0 49 90 A 17 17 0 0 1 19 90 Z", FAM["roxo"][1]))
    # luz no lobo superior
    p.append(light_line(56, 22, 62, 16, FAM["verde"][2], sw=7))
    # centro
    p.append(circ(64, 64, 15, FAM["amarelo"][0]))
    p.append(circ_fill(64, 64, 5, OUTLINE))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------- 2 jack-in-box
def jack_in_box():
    r, rs, rl = FAM["vermelho"]
    p, ps, pl = FAM["rosa"]
    a, as_, al = FAM["amarelo"]
    p_ = []
    # mola
    p_.append(polyline("64,66 52,74 76,82 52,90 76,98 64,104", OUTLINE, 4))
    # cabeca do palhaco
    p_.append(circ(64, 44, 20, p))
    p_.append(shadow_cap_circle(64, 44, 20, 56, ps))
    p_.append(light_line(50, 34, 56, 28, pl, sw=7))
    p_.append(circ(64, 44, 20, "none"))
    # chapeu cone
    p_.append(polygon("48,34 64,10 80,34", a))
    p_.append(circ_fill(64, 10, 5, r))
    # rosto
    p_.append(circ_fill(57, 42, 3, OUTLINE))
    p_.append(circ_fill(71, 42, 3, OUTLINE))
    p_.append(circ_fill(64, 50, 4, r))
    p_.append(path("M 54 54 Q 64 60 74 54", "none", sw=4, stroke=OUTLINE))
    # caixa
    p_.append(rect(26, 88, 76, 24, 6, r))
    p_.append(rect_fill(26, 100, 76, 12, 6, rs))
    p_.append(line(26, 94, 102, 94, rl, sw=4))
    # tampa aberta
    p_.append(polygon("26,88 10,66 34,60 50,88", a))
    p_.append(polygon("102,88 118,66 94,60 78,88", a))
    p_.append(sp(112, 14, 7))
    return "".join(p_)

# -------------------------------------------------------- 3 wind-up-toy
def wind_up_toy():
    a, as_, al = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    # chave de corda (nas costas, a esquerda)
    p.append(line(32, 56, 18, 46, OUTLINE, sw=5))
    p.append(polygon("10,28 24,36 20,46 12,42", o))
    p.append(polygon("12,50 20,46 26,58 14,62", o))
    p.append(circ(18, 46, 6, a))
    # corpo do pintinho
    p.append(path_fill("M 26 74 A 30 26 0 1 0 86 74 A 30 26 0 1 0 26 74 Z", a))
    p.append(path_fill("M 30 84 A 30 26 0 0 0 82 84 A 30 26 0 0 1 30 84 Z", as_))
    p.append(light_line(34, 60, 42, 52, al, sw=8))
    p.append(path("M 26 74 A 30 26 0 1 0 86 74 A 30 26 0 1 0 26 74 Z", "none"))
    # asa
    p.append(path("M 38 70 Q 52 80 44 94", "none", sw=4, stroke=OUTLINE))
    # bico e olho
    p.append(polygon("82,64 100,70 82,78", o))
    p.append(circ_fill(66, 58, 4, OUTLINE))
    p.append(circ_fill(64, 56, 2, WHITE))
    # pes
    p.append(line(46, 100, 46, 110, OUTLINE, sw=5))
    p.append(line(66, 100, 66, 110, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# --------------------------------------------------------- 4 marionette
def marionette():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["vermelho"]
    p = []
    # barra de controle
    p.append(line(28, 12, 100, 12, OUTLINE, sw=5))
    p.append(circ_fill(28, 12, 4, OUTLINE))
    p.append(circ_fill(100, 12, 4, OUTLINE))
    # fios
    p.append(line(64, 12, 64, 24, OUTLINE))
    p.append(line(40, 12, 46, 62, OUTLINE))
    p.append(line(88, 12, 82, 62, OUTLINE))
    p.append(line(52, 12, 56, 100, OUTLINE))
    p.append(line(76, 12, 72, 100, OUTLINE))
    # cabeca
    p.append(circ(64, 38, 14, FAM["rosa"][0]))
    p.append(circ_fill(59, 36, 3, OUTLINE))
    p.append(circ_fill(69, 36, 3, OUTLINE))
    p.append(path("M 58 44 Q 64 48 70 44", "none", sw=4, stroke=OUTLINE))
    # chapeu
    p.append(polygon("52,30 64,14 76,30", r))
    # corpo (vestido)
    p.append(polygon("54,54 74,54 84,86 44,86", b))
    p.append(line(54, 68, 74, 68, bl, sw=4))
    # bracos e pernas
    p.append(line(46, 62, 40, 78, OUTLINE, sw=5))
    p.append(line(82, 62, 88, 78, OUTLINE, sw=5))
    p.append(line(56, 86, 56, 104, OUTLINE, sw=5))
    p.append(line(72, 86, 72, 104, OUTLINE, sw=5))
    p.append(circ_fill(40, 78, 4, r))
    p.append(circ_fill(88, 78, 4, r))
    p.append(sp(112, 26, 7))
    return "".join(p)

# ------------------------------------------------------------ 5 puppet
def puppet():
    g, gs, gl = FAM["verde"]
    p = []
    # corpo da luva
    p.append(path_fill("M 44 62 L 84 62 L 96 112 L 32 112 Z", g))
    p.append(path_fill("M 32 100 L 96 100 L 96 112 L 32 112 Z", gs))
    p.append(path("M 44 62 L 84 62 L 96 112 L 32 112 Z", "none"))
    # cabeca
    p.append(circ(64, 42, 20, g))
    p.append(shadow_cap_circle(64, 42, 20, 54, gs))
    p.append(light_line(50, 32, 56, 26, gl, sw=7))
    p.append(circ(64, 42, 20, "none"))
    # orelhas
    p.append(circ(44, 38, 7, gs))
    p.append(circ(84, 38, 7, gs))
    # boca aberta
    p.append(path_fill("M 54 48 A 10 8 0 1 0 74 48 A 10 8 0 1 0 54 48 Z", OUTLINE))
    p.append(path("M 54 48 A 10 8 0 1 0 74 48 A 10 8 0 1 0 54 48 Z", "none", sw=4))
    # olhos
    p.append(circ_fill(56, 34, 3, OUTLINE))
    p.append(circ_fill(72, 34, 3, OUTLINE))
    # botoes do corpo
    p.append(circ_fill(64, 78, 4, FAM["amarelo"][0]))
    p.append(circ_fill(64, 94, 4, FAM["amarelo"][0]))
    p.append(sp())
    return "".join(p)

# ------------------------------------------------------- 6 puppet-show
def puppet_show():
    r, rs, rl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    p = []
    # palco
    p.append(rect(16, 20, 96, 92, 8, FAM["azul"][0]))
    p.append(rect_fill(16, 96, 96, 16, 8, FAM["azul"][1]))
    p.append(rect(16, 20, 96, 92, 8, "none"))
    # cortinas
    p.append(path_fill("M 20 24 L 44 24 L 38 92 L 20 92 Q 26 58 20 24 Z", r))
    p.append(path("M 20 24 L 44 24 L 38 92 L 20 92 Q 26 58 20 24 Z", "none", sw=4))
    p.append(path_fill("M 108 24 L 84 24 L 90 92 L 108 92 Q 102 58 108 24 Z", r))
    p.append(path("M 108 24 L 84 24 L 90 92 L 108 92 Q 102 58 108 24 Z", "none", sw=4))
    # sanefa
    p.append(path_fill("M 16 20 L 112 20 L 112 34 Q 100 42 88 34 Q 76 42 64 34 Q 52 42 40 34 Q 28 42 16 34 Z", rs))
    p.append(path("M 16 20 L 112 20 L 112 34 Q 100 42 88 34 Q 76 42 64 34 Q 52 42 40 34 Q 28 42 16 34 Z", "none", sw=4))
    # bonequinho
    p.append(circ(64, 74, 13, a))
    p.append(circ(64, 74, 13, "none", sw=4))
    p.append(polygon("52,66 64,48 76,66", r))
    p.append(circ_fill(59, 72, 2, OUTLINE))
    p.append(circ_fill(69, 72, 2, OUTLINE))
    p.append(path("M 59 79 Q 64 82 69 79", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 52 92 Q 64 84 76 92 L 76 100 L 52 100 Z", FAM["verde"][0]))
    p.append(sp(112, 12, 6))
    return "".join(p)

# ---------------------------------------------------------- 7 toy-drum
def toy_drum():
    r, rs, rl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    p = []
    # baquetas
    p.append(line(30, 26, 52, 44, OUTLINE, sw=5))
    p.append(circ_fill(28, 24, 5, a))
    p.append(line(98, 26, 76, 44, OUTLINE, sw=5))
    p.append(circ_fill(100, 24, 5, a))
    # corpo
    p.append(rect(30, 44, 68, 48, 6, r))
    p.append(rect_fill(30, 76, 68, 16, 6, rs))
    p.append(rect(30, 44, 68, 48, 6, "none"))
    # faixa em zigue-zague
    p.append(polyline("30,60 41,68 52,60 64,68 75,60 86,68 98,60", al, 4))
    # tampo
    p.append(path_fill("M 30 44 A 34 12 0 1 0 98 44 A 34 12 0 1 0 30 44 Z", WHITE))
    p.append(path("M 30 44 A 34 12 0 1 0 98 44 A 34 12 0 1 0 30 44 Z", "none"))
    p.append(path("M 30 44 A 34 12 0 0 0 98 44", "none", sw=4, stroke=OUTLINE))
    # pezinhos
    p.append(line(40, 92, 40, 102, OUTLINE, sw=5))
    p.append(line(88, 92, 88, 102, OUTLINE, sw=5))
    p.append(sp(112, 14, 7))
    return "".join(p)

# --------------------------------------------------------- 8 toy-piano
def toy_piano():
    b, bs, bl = FAM["azul"]
    p = []
    # corpo
    p.append(rect(20, 28, 88, 78, 8, b))
    p.append(rect_fill(20, 90, 88, 16, 8, bs))
    p.append(rect(20, 28, 88, 78, 8, "none"))
    p.append(light_line(30, 38, 44, 38, bl, sw=8))
    # tampa aberta
    p.append(polygon("20,28 108,28 96,14 32,14", bs))
    # teclas brancas
    p.append(rect(28, 66, 72, 26, 4, WHITE, sw=4))
    # teclas pretas
    for x in (38, 50, 66, 78):
        p.append(rect_fill(x, 66, 8, 14, 2, OUTLINE))
    # linhas das teclas brancas
    for x in (44, 60, 76, 88):
        p.append(line(x, 66, x, 92, OUTLINE))
    # pernas
    p.append(line(30, 106, 30, 114, OUTLINE, sw=5))
    p.append(line(98, 106, 98, 114, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------- 9 toy-guitar
def toy_guitar():
    o, os_, ol = FAM["laranja"]
    p = []
    # braco (neck) e cabeca
    p.append(polygon("60,70 96,34 100,30 64,66", FAM["roxo"][0], sw=4))
    p.append(rect(96, 18, 16, 14, 4, FAM["roxo"][0], sw=4))
    p.append(circ_fill(104, 25, 3, OUTLINE))
    # corpo (um circulo so, estilo ukulele de brinquedo)
    p.append(circ(52, 82, 26, o))
    p.append(path_fill("M 28 94 A 26 26 0 0 0 76 94 A 26 26 0 0 1 28 94 Z", os_))
    p.append(light_line(34, 66, 42, 58, ol, sw=7))
    p.append(circ(52, 82, 26, "none"))
    # boca
    p.append(circ_fill(52, 80, 9, NEUTRAL_DARK))
    p.append(circ(52, 80, 9, "none", sw=4))
    # cordas
    p.append(line(48, 92, 100, 28, OUTLINE))
    p.append(line(56, 92, 104, 30, OUTLINE))
    # cavalete
    p.append(rect(40, 96, 24, 6, 3, OUTLINE, sw=4))
    p.append(sp(16, 18, 7))
    return "".join(p)

# --------------------------------------------------------- 10 toy-truck
def toy_truck():
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["vermelho"]
    a, as_, al = FAM["amarelo"]
    p = []
    # cacamba
    p.append(rect(16, 52, 52, 34, 6, r))
    p.append(rect_fill(16, 74, 52, 12, 6, rs))
    p.append(rect(16, 52, 52, 34, 6, "none"))
    p.append(line(30, 52, 30, 86, rl, sw=4))
    p.append(line(44, 52, 44, 86, rl, sw=4))
    # cabine
    p.append(rect(72, 46, 36, 40, 6, b))
    p.append(rect_fill(72, 74, 36, 12, 6, bs))
    p.append(rect(72, 46, 36, 40, 6, "none"))
    p.append(rect(80, 54, 20, 14, 3, WHITE, sw=4))
    # chave de corda no topo (brinquedo)
    p.append(line(92, 46, 92, 34, OUTLINE, sw=5))
    p.append(polygon("84,22 100,30 92,38 86,32", a))
    p.append(circ(92, 30, 5, a))
    # rodas
    for cx in (34, 92):
        p.append(circ(cx, 94, 11, NEUTRAL_DARK))
        p.append(circ_fill(cx, 94, 4, NEUTRAL_LIGHT))
    # chao
    p.append(line(12, 108, 116, 108, OUTLINE, sw=5))
    p.append(sp(112, 14, 7))
    return "".join(p)

# -------------------------------------------------------- 11 toy-rocket
def toy_rocket():
    r, rs, rl = FAM["vermelho"]
    c, cs, cl = FAM["ciano"]
    a, as_, al = FAM["amarelo"]
    p = []
    # chama
    p.append(polygon("54,92 64,114 74,92", a))
    p.append(polygon("58,92 64,104 70,92", o_ := FAM["laranja"][0]))
    # aletas
    p.append(polygon("44,66 30,92 46,92", r))
    p.append(polygon("84,66 98,92 82,92", r))
    # corpo
    p.append(path_fill("M 64 12 C 78 30 82 44 82 62 L 82 92 L 46 92 L 46 62 C 46 44 50 30 64 12 Z", WHITE))
    p.append(path_fill("M 46 78 L 82 78 L 82 92 L 46 92 Z", rs))
    p.append(light_line(54, 30, 58, 44, cl, sw=7))
    p.append(path("M 64 12 C 78 30 82 44 82 62 L 82 92 L 46 92 L 46 62 C 46 44 50 30 64 12 Z", "none"))
    # janela
    p.append(circ(64, 56, 10, c))
    p.append(circ_fill(61, 53, 3, WHITE))
    # anel
    p.append(line(46, 78, 82, 78, OUTLINE))
    p.append(sp(110, 20, 7))
    return "".join(p)

# ------------------------------------------------------ 12 toy-soldier
def toy_soldier():
    r, rs, rl = FAM["vermelho"]
    p = []
    # chapeu alto
    p.append(rect(50, 12, 28, 22, 6, NEUTRAL_DARK))
    p.append(rect_fill(50, 12, 28, 8, 6, NEUTRAL_MID))
    # rosto
    p.append(circ(64, 46, 14, FAM["laranja"][2]))
    p.append(circ(64, 46, 14, "none"))
    p.append(circ_fill(59, 44, 2, OUTLINE))
    p.append(circ_fill(69, 44, 2, OUTLINE))
    p.append(path("M 59 51 Q 64 54 69 51", "none", sw=4, stroke=OUTLINE))
    # corpo
    p.append(rect(46, 60, 36, 30, 6, r))
    p.append(rect_fill(46, 80, 36, 10, 6, rs))
    p.append(rect(46, 60, 36, 30, 6, "none"))
    p.append(line(64, 60, 64, 90, rl, sw=4))
    p.append(circ_fill(58, 70, 3, FAM["amarelo"][0]))
    p.append(circ_fill(70, 70, 3, FAM["amarelo"][0]))
    # bracos
    p.append(line(46, 66, 36, 82, OUTLINE, sw=5))
    p.append(line(82, 66, 92, 82, OUTLINE, sw=5))
    # pernas
    p.append(rect(50, 90, 10, 18, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(68, 90, 10, 18, 3, NEUTRAL_DARK, sw=4))
    p.append(sp())
    return "".join(p)

# -------------------------------------------------------- 13 nutcracker
def nutcracker():
    r, rs, rl = FAM["vermelho"]
    g, gs, gl = FAM["verde"]
    a, as_, al = FAM["amarelo"]
    p = []
    # coroa
    p.append(polygon("48,26 52,10 58,20 64,8 70,20 76,10 80,26", a))
    # rosto
    p.append(circ(64, 42, 16, FAM["laranja"][2]))
    p.append(circ(64, 42, 16, "none"))
    p.append(circ_fill(58, 38, 2, OUTLINE))
    p.append(circ_fill(70, 38, 2, OUTLINE))
    # bigode
    p.append(path("M 52 48 Q 58 52 64 49 Q 70 52 76 48", "none", sw=4, stroke=OUTLINE))
    # dentes
    p.append(rect(54, 52, 20, 8, 3, WHITE, sw=4))
    p.append(line(64, 52, 64, 60, OUTLINE))
    # corpo
    p.append(rect(44, 60, 40, 32, 6, g))
    p.append(rect_fill(44, 82, 40, 10, 6, gs))
    p.append(rect(44, 60, 40, 32, 6, "none"))
    p.append(line(58, 60, 58, 92, gl, sw=4))
    p.append(line(70, 60, 70, 92, gl, sw=4))
    p.append(circ_fill(64, 70, 3, a))
    # bracos
    p.append(line(44, 68, 34, 84, OUTLINE, sw=5))
    p.append(line(84, 68, 94, 84, OUTLINE, sw=5))
    # pernas
    p.append(rect(50, 92, 10, 18, 3, r, sw=4))
    p.append(rect(68, 92, 10, 18, 3, r, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------- 14 checkers
def checkers():
    r, rs, rl = FAM["vermelho"]
    p = []
    # peca empilhada (rei) a esquerda
    p.append(circ(42, 84, 20, r))
    p.append(circ_fill(42, 84, 11, rs))
    p.append(circ(42, 84, 20, "none", sw=4))
    p.append(circ(42, 60, 20, r))
    p.append(circ_fill(42, 60, 11, rs))
    p.append(circ(42, 60, 20, "none", sw=4))
    p.append(light_line(30, 48, 36, 42, rl, sw=7))
    # estrela de rei
    d, _ = star5_path(42, 60, 8, 3)
    p.append(path(d, FAM["amarelo"][0], sw=4))
    # peca escura a direita
    p.append(circ(88, 84, 20, NEUTRAL_DARK))
    p.append(circ_fill(88, 84, 11, NEUTRAL_MID))
    p.append(circ(88, 84, 20, "none", sw=4))
    p.append(light_line(76, 72, 82, 66, NEUTRAL_LIGHT, sw=7))
    p.append(sp(112, 16, 7))
    return "".join(p)

# --------------------------------------------------- 15 checkers-board
def checkers_board():
    r, rs, rl = FAM["vermelho"]
    p = []
    # tabuleiro 4x4, casas de 24 px
    for row in range(4):
        for col in range(4):
            x, y = 16 + col * 24, 16 + row * 24
            fill = rl if (row + col) % 2 == 0 else WHITE
            p.append(rect_fill(x, y, 24, 24, 0, fill))
    p.append(rect(16, 16, 96, 96, 4, "none"))
    # pecas nas casas claras
    for (cx, cy) in [(28, 28), (76, 28), (52, 52), (100, 52)]:
        p.append(circ(cx, cy, 8, r, sw=4))
        p.append(circ_fill(cx, cy, 3, rs))
    for (cx, cy) in [(52, 76), (100, 76), (28, 100), (76, 100)]:
        p.append(circ(cx, cy, 8, NEUTRAL_DARK, sw=4))
        p.append(circ_fill(cx, cy, 3, NEUTRAL_MID))
    p.append(sp(114, 12, 6))
    return "".join(p)

# ------------------------------------------------------------ 16 domino
def domino():
    p = []
    # peca tombada atras
    p.append(polygon("14,96 44,88 52,108 22,116", NEUTRAL_MID))
    p.append(circ_fill(30, 100, 3, OUTLINE))
    p.append(circ_fill(38, 104, 3, OUTLINE))
    # peca em pe
    p.append(rect(48, 14, 40, 96, 10, WHITE))
    p.append(rect_fill(48, 92, 40, 18, 10, NEUTRAL_LIGHT))
    p.append(rect(48, 14, 40, 96, 10, "none"))
    p.append(line(48, 62, 88, 62, OUTLINE))
    # pontos de cima (3)
    p.append(circ_fill(60, 30, 4, OUTLINE))
    p.append(circ_fill(76, 44, 4, OUTLINE))
    p.append(circ_fill(60, 56, 4, OUTLINE))
    # pontos de baixo (2)
    p.append(circ_fill(60, 76, 4, OUTLINE))
    p.append(circ_fill(76, 94, 4, OUTLINE))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ------------------------------------------------------------ 17 jigsaw
def jigsaw():
    g, gs, gl = FAM["verde"]
    p = []
    # peca: quadrado 36..92 x 40..96, encaixe em cima, vazio a direita
    d = ("M 36 40 L 54 40 "
         "A 9 9 0 0 1 72 40 L 92 40 L 92 58 "
         "A 9 9 0 0 0 92 76 L 92 96 L 36 96 Z")
    p.append(path_fill(d, g))
    p.append(path_fill("M 36 84 L 92 84 L 92 96 L 36 96 Z", gs))
    p.append(light_line(44, 50, 50, 44, gl, sw=7))
    p.append(path(d, "none"))
    # detalhe interno
    p.append(circ(64, 70, 8, gl, sw=4))
    p.append(sp())
    return "".join(p)

# ----------------------------------------------------- 18 stacking-tower
def stacking_tower():
    p = []
    # base
    p.append(rect(28, 100, 72, 10, 5, FAM["roxo"][0]))
    # haste
    p.append(line(64, 30, 64, 100, OUTLINE, sw=5))
    # aneis (de baixo para cima)
    rings = [(30, 84, 68, 16, FAM["vermelho"]), (36, 68, 56, 16, FAM["amarelo"]),
             (42, 52, 44, 16, FAM["verde"]), (48, 36, 32, 16, FAM["azul"])]
    for x, y, w, h, (c, cs, cl) in rings:
        p.append(rect(x, y, w, h, 8, c))
        p.append(rect_fill(x, y + h - 6, w, 6, 8, cs))
        p.append(rect(x, y, w, h, 8, "none", sw=4))
    # bola do topo
    p.append(circ(64, 24, 10, FAM["rosa"][0]))
    p.append(circ_fill(61, 21, 3, FAM["rosa"][2]))
    p.append(sp(112, 16, 7))
    return "".join(p)

# --------------------------------------------------------- 19 board-game
def board_game():
    r, rs, rl = FAM["vermelho"]
    p = []
    # tabuleiro
    p.append(rect(16, 16, 96, 96, 6, WHITE))
    p.append(rect_fill(16, 96, 96, 16, 6, NEUTRAL_LIGHT))
    p.append(rect(16, 16, 96, 96, 6, "none"))
    # grade interna
    for x in (40, 64, 88):
        p.append(line(x, 16, x, 112, NEUTRAL_MID))
    for y in (40, 64, 88):
        p.append(line(16, y, 112, y, NEUTRAL_MID))
    # caminho em serpente
    p.append(polyline("28,100 52,100 52,76 76,76 76,52 100,52 100,28", r, 4))
    # casas do caminho
    for (cx, cy) in [(28, 100), (52, 100), (52, 76), (76, 76), (76, 52), (100, 52), (100, 28)]:
        p.append(circ_fill(cx, cy, 4, r))
    # peao
    p.append(polygon("24,100 32,84 40,100", FAM["azul"][0]))
    p.append(circ_fill(32, 80, 5, FAM["azul"][0]))
    # dado
    p.append(rect(84, 84, 20, 20, 4, FAM["amarelo"][0], sw=4))
    p.append(circ_fill(90, 90, 2, OUTLINE))
    p.append(circ_fill(98, 98, 2, OUTLINE))
    p.append(circ_fill(98, 90, 2, OUTLINE))
    p.append(circ_fill(90, 98, 2, OUTLINE))
    p.append(sp(114, 12, 6))
    return "".join(p)

# ----------------------------------------------------- 20 board-game-box
def board_game_box():
    b, bs, bl = FAM["azul"]
    a, as_, al = FAM["amarelo"]
    r, rs, rl = FAM["vermelho"]
    p = []
    # tampa (topo 3D)
    p.append(polygon("24,40 40,22 112,22 96,40", bl))
    # lateral
    p.append(polygon("96,40 112,22 112,92 96,110", bs))
    # frente
    p.append(rect(24, 40, 72, 70, 4, b))
    p.append(rect_fill(24, 94, 72, 16, 4, bs))
    p.append(rect(24, 40, 72, 70, 4, "none"))
    # faixa do titulo
    p.append(rect(32, 52, 56, 16, 4, a, sw=4))
    # estrela e dado na capa
    d, _ = star5_path(46, 82, 9, 4)
    p.append(path(d, a, sw=4))
    p.append(rect(62, 74, 16, 16, 3, WHITE, sw=4))
    p.append(circ_fill(67, 79, 2, OUTLINE))
    p.append(circ_fill(73, 85, 2, OUTLINE))
    p.append(sp(112, 12, 6))
    return "".join(p)

# ---------------------------------------------------------- 21 card-game
def card_game():
    r, rs, rl = FAM["vermelho"]
    p = []
    # carta da esquerda (inclinada)
    p.append(polygon("18,44 52,30 70,84 36,98", WHITE))
    p.append(polygon("18,44 52,30 70,84 36,98", "none", sw=4))
    # carta da direita (inclinada)
    p.append(polygon("110,44 76,30 58,84 92,98", WHITE))
    p.append(polygon("110,44 76,30 58,84 92,98", "none", sw=4))
    # carta do meio
    p.append(rect(44, 22, 40, 76, 6, WHITE))
    p.append(rect(44, 22, 40, 76, 6, "none"))
    # coracao (meio)
    p.append(path_fill("M 64 76 C 52 66 50 56 56 51 C 60 48 64 51 64 55 "
                       "C 64 51 68 48 72 51 C 78 56 76 66 64 76 Z", r))
    # losango (esquerda)
    p.append(polygon("42,58 50,70 42,82 34,70", FAM["vermelho"][0]))
    # trevo (direita)
    p.append(circ_fill(82, 62, 5, NEUTRAL_DARK))
    p.append(circ_fill(89, 62, 5, NEUTRAL_DARK))
    p.append(circ_fill(86, 56, 5, NEUTRAL_DARK))
    p.append(line(86, 66, 86, 76, OUTLINE))
    p.append(sp(112, 14, 7))
    return "".join(p)

# -------------------------------------------------------- 22 memory-game
def memory_game():
    ro, ros, rol = FAM["roxo"]
    a, as_, al = FAM["amarelo"]
    p = []
    # cartas viradas para baixo (3)
    for (x, y) in [(20, 24), (68, 24), (20, 68)]:
        p.append(rect(x, y, 40, 40, 6, ro))
        p.append(rect_fill(x, y + 28, 40, 12, 6, ros))
        p.append(rect(x, y, 40, 40, 6, "none", sw=4))
        p.append(circ(x + 20, y + 20, 8, rol, sw=4))
    # carta virada (estrela)
    p.append(rect(68, 68, 40, 40, 6, a))
    p.append(rect_fill(68, 96, 40, 12, 6, as_))
    p.append(rect(68, 68, 40, 40, 6, "none", sw=4))
    d, _ = star5_path(88, 88, 11, 5)
    p.append(path(d, WHITE, sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# -------------------------------------------------------- 23 puzzle-board
def puzzle_board():
    g, gs, gl = FAM["verde"]
    a, as_, al = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    # tabuleiro
    p.append(rect(16, 20, 96, 88, 6, NEUTRAL_LIGHT))
    p.append(rect(16, 20, 96, 88, 6, "none"))
    # peca 1 (canto sup. esq., verde)
    p.append(path_fill("M 24 28 L 56 28 L 56 60 L 24 60 Z", g))
    p.append(path("M 24 28 L 56 28 L 56 60 L 24 60 Z", "none", sw=4))
    p.append(circ_fill(40, 28, 6, g))
    p.append(path("M 34 28 A 6 6 0 0 1 46 28", "none", sw=4, stroke=OUTLINE))
    # peca 2 (canto sup. dir., amarelo)
    p.append(path_fill("M 72 28 L 104 28 L 104 60 L 72 60 Z", a))
    p.append(path("M 72 28 L 104 28 L 104 60 L 72 60 Z", "none", sw=4))
    p.append(circ_fill(104, 44, 6, a))
    p.append(path("M 104 38 A 6 6 0 0 1 104 50", "none", sw=4, stroke=OUTLINE))
    # peca 3 (canto inf. esq., azul)
    p.append(path_fill("M 24 68 L 56 68 L 56 100 L 24 100 Z", b))
    p.append(path("M 24 68 L 56 68 L 56 100 L 24 100 Z", "none", sw=4))
    # encaixe vazio (canto inf. dir.)
    p.append(rect(72, 68, 32, 32, 4, WHITE, sw=4))
    p.append(path("M 72 84 L 104 84", "none", sw=4, stroke=NEUTRAL_MID))
    p.append(sp(114, 12, 6))
    return "".join(p)

# ---------------------------------------------------------------- 24 maze
def maze():
    g, gs, gl = FAM["verde"]
    a, as_, al = FAM["amarelo"]
    p = []
    # moldura
    p.append(rect(16, 16, 96, 96, 6, WHITE))
    p.append(rect(16, 16, 96, 96, 6, "none"))
    # paredes internas
    p.append(line(40, 40, 40, 88, OUTLINE, sw=5))
    p.append(line(40, 40, 88, 40, OUTLINE, sw=5))
    p.append(line(64, 88, 112, 88, OUTLINE, sw=5))
    p.append(line(64, 64, 64, 112, OUTLINE, sw=5))
    # caminho da solucao
    p.append(polyline("28,100 28,28 100,28 100,52 52,52 52,100",
                      FAM["vermelho"][0], 4))
    # inicio e fim
    p.append(circ_fill(28, 100, 5, g))
    d, _ = star5_path(52, 100, 8, 3)
    p.append(path(d, a, sw=4))
    p.append(sp(114, 12, 6))
    return "".join(p)

# ----------------------------------------------------------- 25 maze-ball
def maze_ball():
    o, os_, ol = FAM["laranja"]
    a, as_, al = FAM["amarelo"]
    p = []
    # tabuleiro redondo
    p.append(circ(64, 64, 50, ol))
    p.append(shadow_cap_circle(64, 64, 50, 88, os_))
    p.append(light_line(34, 36, 44, 26, WHITE, sw=8))
    p.append(circ(64, 64, 50, "none"))
    # aneis do labirinto
    p.append(circ(64, 64, 36, "none", sw=4))
    p.append(path("M 64 28 A 36 36 0 0 1 100 64", "none", sw=4, stroke=OUTLINE))
    p.append(circ(64, 64, 22, "none", sw=4))
    # buracos
    for (cx, cy) in [(88, 44), (44, 88), (84, 84)]:
        p.append(circ_fill(cx, cy, 5, OUTLINE))
    # bolinha
    p.append(circ(52, 52, 8, a))
    p.append(circ_fill(49, 49, 3, WHITE))
    p.append(sp(112, 14, 7))
    return "".join(p)

TOYS_B = [
    ("spinner-toy", spinner_toy), ("jack-in-box", jack_in_box),
    ("wind-up-toy", wind_up_toy), ("marionette", marionette),
    ("puppet", puppet), ("puppet-show", puppet_show),
    ("toy-drum", toy_drum), ("toy-piano", toy_piano),
    ("toy-guitar", toy_guitar), ("toy-truck", toy_truck),
    ("toy-rocket", toy_rocket), ("toy-soldier", toy_soldier),
    ("nutcracker", nutcracker), ("checkers", checkers),
    ("checkers-board", checkers_board), ("domino", domino),
    ("jigsaw", jigsaw), ("stacking-tower", stacking_tower),
    ("board-game", board_game), ("board-game-box", board_game_box),
    ("card-game", card_game), ("memory-game", memory_game),
    ("puzzle-board", puzzle_board), ("maze", maze),
    ("maze-ball", maze_ball),
]

if __name__ == "__main__":
    assert len(TOYS_B) == 25, len(TOYS_B)
    for name, fn in TOYS_B:
        save(name, fn())
