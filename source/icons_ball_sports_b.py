#!/usr/bin/env python3
"""ICONOTECA — 25 ícones de ESPORTES DE BOLA, Expansao 2, segunda metade.
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado
100-112, centrado em (64,64).
Cada funcao retorna o inner SVG; save() grava source/svg/<nome>.svg,
pulando arquivos que ja existem (cricket.svg e hockey-stick.svg foram
escritos pelo trabalhador anterior e sao reutilizados, nao redesenhados).
"""
import os, sys, math
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------- auxiliares
def ball(cx, cy, r, base, shadow, light):
    """Bola: base, sombra (calota inferior), luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def thick_poly(p1, p2, w1, w2, fill, sw=SW_MAIN, stroke=OUTLINE):
    """Poligono afunilado entre dois pontos (taco/bastao na diagonal)."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    a = (p1[0] + px * w1 / 2, p1[1] + py * w1 / 2)
    b = (p2[0] + px * w2 / 2, p2[1] + py * w2 / 2)
    c = (p2[0] - px * w2 / 2, p2[1] - py * w2 / 2)
    d = (p1[0] - px * w1 / 2, p1[1] - py * w1 / 2)
    pts = " ".join(f"{round(x, 1)},{round(y, 1)}" for x, y in (a, b, c, d))
    return polygon(pts, fill, sw=sw, stroke=stroke)

