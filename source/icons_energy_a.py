#!/usr/bin/env python3
"""ICONOTECA — Expansão 2, ENERGIA E SUSTENTABILIDADE, metade A (25 ícones).
Estilo Lineal Color (kit do Pacote 1): contorno #1B2433 sw=6, detalhes sw=4,
paleta fechada, objeto apertado 100-112, 1 faísca amarela por ícone.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
ATENÇÃO: windmill.svg já existe (outra expansão) -> este lote grava
o moinho como windmill-energy.svg e nunca sobrescreve arquivos alheios.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

# nomes deste lote (nossos: podem ser regravados). Qualquer outro .svg
# preexistente em source/svg/ nunca é sobrescrito: ganha sufixo -energy.
OWN_NAMES = {"solar-panel", "solar-cell", "wind-turbine", "windmill-energy",
    "hydro-power", "dam", "geothermal", "battery-storage", "battery-charge",
    "battery-full", "battery-low", "plug-socket", "power-plug", "power-line",
    "power-tower", "transformer", "generator", "fuel", "fuel-pump",
    "gas-station", "oil-barrel", "oil-drop", "coal", "nuclear", "nuclear-plant"}
PRE_EXISTING = set()
for _f in os.listdir(OUT):
    if _f.endswith(".svg") and _f[:-4] not in OWN_NAMES:
        PRE_EXISTING.add(_f[:-4])

def save(name, inner):
    if name in PRE_EXISTING:
        alt = name + "-energy"
        print(f"COLISAO: {name}.svg ja existe (outra expansao); gravando {alt}.svg")
        name = alt
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

def sp(cx=104, cy=20, s=7):
    return spark(cx, cy, s)

def ground(y=112):
    return line(14, y, 114, y, OUTLINE, sw=6)

def ell(cx, cy, rx, ry, fill, sw=6, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

# ------------------------------------------------------- 1 solar-panel
def solar_panel():
    az, az_s, az_l = FAM["azul"]
    am = FAM["amarelo"]
    p = []
    # pernas + pés (atrás do painel)
    p.append(line(48, 79, 40, 108, OUTLINE, sw=6))
    p.append(line(92, 71, 100, 108, OUTLINE, sw=6))
    p.append(rect(32, 106, 16, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(92, 106, 16, 8, 4, NEUTRAL_DARK, sw=4))
    # painel inclinado
    pts = "14,34 96,18 114,66 32,82"
    p.append(polygon(pts, az))
    p.append(polygon("24,60 106,43 114,66 32,82", az_s, sw=0, stroke=None))
    p.append(light_line(22, 32, 44, 28, az_l, sw=8))
    p.append(polygon(pts, "none"))
    # grade da célula
    p.append(line(41, 29, 59, 77, OUTLINE))
    p.append(line(69, 23, 87, 71, OUTLINE))
    p.append(line(20, 50, 102, 34, OUTLINE))
    p.append(line(26, 66, 108, 50, OUTLINE))
    # sol no canto
    p.append(circ(20, 19, 7, am[0]))
    p.append(sp(110, 17, 6))
    return "".join(p)

# ------------------------------------------------------- 2 solar-cell
def solar_cell():
    az, az_s, az_l = FAM["azul"]
    am = FAM["amarelo"]
    p = []
    p.append(rect(14, 14, 100, 100, 8, az))
    p.append(path_fill("M 14 80 H 114 V 106 Q 114 114 106 114 H 22 Q 14 114 14 106 Z", az_s))
    p.append(light_line(24, 28, 40, 22, az_l, sw=8))
    p.append(rect(14, 14, 100, 100, 8, "none"))
    p.append(line(47, 14, 47, 114, OUTLINE))
    p.append(line(80, 14, 80, 114, OUTLINE))
    p.append(line(14, 47, 114, 47, OUTLINE))
    p.append(line(14, 80, 114, 80, OUTLINE))
    p.append(circ(64, 64, 10, am[0]))
    p.append(sp(106, 20, 6))
    return "".join(p)

# ------------------------------------------------------- 3 wind-turbine
def wind_turbine():
    ci = FAM["ciano"]
    am = FAM["amarelo"]
    p = []
    p.append(ground())
    # pás (atrás do cubo)
    p.append(polygon("60,44 64,12 68,44", ci[0]))
    p.append(polygon("58,48 16,66 62,54", ci[0]))
    p.append(polygon("70,48 112,66 66,54", ci[0]))
    # torre
    p.append(polygon("58,54 70,54 76,112 52,112", WHITE))
    p.append(polygon("64,54 70,54 76,112 64,112", NEUTRAL_MID, sw=0, stroke=None))
    p.append(polygon("58,54 70,54 76,112 52,112", "none"))
    p.append(rect(40, 106, 48, 8, 4, NEUTRAL_DARK, sw=4))
    # cubo
    p.append(circ(64, 46, 10, am[0]))
    p.append(sp(106, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 4 windmill-energy
def windmill_energy():
    oj = FAM["laranja"]; oj_s = oj[1]; oj_l = oj[2]
    vm = FAM["vermelho"]
    rx = FAM["roxo"]
    p = []
    p.append(ground())
    # torre
    p.append(polygon("26,62 102,62 110,112 18,112", oj[0]))
    p.append(polygon("64,62 102,62 110,112 64,112", oj_s, sw=0, stroke=None))
    p.append(light_line(30, 72, 36, 92, oj_l, sw=8))
    p.append(polygon("26,62 102,62 110,112 18,112", "none"))
    # telhado
    p.append(polygon("22,62 64,34 106,62", vm[0]))
    # porta + janela
    p.append(rect(56, 88, 16, 24, 6, rx[1], sw=4))
    p.append(circ(64, 74, 5, WHITE, sw=4))
    # pás (velas brancas, 4 braços)
    for (x2, y2) in [(30, 24), (98, 24), (30, 76), (98, 76)]:
        p.append(double_line(64, 50, x2, y2, NEUTRAL_LIGHT, w=10, ow=20))
    p.append(circ(64, 50, 8, FAM["amarelo"][0]))
    p.append(sp(108, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 5 hydro-power
def hydro_power():
    az, az_s, az_l = FAM["azul"]
    ci = FAM["ciano"]
    p = []
    # reservatório
    p.append(rect(16, 14, 96, 26, 6, az))
    p.append(light_line(24, 22, 44, 18, az_l, sw=8))
    p.append(rect(16, 14, 96, 26, 6, "none"))
    # barragem
    p.append(polygon("20,40 108,40 100,96 28,96", NEUTRAL_MID))
    p.append(polygon("64,40 108,40 100,96 64,96", NEUTRAL_DARK, sw=0, stroke=None))
    p.append(polygon("20,40 108,40 100,96 28,96", "none"))
    p.append(line(44, 42, 42, 94, OUTLINE))
    p.append(line(84, 42, 86, 94, OUTLINE))
    # turbina
    p.append(circ(64, 66, 16, ci[0]))
    p.append(line(64, 66, 64, 52, OUTLINE))
    p.append(line(64, 66, 52, 73, OUTLINE))
    p.append(line(64, 66, 76, 73, OUTLINE))
    p.append(circ_fill(64, 66, 4, OUTLINE))
    # jatos + lago
    p.append(double_path("M 30 96 Q 26 104 34 108", ci[0], w=8, ow=16))
    p.append(double_path("M 98 96 Q 102 104 94 108", ci[0], w=8, ow=16))
    p.append(ell(64, 106, 44, 8, az))
    p.append(sp(110, 52, 6))
    return "".join(p)

# ------------------------------------------------------- 6 dam
def dam():
    az, az_s, az_l = FAM["azul"]
    ci = FAM["ciano"]
    p = []
    # água do reservatório
    p.append(rect(14, 14, 100, 32, 8, az))
    p.append(path("M 20 30 Q 28 24 36 30 T 52 30 T 68 30 T 84 30 T 100 30", "none", sw=4, stroke=WHITE))
    p.append(rect(14, 14, 100, 32, 8, "none"))
    # parede da barragem
    p.append(path("M 18 44 Q 64 34 110 44 L 106 110 L 22 110 Z", NEUTRAL_MID))
    p.append(path("M 64 38 Q 88 40 110 44 L 106 110 L 64 110 Z", NEUTRAL_DARK, sw=0, stroke=None))
    p.append(light_line(26, 50, 40, 46, NEUTRAL_LIGHT, sw=8))
    p.append(path("M 18 44 Q 64 34 110 44 L 106 110 L 22 110 Z", "none"))
    # comportas
    p.append(line(44, 44, 42, 110, OUTLINE))
    p.append(line(64, 40, 64, 110, OUTLINE))
    p.append(line(84, 44, 86, 110, OUTLINE))
    # vertedouro + água embaixo
    p.append(rect(38, 80, 10, 30, 4, ci[0], sw=4))
    p.append(rect(80, 80, 10, 30, 4, ci[0], sw=4))
    p.append(rect(20, 104, 88, 10, 5, az, sw=4))
    p.append(sp(108, 22, 6))
    return "".join(p)

# ------------------------------------------------------- 7 geothermal
def geothermal():
    oj = FAM["laranja"]; oj_s = oj[1]; oj_l = oj[2]
    ci = FAM["ciano"]
    p = []
    # vapor (atrás do solo)
    p.append(double_path("M 44 76 C 36 64 52 58 44 46 C 40 40 44 34 48 28", WHITE, w=8, ow=16))
    p.append(double_path("M 64 76 C 56 64 72 58 64 46 C 60 40 64 34 66 28 C 67 24 66 20 64 16", WHITE, w=8, ow=16))
    p.append(double_path("M 84 76 C 92 64 76 58 84 46 C 88 40 84 34 80 28", WHITE, w=8, ow=16))
    # solo
    p.append(path("M 14 96 Q 30 78 64 80 Q 98 78 114 96 L 114 112 L 14 112 Z", oj[0]))
    p.append(path("M 14 104 Q 64 100 114 104 L 114 112 L 14 112 Z", oj_s, sw=0, stroke=None))
    p.append(path("M 14 96 Q 30 78 64 80 Q 98 78 114 96 L 114 112 L 14 112 Z", "none"))
    # piscina quente
    p.append(ell(64, 88, 30, 10, ci[0]))
    p.append(path("M 44 88 Q 54 82 64 88 T 84 88", "none", sw=4, stroke=WHITE))
    # pedras
    p.append(circ(28, 100, 6, NEUTRAL_DARK, sw=4))
    p.append(circ(100, 100, 6, NEUTRAL_DARK, sw=4))
    p.append(sp(108, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 8 battery-storage
def battery_storage():
    vd = FAM["verde"]; vd_s = vd[1]; vd_l = vd[2]
    am = FAM["amarelo"]
    p = []
    # pés
    p.append(rect(24, 92, 20, 22, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(84, 92, 20, 22, 4, NEUTRAL_DARK, sw=4))
    # corpo
    p.append(rect(14, 36, 100, 56, 10, vd[0]))
    p.append(path_fill("M 14 70 H 114 V 82 Q 114 92 104 92 H 24 Q 14 92 14 82 Z", vd_s))
    p.append(light_line(22, 44, 42, 40, vd_l, sw=8))
    p.append(rect(14, 36, 100, 56, 10, "none"))
    # terminal
    p.append(rect(110, 56, 8, 16, 3, NEUTRAL_DARK, sw=4))
    # divisórias das células
    p.append(line(47, 36, 47, 92, OUTLINE))
    p.append(line(80, 36, 80, 92, OUTLINE))
    # raio
    p.append(polygon("70,44 52,66 64,66 58,84 78,62 66,62", am[0], sw=4))
    p.append(sp(106, 20, 6))
    return "".join(p)

# ------------------------------------------------------- 9 battery-charge
def battery_charge():
    vd = FAM["verde"]; vd_s = vd[1]; vd_l = vd[2]
    am = FAM["amarelo"]
    p = []
    # raios de carga acima
    p.append(line(36, 12, 36, 24, am[1], sw=5))
    p.append(line(92, 12, 92, 24, am[1], sw=5))
    # bateria
    p.append(rect(16, 40, 88, 40, 8, WHITE))
    p.append(rect_fill(20, 44, 48, 32, 6, vd[0]))
    p.append(rect_fill(20, 72, 48, 8, 4, vd_s))
    p.append(light_line(24, 50, 36, 48, vd_l, sw=8))
    p.append(rect(16, 40, 88, 40, 8, "none"))
    p.append(rect(104, 54, 12, 12, 3, NEUTRAL_DARK, sw=4))
    # raio atravessando a borda da carga
    p.append(polygon("72,44 58,62 66,62 62,76 78,58 70,58", am[0], sw=4))
    p.append(line(86, 44, 86, 76, OUTLINE))
    # pernas + chão
    p.append(line(32, 80, 28, 108, OUTLINE, sw=6))
    p.append(line(96, 80, 100, 108, OUTLINE, sw=6))
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    p.append(sp(106, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 10 battery-full
def battery_full():
    vd = FAM["verde"]; vd_s = vd[1]; vd_l = vd[2]
    am = FAM["amarelo"]
    p = []
    # barras de nível cheio acima
    p.append(rect(24, 22, 10, 14, 3, vd[0], sw=4))
    p.append(rect(40, 18, 10, 18, 3, vd[0], sw=4))
    p.append(rect(56, 14, 10, 22, 3, vd[0], sw=4))
    p.append(rect(72, 10, 10, 26, 3, vd[0], sw=4))
    # bateria cheia
    p.append(rect(16, 44, 88, 40, 8, vd[0]))
    p.append(path_fill("M 16 68 H 104 V 76 Q 104 84 96 84 H 24 Q 16 84 16 76 Z", vd_s))
    p.append(light_line(24, 52, 40, 50, vd_l, sw=8))
    p.append(rect(16, 44, 88, 40, 8, "none"))
    p.append(rect(104, 58, 12, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(line(45, 44, 45, 84, OUTLINE))
    p.append(line(74, 44, 74, 84, OUTLINE))
    # raio pequeno no centro
    p.append(polygon("68,50 58,64 64,64 60,76 72,62 66,62", am[0], sw=4))
    # pernas + chão
    p.append(line(32, 84, 28, 108, OUTLINE, sw=6))
    p.append(line(96, 84, 100, 108, OUTLINE, sw=6))
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    p.append(sp(106, 20, 6))
    return "".join(p)

# ------------------------------------------------------- 11 battery-low
def battery_low():
    vm = FAM["vermelho"]
    am = FAM["amarelo"]
    p = []
    # triângulo de alerta acima
    p.append(polygon("64,10 80,34 48,34", am[0], sw=4))
    p.append(line(64, 16, 64, 26, OUTLINE))
    p.append(circ_fill(64, 30, 3, OUTLINE))
    # bateria quase vazia
    p.append(rect(16, 44, 88, 40, 8, WHITE))
    p.append(rect_fill(20, 48, 20, 32, 6, vm[0]))
    p.append(rect_fill(20, 72, 20, 8, 4, vm[1]))
    p.append(rect(16, 44, 88, 40, 8, "none"))
    p.append(rect(104, 58, 12, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(line(56, 48, 56, 80, OUTLINE))
    p.append(line(84, 48, 84, 80, OUTLINE))
    # pernas + chão
    p.append(line(32, 84, 28, 108, OUTLINE, sw=6))
    p.append(line(96, 84, 100, 108, OUTLINE, sw=6))
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    p.append(sp(106, 20, 6))
    return "".join(p)

# ------------------------------------------------------- 12 plug-socket
def plug_socket():
    p = []
    p.append(rect(14, 12, 100, 104, 12, WHITE))
    p.append(path_fill("M 14 92 H 114 V 104 Q 114 116 104 116 H 24 Q 14 116 14 106 Z", NEUTRAL_MID))
    p.append(rect(14, 12, 100, 104, 12, "none"))
    # tomada interna
    p.append(rect(36, 32, 56, 56, 10, NEUTRAL_MID))
    p.append(circ(54, 54, 8, OUTLINE))
    p.append(circ(74, 54, 8, OUTLINE))
    p.append(rect(58, 70, 12, 8, 4, OUTLINE, sw=4))
    # parafusos dos cantos
    for (x, y) in [(22, 20), (106, 20), (22, 108), (106, 108)]:
        p.append(circ_fill(x, y, 3, NEUTRAL_DARK))
    p.append(sp(104, 24, 6))
    return "".join(p)

# ------------------------------------------------------- 13 power-plug
def power_plug():
    az = FAM["azul"]; az_s = az[1]; az_l = az[2]
    p = []
    # linhas de energia à esquerda
    p.append(line(16, 64, 26, 64, FAM["amarelo"][0], sw=5))
    p.append(line(14, 78, 24, 78, FAM["amarelo"][0], sw=5))
    p.append(line(16, 92, 26, 92, FAM["amarelo"][0], sw=5))
    # pinos
    p.append(rect(36, 20, 10, 36, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(82, 20, 10, 36, 4, NEUTRAL_DARK, sw=4))
    # corpo do plugue
    p.append(rect(28, 56, 72, 44, 10, az[0]))
    p.append(path_fill("M 28 80 H 100 V 90 Q 100 100 90 100 H 38 Q 28 100 28 90 Z", az_s))
    p.append(light_line(36, 64, 52, 62, az_l, sw=8))
    p.append(rect(28, 56, 72, 44, 10, "none"))
    p.append(line(52, 60, 52, 96, OUTLINE))
    p.append(line(76, 60, 76, 96, OUTLINE))
    # cabo
    p.append(double_path("M 88 100 C 98 110 104 110 112 112", NEUTRAL_DARK, w=8, ow=16))
    p.append(sp(110, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 14 power-line
def power_line():
    ci = FAM["ciano"]
    p = []
    p.append(ground())
    # postes
    p.append(rect(26, 20, 8, 92, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(94, 20, 8, 92, 4, NEUTRAL_DARK, sw=4))
    # travessas
    p.append(rect(16, 28, 28, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(84, 28, 28, 8, 4, NEUTRAL_DARK, sw=4))
    # isoladores
    for (x, y) in [(20, 40), (40, 40), (88, 40), (108, 40)]:
        p.append(circ_fill(x, y, 4, ci[0]))
    # fios
    p.append(line(16, 32, 112, 32, OUTLINE))
    p.append(path("M 20 40 Q 64 64 108 40", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 40 40 Q 64 58 88 40", "none", sw=4, stroke=OUTLINE))
    p.append(sp(64, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 15 power-tower
def power_tower():
    ci = FAM["ciano"]
    p = []
    # estrutura triangular
    p.append(path("M 64 12 L 44 112 L 84 112 Z", NEUTRAL_LIGHT))
    p.append(path("M 64 12 L 84 112 L 64 112 Z", NEUTRAL_MID, sw=0, stroke=None))
    p.append(path("M 64 12 L 44 112 L 84 112 Z", "none"))
    # travessas
    p.append(rect(14, 30, 100, 10, 5, NEUTRAL_DARK, sw=4))
    p.append(rect(28, 52, 72, 8, 4, NEUTRAL_DARK, sw=4))
    # isoladores pendurados
    p.append(rect(22, 40, 6, 12, 3, ci[0], sw=4))
    p.append(rect(102, 40, 6, 12, 3, ci[0], sw=4))
    # treliça interna
    p.append(line(50, 72, 78, 72, OUTLINE))
    p.append(line(46, 92, 82, 92, OUTLINE))
    p.append(line(56, 62, 72, 90, OUTLINE))
    p.append(line(72, 62, 56, 90, OUTLINE))
    # pés
    p.append(rect(38, 106, 12, 6, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(78, 106, 12, 6, 3, NEUTRAL_DARK, sw=4))
    p.append(sp(108, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 16 transformer
def transformer():
    ci = FAM["ciano"]; ci_s = ci[1]; ci_l = ci[2]
    am = FAM["amarelo"]
    p = []
    # buchas no topo
    p.append(rect(40, 16, 10, 20, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(78, 16, 10, 20, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(36, 30, 18, 6, 3, ci[0], sw=4))
    p.append(rect(74, 30, 18, 6, 3, ci[0], sw=4))
    # corpo
    p.append(rect(24, 36, 80, 64, 8, ci[0]))
    p.append(path_fill("M 24 76 H 104 V 92 Q 104 100 96 100 H 32 Q 24 100 24 92 Z", ci_s))
    p.append(light_line(32, 44, 48, 40, ci_l, sw=8))
    p.append(rect(24, 36, 80, 64, 8, "none"))
    # aletas
    for x in (40, 56, 72, 88):
        p.append(line(x, 40, x, 96, OUTLINE))
    # raio
    p.append(polygon("68,48 56,64 64,64 60,78 74,62 66,62", am[0], sw=4))
    # base
    p.append(rect(14, 100, 100, 10, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(106, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 17 generator
def generator():
    oj = FAM["laranja"]; oj_s = oj[1]; oj_l = oj[2]
    p = []
    # alça
    p.append(rect(44, 12, 40, 10, 5, NEUTRAL_DARK, sw=4))
    p.append(rect(48, 22, 8, 12, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(72, 22, 8, 12, 3, NEUTRAL_DARK, sw=4))
    # corpo
    p.append(rect(20, 34, 88, 58, 10, oj[0]))
    p.append(path_fill("M 20 70 H 108 V 82 Q 108 92 98 92 H 30 Q 20 92 20 82 Z", oj_s))
    p.append(light_line(28, 42, 44, 38, oj_l, sw=8))
    p.append(rect(20, 34, 88, 58, 10, "none"))
    # painel de controle + escape
    p.append(rect(28, 42, 28, 24, 6, WHITE, sw=4))
    p.append(circ(42, 54, 5, OUTLINE, sw=4))
    p.append(rect(92, 40, 12, 16, 3, NEUTRAL_DARK, sw=4))
    # rodas + chão
    p.append(circ(34, 100, 9, NEUTRAL_DARK))
    p.append(circ(94, 100, 9, NEUTRAL_DARK))
    p.append(circ_fill(34, 100, 3, WHITE))
    p.append(circ_fill(94, 100, 3, WHITE))
    p.append(line(14, 112, 114, 112, OUTLINE, sw=6))
    p.append(sp(108, 18, 6))
    return "".join(p)

# ------------------------------------------------------- 18 fuel
def fuel():
    vm = FAM["vermelho"]; vm_s = vm[1]; vm_l = vm[2]
    am = FAM["amarelo"]
    p = []
    # alça
    p.append(rect(36, 28, 32, 10, 5, NEUTRAL_DARK, sw=4))
    p.append(rect(40, 38, 8, 8, 3, NEUTRAL_DARK, sw=4))
    p.append(rect(60, 38, 8, 8, 3, NEUTRAL_DARK, sw=4))
    # bico
    p.append(polygon("76,46 92,28 100,34 86,54", am[0], sw=4))
    p.append(circ(98, 30, 5, OUTLINE, sw=4))
    # galão
    p.append(polygon("24,44 76,44 96,64 96,106 24,106", vm[0]))
    p.append(polygon("64,44 76,44 96,64 96,106 64,106", vm_s, sw=0, stroke=None))
    p.append(light_line(30, 52, 44, 50, vm_l, sw=8))
    p.append(polygon("24,44 76,44 96,64 96,106 24,106", "none"))
    # gota branca na frente
    p.append(path("M 50 62 C 58 74 62 80 62 86 A 12 12 0 1 1 38 86 C 38 80 42 74 50 62 Z", WHITE, sw=4))
    # pés + chão
    p.append(rect(30, 104, 16, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(76, 104, 16, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(line(14, 112, 114, 112, OUTLINE, sw=6))
    p.append(sp(110, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 19 fuel-pump
def fuel_pump():
    vm = FAM["vermelho"]; vm_s = vm[1]; vm_l = vm[2]
    vd = FAM["verde"]
    am = FAM["amarelo"]
    p = []
    # plaquinha à esquerda
    p.append(rect(12, 48, 14, 16, 3, am[0], sw=4))
    p.append(line(19, 64, 19, 108, OUTLINE, sw=5))
    # corpo da bomba
    p.append(rect(30, 20, 60, 88, 10, vm[0]))
    p.append(path_fill("M 30 76 H 90 V 98 Q 90 108 80 108 H 40 Q 30 108 30 98 Z", vm_s))
    p.append(light_line(38, 28, 54, 24, vm_l, sw=8))
    p.append(rect(30, 20, 60, 88, 10, "none"))
    # visor com barras
    p.append(rect(38, 30, 44, 24, 6, WHITE, sw=4))
    p.append(rect_fill(42, 44, 8, 6, 2, vd[0]))
    p.append(rect_fill(54, 40, 8, 10, 2, vd[0]))
    p.append(rect_fill(66, 36, 8, 14, 2, vd[0]))
    # mangueira + bico
    p.append(double_path("M 90 56 C 110 56 112 78 100 88", NEUTRAL_DARK, w=8, ow=16))
    p.append(rect(96, 86, 10, 16, 3, am[0], sw=4))
    # base
    p.append(rect(16, 106, 96, 8, 4, NEUTRAL_DARK, sw=4))
    p.append(sp(106, 18, 6))
    return "".join(p)

# ------------------------------------------------------- 20 gas-station
def gas_station():
    az = FAM["azul"]; az_s = az[1]; az_l = az[2]
    vm = FAM["vermelho"]
    am = FAM["amarelo"]
    p = []
    # cobertura
    p.append(rect(14, 12, 100, 24, 8, az[0]))
    p.append(path_fill("M 14 14 H 114 V 20 H 14 Z", az_s))
    p.append(light_line(22, 18, 40, 16, az_l, sw=8))
    p.append(rect(14, 12, 100, 24, 8, "none"))
    p.append(rect(14, 26, 100, 8, 4, am[0], sw=4))
    # pilares
    p.append(rect(24, 36, 10, 76, 4, NEUTRAL_DARK, sw=4))
    p.append(rect(94, 36, 10, 76, 4, NEUTRAL_DARK, sw=4))
    # bomba pequena
    p.append(rect(48, 56, 32, 56, 8, vm[0]))
    p.append(path_fill("M 48 92 H 80 V 104 Q 80 112 72 112 H 56 Q 48 112 48 104 Z", vm[1]))
    p.append(rect(48, 56, 32, 56, 8, "none"))
    p.append(rect(54, 62, 20, 12, 4, WHITE, sw=4))
    p.append(double_path("M 80 64 C 88 64 88 76 84 80", NEUTRAL_DARK, w=6, ow=12))
    # chão
    p.append(line(14, 112, 114, 112, OUTLINE, sw=6))
    p.append(sp(100, 26, 6))
    return "".join(p)

# ------------------------------------------------------- 21 oil-barrel
def oil_barrel():
    az = FAM["azul"]; az_s = az[1]; az_l = az[2]
    p = []
    p.append(ground())
    # corpo
    p.append(rect(28, 16, 72, 96, 8, az[0]))
    p.append(rect_fill(79, 20, 15, 88, 4, az_s))
    p.append(light_line(36, 26, 44, 42, az_l, sw=8))
    p.append(rect(28, 16, 72, 96, 8, "none"))
    # tampa elíptica
    p.append(ell(64, 18, 36, 7, az_s, sw=4))
    # cintas
    p.append(rect(28, 44, 72, 10, 5, NEUTRAL_DARK, sw=4))
    p.append(rect(28, 76, 72, 10, 5, NEUTRAL_DARK, sw=4))
    # gota branca na frente
    p.append(path("M 64 56 C 70 64 72 68 72 72 A 8 8 0 1 1 56 72 C 56 68 58 64 64 56 Z", WHITE, sw=4))
    p.append(sp(104, 18, 6))
    return "".join(p)

# ------------------------------------------------------- 22 oil-drop
def oil_drop():
    ci = FAM["ciano"]
    p = []
    # gotas pequenas laterais
    p.append(path("M 26 84 C 30 90 32 93 32 96 A 6 6 0 1 1 20 96 C 20 93 22 90 26 84 Z", ci[0], sw=4))
    p.append(path("M 102 84 C 106 90 108 93 108 96 A 6 6 0 1 1 96 96 C 96 93 98 90 102 84 Z", ci[0], sw=4))
    # gota grande
    p.append(path("M 64 12 C 86 42 98 60 98 78 A 34 34 0 1 1 30 78 C 30 60 42 42 64 12 Z", NEUTRAL_MID))
    p.append(shadow_cap_circle(64, 78, 34, 93, NEUTRAL_DARK))
    p.append(light_line(46, 52, 56, 40, WHITE, sw=8))
    p.append(path("M 64 12 C 86 42 98 60 98 78 A 34 34 0 1 1 30 78 C 30 60 42 42 64 12 Z", "none"))
    p.append(circ_fill(50, 66, 6, WHITE))
    # ondulação
    p.append(ell(64, 110, 50, 7, "none", sw=4))
    p.append(ell(64, 110, 34, 5, "none", sw=4))
    p.append(sp(104, 20, 6))
    return "".join(p)

# ------------------------------------------------------- 23 coal
def coal():
    p = []
    pts = "28,42 52,16 86,14 110,38 112,74 94,106 52,112 22,94 12,64"
    p.append(polygon(pts, NEUTRAL_DARK))
    p.append(polygon("12,64 22,94 52,112 94,106 112,74 100,74 84,96 50,100 28,84 22,66", NEUTRAL_MID, sw=0, stroke=None))
    p.append(light_line(36, 40, 50, 30, NEUTRAL_LIGHT, sw=8))
    p.append(polygon(pts, "none"))
    # facetas
    p.append(line(52, 16, 64, 60, OUTLINE))
    p.append(line(64, 60, 110, 38, OUTLINE))
    p.append(line(64, 60, 94, 106, OUTLINE))
    p.append(line(64, 60, 12, 64, OUTLINE))
    p.append(sp(106, 18, 6))
    return "".join(p)

# ------------------------------------------------------- 24 nuclear
def nuclear():
    am = FAM["amarelo"]
    vm = FAM["vermelho"]
    ci = FAM["ciano"]
    vd = FAM["verde"]
    p = []
    # órbitas
    p.append(ell(64, 64, 48, 18, "none", sw=4))
    p.append(ell(64, 64, 18, 48, "none", sw=4))
    p.append(circ(64, 64, 32, "none", sw=4))
    # núcleo
    p.append(circ(64, 64, 14, am[0]))
    p.append(circ_fill(64, 64, 5, am[1]))
    # elétrons
    p.append(circ(112, 64, 5, vm[0], sw=4))
    p.append(circ(64, 16, 5, ci[0], sw=4))
    p.append(circ(87, 87, 5, vd[0], sw=4))
    p.append(sp(106, 16, 6))
    return "".join(p)

# ------------------------------------------------------- 25 nuclear-plant
def nuclear_plant():
    az = FAM["azul"]
    p = []
    p.append(line(14, 110, 114, 110, OUTLINE, sw=6))
    # vapor
    p.append(double_path("M 54 28 C 48 22 56 18 52 16", WHITE, w=8, ow=16))
    p.append(double_path("M 62 28 C 62 22 58 18 62 16", WHITE, w=8, ow=16))
    p.append(double_path("M 70 28 C 76 22 68 18 72 16", WHITE, w=8, ow=16))
    # torre de resfriamento
    p.append(path("M 42 30 Q 36 66 46 108 L 82 108 Q 92 66 86 30 Z", NEUTRAL_LIGHT))
    p.append(path("M 66 32 Q 76 66 80 106 L 64 106 L 64 32 Z", NEUTRAL_MID, sw=0, stroke=None))
    p.append(light_line(48, 40, 52, 60, WHITE, sw=8))
    p.append(path("M 42 30 Q 36 66 46 108 L 82 108 Q 92 66 86 30 Z", "none"))
    p.append(ell(64, 30, 22, 7, NEUTRAL_MID, sw=4))
    # prédio anexo
    p.append(rect(88, 72, 20, 36, 6, az[0], sw=4))
    p.append(path_fill("M 88 72 A 10 7 0 0 1 108 72 Z", az[1]))
    p.append(rect_fill(94, 82, 8, 8, 2, WHITE))
    p.append(sp(108, 16, 6))
    return "".join(p)

ICONS = [
    ("solar-panel", solar_panel), ("solar-cell", solar_cell),
    ("wind-turbine", wind_turbine), ("windmill-energy", windmill_energy),
    ("hydro-power", hydro_power), ("dam", dam), ("geothermal", geothermal),
    ("battery-storage", battery_storage), ("battery-charge", battery_charge),
    ("battery-full", battery_full), ("battery-low", battery_low),
    ("plug-socket", plug_socket), ("power-plug", power_plug),
    ("power-line", power_line), ("power-tower", power_tower),
    ("transformer", transformer), ("generator", generator), ("fuel", fuel),
    ("fuel-pump", fuel_pump), ("gas-station", gas_station),
    ("oil-barrel", oil_barrel), ("oil-drop", oil_drop), ("coal", coal),
    ("nuclear", nuclear), ("nuclear-plant", nuclear_plant),
]

if __name__ == "__main__":
    assert len(ICONS) == 25, len(ICONS)
    for name, fn in ICONS:
        save(name, fn())