# ---------------------------------------------------------------- 1 dodgeball
def dodgeball():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += ball(64, 64, 50, v, vs, vl)
    # costuras de painel: duas curvas verticais + uma horizontal
    p.append(path("M 34 28 Q 46 64 34 100", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 94 28 Q 82 64 94 100", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 20 64 Q 64 78 108 64", "none", sw=4, stroke=OUTLINE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 2 kickball
def kickball():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += ball(64, 64, 50, v, vs, vl)
    # faixas brancas curvas (painel de borracha) com contorno
    p.append(double_path("M 28 30 Q 64 48 100 30", WHITE, w=10))
    p.append(double_path("M 28 98 Q 64 80 100 98", WHITE, w=10))
    p.append(path("M 64 14 L 64 30", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 64 98 L 64 114", "none", sw=4, stroke=OUTLINE))
    p.append(sp(14, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 3 softball
def softball():
    a, as_, al = FAM["amarelo"]
    v = FAM["vermelho"][0]
    p = []
    p += ball(64, 64, 50, a, as_, al)
    # costuras vermelhas em arco, com pontos
    p.append(path("M 30 30 Q 54 64 30 98", "none", sw=4, stroke=v))
    p.append(path("M 98 30 Q 74 64 98 98", "none", sw=4, stroke=v))
    for y in (40, 54, 68, 82):
        p.append(line(34, y, 46, y + 4, v))
        p.append(line(94, y, 82, y + 4, v))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 4 softball-bat
def softball_bat():
    o, os_, ol = FAM["laranja"]
    p = []
    # taco redondo na diagonal: barril largo em cima, cabo fino embaixo
    p.append(thick_poly((36, 16), (94, 100), 26, 12, o))
    # sombra lateral do barril
    p.append(line(30, 26, 62, 78, os_, sw=4))
    # luz no barril
    p.append(line(40, 24, 52, 44, ol, sw=6))
    # pomo do cabo
    p.append(circ(96, 103, 8, os_))
    # grip do cabo
    p.append(line(80, 82, 88, 76, OUTLINE, sw=4))
    p.append(line(86, 90, 94, 84, OUTLINE, sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 5 cricket-bat
def cricket_bat():
    o, os_, ol = FAM["laranja"]
    p = []
    # lamina larga e chata na diagonal + cabo fino
    p.append(thick_poly((28, 18), (66, 68), 36, 36, FAM["amarelo"][2]))
    p.append(thick_poly((66, 68), (100, 102), 13, 13, o))
    # borda da lamina
    p.append(line(40, 24, 74, 66, os_, sw=4))
    # luz na lamina
    p.append(line(34, 30, 46, 46, WHITE, sw=6))
    # grip do cabo
    p.append(line(76, 76, 84, 70, OUTLINE, sw=4))
    p.append(line(84, 84, 92, 78, OUTLINE, sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 6 cricket-ball
def cricket_ball():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += ball(64, 64, 50, v, vs, vl)
    # costura unica curva com pontos brancos (costura do cricket)
    p.append(path("M 20 48 Q 64 68 108 48", "none", sw=4, stroke=WHITE))
    p.append(path("M 20 58 Q 64 78 108 58", "none", sw=4, stroke=WHITE))
    for x in (34, 48, 62, 76, 90):
        p.append(line(x, 46, x + 3, 60, WHITE, sw=4))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 7 hockey
def hockey():
    c, cs, cl = FAM["ciano"]
    p = []
    # tacos cruzados
    p.append(double_path("M 24 18 L 92 96", NEUTRAL_MID, w=12))
    p.append(double_path("M 104 18 L 36 96", FAM["laranja"][0], w=12))
    # laminas dos tacos
    p.append(polygon("88,92 112,92 112,104 88,104", FAM["laranja"][0]))
    p.append(polygon("16,92 40,92 40,104 16,104", NEUTRAL_MID))
    # disco (puck) no centro embaixo
    p.append(path_fill("M 40 96 A 24 10 0 0 0 88 96 L 88 104 A 24 10 0 0 1 40 104 Z", OUTLINE))
    p.append(path("M 40 96 A 24 10 0 0 0 88 96 L 88 104 A 24 10 0 0 1 40 104 Z", "none"))
    p.append(path_fill("M 40 96 A 24 10 0 0 0 88 96 A 24 10 0 0 0 40 96 Z", NEUTRAL_DARK))
    p.append(path("M 40 96 A 24 10 0 0 0 88 96 A 24 10 0 0 0 40 96 Z", "none", sw=4))
    p.append(sp(64, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 8 hockey-puck
def hockey_puck():
    p = []
    # disco visto de lado: corpo escuro + face superior cinza
    p.append(path_fill("M 18 70 A 46 20 0 0 0 110 70 L 110 88 A 46 20 0 0 1 18 88 Z", OUTLINE))
    p.append(path("M 18 70 A 46 20 0 0 0 110 70 L 110 88 A 46 20 0 0 1 18 88 Z", "none"))
    p.append(path_fill("M 18 70 A 46 20 0 0 0 110 70 A 46 20 0 0 0 18 70 Z", NEUTRAL_DARK))
    p.append(path("M 18 70 A 46 20 0 0 0 110 70 A 46 20 0 0 0 18 70 Z", "none", sw=4))
    # faixa branca na face superior
    p.append(path("M 30 70 Q 64 82 98 70", "none", sw=4, stroke=WHITE))
    # luz no canto superior esquerdo
    p.append(light_line(30, 60, 44, 54, NEUTRAL_LIGHT, sw=8))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 9 ice-hockey
def ice_hockey():
    c, cs, cl = FAM["ciano"]
    p = []
    # taco na diagonal
    p.append(double_path("M 94 14 L 60 86", NEUTRAL_MID, w=12))
    # lamina
    p.append(polygon("56,84 94,84 94,98 56,98", FAM["laranja"][0]))
    # disco na frente da lamina
    p.append(path_fill("M 70 100 A 18 8 0 0 0 106 100 L 106 106 A 18 8 0 0 1 70 106 Z", OUTLINE))
    p.append(path_fill("M 70 100 A 18 8 0 0 0 106 100 A 18 8 0 0 0 70 100 Z", NEUTRAL_DARK))
    p.append(path("M 70 100 A 18 8 0 0 0 106 100 A 18 8 0 0 0 70 100 Z", "none", sw=4))
    # linhas de gelo embaixo
    p.append(path("M 14 116 Q 30 111 46 116 T 78 116 T 110 116", "none", sw=4, stroke=c))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 field-hockey
def field_hockey():
    o, os_, ol = FAM["laranja"]
    p = []
    # taco com cabeca em gancho (J) na diagonal
    p.append(double_path("M 38 14 L 72 82", NEUTRAL_MID, w=12))
    p.append(double_path("M 72 82 Q 98 84 104 102", o, w=14))
    # bola branca junto ao gancho
    p.append(circ_fill(100, 106, 12, WHITE))
    p.append(circ(100, 106, 12, "none", sw=4))
    p.append(light_line(94, 102, 98, 99, NEUTRAL_LIGHT, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 lacrosse
def lacrosse():
    o, os_, ol = FAM["laranja"]
    p = []
    # cabo na diagonal
    p.append(double_path("M 28 112 L 72 46", o, w=12))
    # cabeca com rede (triangulo arredondado) + bola dentro
    p.append(polygon("70,48 100,12 118,44", NEUTRAL_LIGHT))
    p.append(circ_fill(96, 32, 10, WHITE))
    p.append(circ(96, 32, 10, "none", sw=4))
    # malha da rede
    p.append(line(84, 40, 104, 22, OUTLINE, sw=4))
    p.append(line(92, 46, 110, 30, OUTLINE, sw=4))
    p.append(line(78, 30, 108, 40, OUTLINE, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 12 lacrosse-stick
def lacrosse_stick():
    o, os_, ol = FAM["laranja"]
    p = []
    # cabo na diagonal
    p.append(double_path("M 32 112 L 64 58", o, w=12))
    # cabeca maior com rede
    p.append(polygon("62,60 94,12 120,46", NEUTRAL_LIGHT))
    # malha: linhas cruzadas dentro da cabeca
    p.append(line(76, 50, 100, 20, OUTLINE, sw=4))
    p.append(line(86, 54, 108, 26, OUTLINE, sw=4))
    p.append(line(72, 34, 106, 44, OUTLINE, sw=4))
    p.append(line(78, 48, 112, 34, OUTLINE, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 polo
def polo():
    o, os_, ol = FAM["laranja"]
    p = []
    # taco (mallet) na diagonal
    p.append(double_path("M 34 16 L 82 90", NEUTRAL_MID, w=9))
    # cabeca cilindrica horizontal
    p.append(rect(70, 88, 42, 18, 9, o))
    p.append(rect_fill(70, 97, 42, 9, 9, os_))
    p.append(line(78, 92, 100, 92, ol, sw=5))
    # bola branca embaixo a esquerda
    p.append(circ_fill(38, 106, 13, WHITE))
    p.append(circ(38, 106, 13, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 14 polo-mallet
def polo_mallet():
    o, os_, ol = FAM["laranja"]
    p = []
    # cabo longo na diagonal
    p.append(double_path("M 42 14 L 88 94", NEUTRAL_MID, w=10))
    # cabeca cilindrica maior
    p.append(rect(64, 90, 48, 22, 11, o))
    p.append(rect_fill(64, 101, 48, 11, 11, os_))
    p.append(line(72, 95, 102, 95, ol, sw=6))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 bocce
def bocce():
    g, gs, gl = FAM["verde"]
    p = []
    # bola grande verde com anel branco
    p += ball(56, 62, 44, g, gs, gl)
    p.append(circ(56, 62, 22, "none", sw=4, stroke=WHITE))
    p.append(circ_fill(56, 62, 6, WHITE))
    # pallino (bolinha branca) ao lado
    p.append(circ_fill(104, 100, 13, WHITE))
    p.append(circ(104, 100, 13, "none", sw=4))
    p.append(sp(112, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 16 bocce-ball
def bocce_ball():
    g, gs, gl = FAM["verde"]
    p = []
    p += ball(64, 64, 50, g, gs, gl)
    # dois aneis brancos concentricos
    p.append(circ(64, 64, 28, "none", sw=4, stroke=WHITE))
    p.append(circ_fill(64, 64, 8, WHITE))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 17 petanque
def petanque():
    p = []
    p += ball(64, 64, 50, NEUTRAL_MID, NEUTRAL_DARK, WHITE)
    # ranhura curva metalica
    p.append(path("M 24 44 Q 64 64 104 44", "none", sw=4, stroke=NEUTRAL_DARK))
    # covinhas (pontos) da boule
    for x, y in ((44, 52), (64, 44), (84, 52), (48, 78), (68, 86), (86, 76), (64, 66)):
        p.append(circ_fill(x, y, 4, NEUTRAL_DARK))
    p.append(sp(112, 20, 7))
    return "".join(p)

# ---------------------------------------------------------------- 18 shuffleboard
def shuffleboard():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    # taco longo na diagonal com garfo na ponta
    p.append(double_path("M 26 108 L 100 26", o, w=11))
    p.append(line(100, 26, 114, 12, OUTLINE, sw=5))
    p.append(line(100, 26, 112, 36, OUTLINE, sw=5))
    # disco vermelho embaixo
    p.append(path_fill("M 20 94 A 22 11 0 0 0 64 94 L 64 103 A 22 11 0 0 1 20 103 Z", vs))
    p.append(path_fill("M 20 94 A 22 11 0 0 0 64 94 A 22 11 0 0 0 20 94 Z", v))
    p.append(path("M 20 94 A 22 11 0 0 0 64 94 A 22 11 0 0 0 20 94 Z", "none", sw=4))
    p.append(path("M 20 94 A 22 11 0 0 0 64 94 L 64 103 A 22 11 0 0 1 20 103 Z", "none", sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 croquet
def croquet():
    b, bs, bl = FAM["azul"]
    v, vs, vl = FAM["vermelho"]
    p = []
    # aro (wicket) em U invertido
    p.append(path("M 84 78 L 84 62 Q 94 52 104 62 L 104 78", "none", sw=4, stroke=OUTLINE))
    # taco na diagonal
    p.append(double_path("M 28 18 L 58 82", NEUTRAL_MID, w=9))
    # cabeca do taco
    p.append(rect(42, 78, 38, 18, 9, b))
    p.append(rect_fill(42, 87, 38, 9, 9, bs))
    p.append(line(48, 82, 70, 82, bl, sw=5))
    # bola vermelha
    p.append(circ_fill(94, 98, 14, v))
    p.append(circ(94, 98, 14, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 20 croquet-mallet
def croquet_mallet():
    b, bs, bl = FAM["azul"]
    p = []
    # cabo vertical
    p.append(double_path("M 64 14 L 64 76", NEUTRAL_MID, w=10))
    # cabeca cilindrica larga
    p.append(rect(26, 74, 76, 24, 12, b))
    p.append(rect_fill(26, 86, 76, 12, 12, bs))
    p.append(line(34, 80, 90, 80, bl, sw=6))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 ping-pong
def ping_pong():
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    p = []
    # raquete redonda vermelha
    p += ball(56, 58, 40, v, vs, vl)
    p.append(circ(56, 58, 30, "none", sw=4, stroke=WHITE))
    # cabo na diagonal
    p.append(thick_poly((72, 88), (98, 112), 20, 20, o))
    p.append(line(80, 92, 88, 100, os_, sw=4))
    # bolinha branca em cima a direita
    p.append(circ_fill(100, 24, 13, WHITE))
    p.append(circ(100, 24, 13, "none", sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 ping-pong-table
def ping_pong_table():
    b, bs, bl = FAM["azul"]
    p = []
    # rede no meio
    p.append(rect(58, 36, 12, 22, 4, WHITE, sw=4))
    p.append(line(58, 47, 70, 47, OUTLINE, sw=4))
    # tampo da mesa
    p.append(rect(12, 56, 104, 14, 6, b))
    p.append(rect_fill(12, 63, 104, 7, 6, bs))
    p.append(line(20, 60, 52, 60, bl, sw=5))
    # pernas
    p.append(rect(22, 70, 10, 40, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(96, 70, 10, 40, 4, NEUTRAL_DARK, sw=4))
    # bolinha sobre a mesa
    p.append(circ_fill(92, 44, 9, WHITE))
    p.append(circ(92, 44, 9, "none", sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 23 foosball
def foosball():
    g, gs, gl = FAM["verde"]
    v = FAM["vermelho"][0]
    b = FAM["azul"][0]
    p = []
    # mesa: campo verde com borda
    p.append(rect(14, 34, 100, 64, 8, g))
    p.append(rect_fill(14, 82, 100, 16, 8, gs))
    p.append(line(22, 40, 50, 40, gl, sw=5))
    # varas (hastes) horizontais
    p.append(double_line(14, 52, 114, 52, NEUTRAL_MID, w=6))
    p.append(double_line(14, 78, 114, 78, NEUTRAL_MID, w=6))
    # jogadores nas varas
    p.append(rect(30, 44, 10, 18, 4, v, sw=4))
    p.append(rect(72, 44, 10, 18, 4, b, sw=4))
    p.append(rect(52, 70, 10, 18, 4, b, sw=4))
    p.append(rect(90, 70, 10, 18, 4, v, sw=4))
    # bolinha no centro
    p.append(circ_fill(62, 65, 6, WHITE))
    # pernas da mesa
    p.append(rect(20, 98, 10, 16, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(98, 98, 10, 16, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- lista + save
# cricket e hockey-stick ja existem em source/svg/ (trabalhador anterior):
# sem funcao aqui; save() os pula sem sobrescrever.
FUNCS = {
    "dodgeball": dodgeball, "kickball": kickball, "softball": softball,
    "softball-bat": softball_bat, "cricket-bat": cricket_bat,
    "cricket-ball": cricket_ball, "hockey": hockey, "hockey-puck": hockey_puck,
    "ice-hockey": ice_hockey, "field-hockey": field_hockey,
    "lacrosse": lacrosse, "lacrosse-stick": lacrosse_stick,
    "polo": polo, "polo-mallet": polo_mallet, "bocce": bocce,
    "bocce-ball": bocce_ball, "petanque": petanque,
    "shuffleboard": shuffleboard, "croquet": croquet,
    "croquet-mallet": croquet_mallet, "ping-pong": ping_pong,
    "ping-pong-table": ping_pong_table, "foosball": foosball,
}
NAMES = ["dodgeball", "kickball", "softball", "softball-bat", "cricket",
         "cricket-bat", "cricket-ball", "hockey", "hockey-stick",
         "hockey-puck", "ice-hockey", "field-hockey", "lacrosse",
         "lacrosse-stick", "polo", "polo-mallet", "bocce", "bocce-ball",
         "petanque", "shuffleboard", "croquet", "croquet-mallet",
         "ping-pong", "ping-pong-table", "foosball"]

def save():
    for n in NAMES:
        p = os.path.join(OUT, n + ".svg")
        if os.path.exists(p):
            print(n, "PULADO (ja existe, nao sobrescrito)")
            continue
        with open(p, "w", encoding="utf-8") as f:
            f.write(svg_wrap(FUNCS[n](), n))
        print(n, os.path.getsize(p), "bytes")

if __name__ == "__main__":
    save()
