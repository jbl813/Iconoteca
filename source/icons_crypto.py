#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de CRIPTOMOEDAS E FINANÇAS DIGITAIS
(Expansão 2, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Moedas ORIGINAIS com marcas abstratas (raio, losango, ondas, hexágono):
nenhum logotipo oficial de moeda, nenhum símbolo de marca.
"""
import math, os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    data = svg_wrap(inner, name)
    if os.path.exists(p):
        old = open(p, encoding="utf-8").read()
        if old == data:
            print(name, "já existe (idêntico), mantido")
            return
        p = os.path.join(OUT, name + "-crypto.svg")
        print(f"AVISO: {name}.svg já existia e era diferente -> gravado como {name}-crypto.svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(data)
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def ell(cx, cy, rx, ry, fill, sw=SW_MAIN, stroke=OUTLINE):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def ell_fill(cx, cy, rx, ry, fill):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def coin(cx, cy, r, base, shadow, light):
    """Moeda: base, sombra (calota inferior), luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx-r*0.55), round(cy-r*0.45), round(cx-r*0.2), round(cy-r*0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def bolt(cx, cy, s, fill, sw=6):
    """Raio abstrato centrado em (cx,cy); s = metade da altura aprox."""
    pts = [(cx-0.20*s, cy-0.90*s), (cx+0.55*s, cy-0.90*s), (cx+0.05*s, cy-0.05*s),
           (cx+0.45*s, cy-0.05*s), (cx-0.45*s, cy+0.90*s), (cx-0.05*s, cy+0.05*s),
           (cx-0.45*s, cy+0.05*s)]
    pp = " ".join(f"{round(x,1)},{round(y,1)}" for x, y in pts)
    return polygon(pp, fill, sw=sw)

def lozenge(cx, cy, w, h, fill, sw=6):
    """Losango vertical centrado em (cx,cy)."""
    return polygon(f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}", fill, sw=sw)

def hexagon(cx, cy, r, fill, sw=6):
    pts = []
    for i in range(6):
        ang = math.radians(-90 + i * 60)
        pts.append((round(cx + r * math.cos(ang), 1),
                    round(cy + r * math.sin(ang), 1)))
    return polygon(" ".join(f"{x},{y}" for x, y in pts), fill, sw=sw)

def wallet_body(x, y, w, h, base, shadow, light):
    """Carteira: base, faixa de sombra inferior, luz, contorno."""
    return [rect_fill(x, y, w, h, 12, base),
            rect_fill(x, y + h - 16, w, 16, 6, shadow),
            light_line(x + 12, y + 9, x + 32, y + 9, light, sw=8),
            rect(x, y, w, h, 12, "none")]

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 bitcoin
def bitcoin():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += coin(64, 64, 50, a, a_s, a_l)
    p.append(bolt(64, 64, 26, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 ethereum
def ethereum():
    c, cs, cl = FAM["ciano"]
    p = []
    p += coin(64, 64, 50, c, cs, cl)
    p.append(lozenge(64, 64, 44, 62, WHITE))
    p.append(line(64, 35, 64, 93, OUTLINE))
    p.append(line(45, 64, 83, 64, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 crypto-coin
def crypto_coin():
    g, gs, gl = FAM["verde"]
    p = []
    p += coin(64, 64, 50, g, gs, gl)
    p.append(hexagon(64, 64, 26, gl))
    p.append(circ_fill(64, 64, 9, gs))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 crypto-wallet
def crypto_wallet():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p += coin(38, 38, 16, a, a_s, a_l)
    p.append(bolt(38, 38, 9, WHITE, sw=4))
    p += wallet_body(16, 46, 96, 58, b, bs, bl)
    p.append(line(16, 72, 112, 72, OUTLINE))
    p.append(circ(88, 86, 11, a))
    p.append(circ_fill(88, 86, 4, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 digital-wallet
def digital_wallet():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += wallet_body(16, 40, 96, 64, g, gs, gl)
    p.append(rect_fill(30, 58, 24, 18, 4, a))
    p.append(rect(30, 58, 24, 18, 4, "none", sw=4))
    p.append(line(42, 58, 42, 76, OUTLINE))
    p.append(line(30, 67, 54, 67, OUTLINE))
    p.append(line(66, 58, 100, 58, OUTLINE))
    p.append(line(66, 70, 100, 70, OUTLINE))
    p.append(line(66, 82, 92, 82, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 wallet-connect
def wallet_connect():
    b, bs, bl = FAM["azul"]
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["roxo"]
    p = []
    p += wallet_body(12, 46, 66, 54, b, bs, bl)
    p.append(line(12, 68, 78, 68, OUTLINE))
    p.append(circ(60, 84, 8, FAM["amarelo"][0], sw=4))
    p.append(rect_fill(76, 38, 32, 22, 11, c))
    p.append(rect(76, 38, 32, 22, 11, "none"))
    p.append(rect_fill(86, 64, 32, 22, 11, r))
    p.append(rect(86, 64, 32, 22, 11, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 blockchain
def blockchain():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(line(36, 40, 92, 40, OUTLINE, sw=5))
    p.append(line(36, 40, 64, 88, OUTLINE, sw=5))
    p.append(line(92, 40, 64, 88, OUTLINE, sw=5))
    p.append(hexagon(36, 40, 20, c))
    p.append(circ_fill(36, 40, 6, WHITE))
    p.append(hexagon(92, 40, 20, b))
    p.append(circ_fill(92, 40, 6, WHITE))
    p.append(hexagon(64, 88, 20, r))
    p.append(circ_fill(64, 88, 6, WHITE))
    p.append(sp(18, 110, 8))
    return "".join(p)

# ---------------------------------------------------------------- 8 blockchain-link
def blockchain_link():
    c, cs, cl = FAM["ciano"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 26, 52, 34, 17, c))
    p.append(rect(16, 26, 52, 34, 17, "none"))
    p.append(rect_fill(30, 36, 24, 14, 7, WHITE))
    p.append(rect(30, 36, 24, 14, 7, "none", sw=4))
    p.append(rect_fill(60, 68, 52, 34, 17, r))
    p.append(rect(60, 68, 52, 34, 17, "none"))
    p.append(rect_fill(74, 78, 24, 14, 7, WHITE))
    p.append(rect(74, 78, 24, 14, 7, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 blockchain-node
def blockchain_node():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    r, rs, rl = FAM["roxo"]
    ro, ros, rol = FAM["rosa"]
    p = []
    for (x, y) in [(28, 32), (100, 32), (28, 96), (100, 96)]:
        p.append(line(64, 64, x, y, OUTLINE, sw=5))
    p.append(circ_fill(64, 64, 22, b))
    p.append(circ(64, 64, 22, "none"))
    p.append(circ_fill(64, 64, 7, WHITE))
    for (x, y, f) in [(28, 32, g), (100, 32, o), (28, 96, r), (100, 96, ro)]:
        p.append(circ_fill(x, y, 12, f))
        p.append(circ(x, y, 12, "none", sw=4))
    p.append(sp(64, 12, 7))
    return "".join(p)

# ---------------------------------------------------------------- 10 mining
def mining():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 28 40 Q 64 8 100 40 L 92 48 Q 64 26 36 48 Z", NEUTRAL_DARK))
    p.append(path("M 28 40 Q 64 8 100 40 L 92 48 Q 64 26 36 48 Z", "none"))
    p.append(double_line(64, 34, 46, 100, NEUTRAL_DARK, w=12))
    p += coin(90, 88, 20, a, a_s, a_l)
    p.append(bolt(90, 88, 11, WHITE, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 11 mining-pick
def mining_pick():
    p = []
    p.append(path_fill("M 22 44 Q 64 6 106 44 L 96 54 Q 64 28 32 54 Z", NEUTRAL_DARK))
    p.append(path("M 22 44 Q 64 6 106 44 L 96 54 Q 64 28 32 54 Z", "none"))
    p.append(double_line(64, 36, 56, 108, NEUTRAL_DARK, w=12))
    p.append(line(59, 40, 51, 104, NEUTRAL_LIGHT))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 hash
def hash_():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(54, 16, 46, 112, b, w=12))
    p.append(double_line(82, 16, 74, 112, b, w=12))
    p.append(double_line(18, 50, 110, 58, b, w=12))
    p.append(double_line(18, 82, 110, 90, b, w=12))
    p.append(sp(112, 112, 7))
    return "".join(p)

# ---------------------------------------------------------------- 13 hash-rate
def hash_rate():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(44, 16, 38, 100, b, w=10))
    p.append(double_line(66, 16, 60, 100, b, w=10))
    p.append(double_line(18, 44, 84, 50, b, w=10))
    p.append(double_line(18, 72, 84, 78, b, w=10))
    p.append(circ_fill(96, 96, 20, WHITE))
    p.append(circ(96, 96, 20, "none"))
    p.append(line(96, 84, 96, 106, g, sw=5))
    p.append(polyline("88,92 96,84 104,92", g, 5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 nft
def nft():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(20, 24, 88, 80, 10, WHITE))
    p.append(rect_fill(30, 34, 68, 60, 6, rl))
    p.append(lozenge(64, 64, 40, 52, r))
    p.append(line(64, 40, 64, 88, OUTLINE))
    p.append(line(45, 64, 83, 64, OUTLINE))
    p.append(rect(30, 34, 68, 60, 6, "none", sw=4))
    p.append(rect(20, 24, 88, 80, 10, "none"))
    p.append(sp(112, 112, 7))
    return "".join(p)

# ---------------------------------------------------------------- 15 nft-art
def nft_art():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(18, 22, 92, 84, 10, WHITE))
    p.append(rect_fill(28, 32, 72, 64, 6, cl))
    p.append(circ_fill(86, 48, 10, a))
    p.append(circ(86, 48, 10, "none", sw=4))
    p.append(polygon("28,96 48,64 68,96", g, sw=4))
    p.append(polygon("54,96 74,60 100,96", gs, sw=4))
    p.append(rect(28, 32, 72, 64, 6, "none", sw=4))
    p.append(rect(18, 22, 92, 84, 10, "none"))
    p.append(sp(16, 114, 6))
    return "".join(p)

# ---------------------------------------------------------------- 16 nft-token
def nft_token():
    r, rs, rl = FAM["roxo"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p += coin(64, 64, 46, r, rs, rl)
    p.append(lozenge(64, 64, 40, 56, a))
    p.append(line(64, 38, 64, 90, OUTLINE))
    p.append(line(45, 64, 83, 64, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 token
def token():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p += coin(64, 64, 48, a, a_s, a_l)
    p.append(circ(64, 64, 34, "none", sw=4))
    p.append(circ_fill(64, 64, 20, NEUTRAL_LIGHT))
    p.append(circ(64, 64, 20, "none", sw=4))
    p.append(circ_fill(64, 64, 6, os_))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 token-swap
def token_swap():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(double_line(24, 18, 96, 18, b, w=10))
    p.append(polygon("96,18 84,10 84,26", b, sw=4))
    p.append(double_line(104, 110, 32, 110, g, w=10))
    p.append(polygon("32,110 44,102 44,118", g, sw=4))
    p += coin(44, 56, 24, g, gs, gl)
    p.append(bolt(44, 56, 13, WHITE, sw=4))
    p += coin(84, 72, 24, o, os_, ol)
    p.append(lozenge(84, 72, 20, 26, WHITE, sw=4))
    p.append(sp(16, 112, 7))
    return "".join(p)

# ---------------------------------------------------------------- 19 token-burn
def token_burn():
    a, a_s, a_l = FAM["amarelo"]
    o, os_, ol = FAM["laranja"]
    p = []
    p += coin(64, 74, 42, a, a_s, a_l)
    p.append(bolt(64, 88, 14, WHITE, sw=4))
    p.append(path_fill("M 64 10 Q 86 32 86 52 Q 86 68 64 68 Q 42 68 42 52 "
                       "Q 42 40 50 30 Q 54 42 62 34 Q 58 22 64 10 Z", o))
    p.append(path("M 64 10 Q 86 32 86 52 Q 86 68 64 68 Q 42 68 42 52 "
                  "Q 42 40 50 30 Q 54 42 62 34 Q 58 22 64 10 Z", "none"))
    p.append(path_fill("M 64 38 Q 74 48 74 56 Q 74 64 64 64 Q 54 64 54 56 "
                       "Q 54 50 58 44 Q 60 50 64 46 Q 62 42 64 38 Z", a))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 smart-contract
def smart_contract():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(24, 14, 80, 100, 10, WHITE))
    p.append(polygon("90,14 104,28 90,28", NEUTRAL_MID, sw=4))
    p.append(line(36, 50, 92, 50, OUTLINE))
    p.append(line(36, 64, 92, 64, OUTLINE))
    p.append(line(36, 78, 66, 78, OUTLINE))
    p.append(rect_fill(66, 88, 32, 20, 4, b))
    p.append(rect(66, 88, 32, 20, 4, "none", sw=4))
    p.append(line(72, 88, 72, 82, OUTLINE))
    p.append(line(82, 88, 82, 82, OUTLINE))
    p.append(line(92, 88, 92, 82, OUTLINE))
    p.append(line(66, 98, 98, 98, OUTLINE))
    p.append(rect(24, 14, 80, 100, 10, "none"))
    p.append(sp(114, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- 21 contract-sign
def contract_sign():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(22, 16, 76, 96, 10, WHITE))
    p.append(polygon("82,16 98,32 82,32", NEUTRAL_MID, sw=4))
    p.append(line(34, 44, 86, 44, OUTLINE))
    p.append(line(34, 58, 86, 58, OUTLINE))
    p.append(line(34, 72, 64, 72, OUTLINE))
    p.append(path("M 34 92 Q 44 80 52 90 Q 60 100 68 88 Q 76 80 86 90", "none", sw=5, stroke=b))
    p.append(polygon("96,98 108,74 116,82 104,106", a, sw=4))
    p.append(polygon("96,98 104,106 98,112", os_, sw=4))
    p.append(rect(22, 16, 76, 96, 10, "none"))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 defi
def defi():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    p += coin(48, 44, 24, a, a_s, a_l)
    p.append(bolt(48, 44, 13, WHITE, sw=4))
    p += coin(64, 64, 24, g, gs, gl)
    p.append(lozenge(64, 64, 20, 26, WHITE, sw=4))
    p += coin(80, 84, 24, b, bs, bl)
    p.append(hexagon(80, 84, 11, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 defi-chart
def defi_chart():
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(22, 68, 20, 36, 4, g))
    p.append(rect(22, 68, 20, 36, 4, "none", sw=4))
    p.append(rect_fill(50, 52, 20, 52, 4, b))
    p.append(rect(50, 52, 20, 52, 4, "none", sw=4))
    p.append(rect_fill(78, 36, 20, 68, 4, r))
    p.append(rect(78, 36, 20, 68, 4, "none", sw=4))
    p.append(polyline("20,62 48,46 76,30 106,16", OUTLINE, 5))
    p.append(polygon("106,16 90,18 98,30", OUTLINE, sw=4))
    p.append(sp(112, 108, 7))
    return "".join(p)

# ---------------------------------------------------------------- 24 staking
def staking():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(20, 48, 88, 52, 0, a))
    p.append(ell_fill(64, 100, 44, 12, a_s))
    p.append(ell_fill(64, 48, 44, 12, a_l))
    p.append(line(20, 66, 108, 66, OUTLINE))
    p.append(line(20, 82, 108, 82, OUTLINE))
    p.append(rect(20, 48, 88, 52, 0, "none"))
    p.append(ell(64, 100, 44, 12, "none"))
    p.append(ell(64, 48, 44, 12, "none"))
    p.append(path("M 58 66 A 6 6 0 0 1 70 66", "none", sw=4, stroke=OUTLINE))
    p.append(rect_fill(54, 66, 20, 16, 4, WHITE))
    p.append(rect(54, 66, 20, 16, 4, "none", sw=4))
    p.append(circ_fill(64, 74, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 staking-coins
def staking_coins():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(ell_fill(64, 88, 42, 13, b))
    p.append(ell(64, 88, 42, 13, "none"))
    p.append(ell_fill(64, 64, 42, 13, g))
    p.append(ell(64, 64, 42, 13, "none"))
    p.append(ell_fill(64, 40, 42, 13, a))
    p.append(ell(64, 40, 42, 13, "none"))
    p.append(polygon("64,32 74,40 64,48 54,40", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 yield
def yield_():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(double_line(64, 84, 64, 46, g, w=8))
    p.append(path_fill("M 64 50 Q 44 40 38 22 Q 58 26 64 44 Z", g))
    p.append(path("M 64 50 Q 44 40 38 22 Q 58 26 64 44 Z", "none", sw=4))
    p.append(path_fill("M 64 50 Q 84 40 90 22 Q 70 26 64 44 Z", g))
    p.append(path("M 64 50 Q 84 40 90 22 Q 70 26 64 44 Z", "none", sw=4))
    p += coin(64, 84, 30, a, a_s, a_l)
    p.append(bolt(64, 84, 15, WHITE, sw=4))
    p += coin(30, 98, 13, g, gs, gl)
    p.append(circ_fill(30, 98, 4, WHITE))
    p += coin(98, 98, 13, o, os_, ol)
    p.append(circ_fill(98, 98, 4, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 yield-farm
def yield_farm():
    a, a_s, a_l = FAM["amarelo"]
    g, gs, gl = FAM["verde"]
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(rect_fill(16, 84, 96, 24, 10, os_))
    p.append(rect(16, 84, 96, 24, 10, "none"))
    p.append(circ_fill(36, 96, 4, a_s))
    p.append(circ_fill(64, 100, 4, a_s))
    p.append(circ_fill(92, 96, 4, a_s))
    for x, top in [(36, 58), (92, 58)]:
        p.append(double_line(x, 84, x, top, g, w=7))
        p.append(path_fill(f"M {x} 64 Q {x-12} 56 {x-14} 44 Q {x-2} 48 {x} 58 Z", g))
        p.append(path(f"M {x} 64 Q {x-12} 56 {x-14} 44 Q {x-2} 48 {x} 58 Z", "none", sw=4))
        p.append(path_fill(f"M {x} 64 Q {x+12} 56 {x+14} 44 Q {x+2} 48 {x} 58 Z", g))
        p.append(path(f"M {x} 64 Q {x+12} 56 {x+14} 44 Q {x+2} 48 {x} 58 Z", "none", sw=4))
    p.append(double_line(64, 84, 64, 48, g, w=7))
    p.append(path_fill("M 64 54 Q 50 44 48 30 Q 62 34 64 48 Z", g))
    p.append(path("M 64 54 Q 50 44 48 30 Q 62 34 64 48 Z", "none", sw=4))
    p.append(path_fill("M 64 54 Q 78 44 80 30 Q 66 34 64 48 Z", g))
    p.append(path("M 64 54 Q 78 44 80 30 Q 66 34 64 48 Z", "none", sw=4))
    p += coin(64, 21, 12, a, a_s, a_l)
    p.append(bolt(64, 21, 6, WHITE, sw=4))
    p.append(sp(110, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 28 liquidity
def liquidity():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(path_fill("M 64 14 Q 96 52 96 76 A 32 32 0 1 1 32 76 Q 32 52 64 14 Z", c))
    p.append(light_line(48, 36, 56, 28, cl, sw=8))
    p.append(path("M 44 76 Q 54 84 64 76 Q 74 68 84 76", "none", sw=4, stroke=WHITE))
    p.append(path("M 64 14 Q 96 52 96 76 A 32 32 0 1 1 32 76 Q 32 52 64 14 Z", "none"))
    p += coin(94, 94, 16, a, a_s, a_l)
    p.append(bolt(94, 94, 8, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 liquidity-pool
def liquidity_pool():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    p = []
    p += coin(44, 58, 16, a, a_s, a_l)
    p.append(bolt(44, 58, 8, WHITE, sw=4))
    p += coin(84, 58, 16, g, gs, gl)
    p.append(lozenge(84, 58, 14, 18, WHITE, sw=4))
    p.append(ell_fill(64, 86, 48, 20, c))
    p.append(path("M 28 84 Q 40 76 52 84 Q 64 92 76 84 Q 88 76 100 84", "none", sw=4, stroke=WHITE))
    p.append(ell(64, 86, 48, 20, "none"))
    p.append(circ_fill(44, 30, 5, c))
    p.append(circ_fill(84, 28, 5, c))
    p.append(sp(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 30 exchange
def exchange():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 18 64 A 46 46 0 0 1 110 64", b, w=12))
    p.append(polygon("110,64 96,54 96,74", b, sw=4))
    p.append(double_path("M 110 64 A 46 46 0 0 1 18 64", g, w=12))
    p.append(polygon("18,64 32,54 32,74", g, sw=4))
    p += coin(64, 64, 17, a, a_s, a_l)
    p.append(bolt(64, 64, 9, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 exchange-arrows
def exchange_arrows():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(20, 44, 94, 44, b, w=12))
    p.append(polygon("94,44 82,34 82,54", b, sw=4))
    p.append(double_line(108, 84, 34, 84, g, w=12))
    p.append(polygon("34,84 46,74 46,94", g, sw=4))
    p += coin(64, 64, 16, a, a_s, a_l)
    p.append(bolt(64, 64, 8, WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 trade
def trade():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(64, 22, 64, 102, NEUTRAL_DARK, w=10))
    p.append(double_line(24, 32, 104, 32, NEUTRAL_DARK, w=10))
    p.append(circ_fill(64, 18, 6, OUTLINE))
    p.append(line(24, 32, 14, 54, OUTLINE))
    p.append(line(24, 32, 34, 54, OUTLINE))
    p.append(line(104, 32, 94, 54, OUTLINE))
    p.append(line(104, 32, 114, 54, OUTLINE))
    p.append(path_fill("M 12 54 Q 24 68 36 54 Z", a))
    p.append(path("M 12 54 Q 24 68 36 54 Z", "none", sw=4))
    p.append(path_fill("M 92 54 Q 104 68 116 54 Z", a))
    p.append(path("M 92 54 Q 104 68 116 54 Z", "none", sw=4))
    p.append(circ_fill(24, 46, 8, a))
    p.append(circ(24, 46, 8, "none", sw=4))
    p.append(circ_fill(104, 46, 8, a))
    p.append(circ(104, 46, 8, "none", sw=4))
    p.append(line(48, 104, 80, 104, OUTLINE, sw=6))
    p.append(sp(110, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 33 trade-chart
def trade_chart():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(38, 28, 38, 92, OUTLINE, sw=5))
    p.append(rect_fill(30, 44, 16, 36, 4, g))
    p.append(rect(30, 44, 16, 36, 4, "none", sw=4))
    p.append(line(66, 40, 66, 96, OUTLINE, sw=5))
    p.append(rect_fill(58, 52, 16, 28, 4, v))
    p.append(rect(58, 52, 16, 28, 4, "none", sw=4))
    p.append(line(94, 20, 94, 96, OUTLINE, sw=5))
    p.append(rect_fill(86, 32, 16, 44, 4, g))
    p.append(rect(86, 32, 16, 44, 4, "none", sw=4))
    p.append(polyline("22,84 50,62 78,70 106,34", OUTLINE, 5))
    p.append(polygon("106,34 90,36 98,48", OUTLINE, sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 34 candlestick
def candlestick():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(line(16, 112, 112, 112, OUTLINE, sw=6))
    p.append(line(64, 16, 64, 112, OUTLINE, sw=6))
    p.append(rect_fill(46, 40, 36, 48, 6, g))
    p.append(rect_fill(52, 46, 8, 36, 4, gl))
    p.append(rect(46, 40, 36, 48, 6, "none"))
    p.append(line(24, 40, 36, 40, OUTLINE))
    p.append(line(24, 64, 36, 64, OUTLINE))
    p.append(line(24, 88, 36, 88, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 candlestick-chart
def candlestick_chart():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(16, 106, 112, 106, OUTLINE, sw=6))
    p.append(line(34, 36, 34, 104, OUTLINE, sw=5))
    p.append(rect_fill(24, 52, 20, 36, 4, g))
    p.append(rect(24, 52, 20, 36, 4, "none", sw=4))
    p.append(line(64, 24, 64, 104, OUTLINE, sw=5))
    p.append(rect_fill(54, 40, 20, 48, 4, v))
    p.append(rect(54, 40, 20, 48, 4, "none", sw=4))
    p.append(line(94, 44, 94, 104, OUTLINE, sw=5))
    p.append(rect_fill(84, 60, 20, 28, 4, g))
    p.append(rect(84, 60, 20, 28, 4, "none", sw=4))
    p.append(sp(110, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 36 bull-market
def bull_market():
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(polygon("30,42 18,16 34,32", a_l, sw=4))
    p.append(polygon("98,42 110,16 94,32", a_l, sw=4))
    p.append(rect_fill(36, 26, 56, 44, 14, o))
    p.append(rect_fill(46, 58, 36, 16, 8, ol))
    p.append(rect(46, 58, 36, 16, 8, "none", sw=4))
    p.append(rect(36, 26, 56, 44, 14, "none"))
    p.append(circ_fill(50, 44, 4, OUTLINE))
    p.append(circ_fill(78, 44, 4, OUTLINE))
    p.append(circ_fill(58, 66, 3, OUTLINE))
    p.append(circ_fill(70, 66, 3, OUTLINE))
    p.append(polyline("16,106 44,92 72,98 104,72", g, 6))
    p.append(polygon("104,72 90,70 98,84", g, sw=4))
    p.append(sp(112, 104, 6))
    return "".join(p)

# ---------------------------------------------------------------- 37 bear-market
def bear_market():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(36, 28, 11, NEUTRAL_DARK))
    p.append(circ(36, 28, 11, "none", sw=4))
    p.append(circ_fill(36, 28, 5, NEUTRAL_MID))
    p.append(circ_fill(88, 28, 11, NEUTRAL_DARK))
    p.append(circ(88, 28, 11, "none", sw=4))
    p.append(circ_fill(88, 28, 5, NEUTRAL_MID))
    p.append(circ_fill(62, 50, 30, NEUTRAL_DARK))
    p.append(ell_fill(62, 62, 18, 12, NEUTRAL_MID))
    p.append(ell(62, 62, 18, 12, "none", sw=4))
    p.append(circ(62, 50, 30, "none"))
    p.append(path_fill("M 55 52 A 7 5 0 1 0 69 52 A 7 5 0 1 0 55 52 Z", OUTLINE))
    p.append(circ_fill(50, 44, 4, WHITE))
    p.append(circ_fill(74, 44, 4, WHITE))
    p.append(polyline("16,92 44,100 72,96 104,110", v, 6))
    p.append(polygon("104,110 90,102 96,116", v, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 bull
def bull():
    o, os_, ol = FAM["laranja"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_path("M 40 46 C 28 34 22 24 24 14", a_l, w=10))
    p.append(double_path("M 88 46 C 100 34 106 24 104 14", a_l, w=10))
    p.append(polygon("56,34 64,18 72,34", os_, sw=4))
    p.append(rect_fill(34, 32, 60, 58, 16, o))
    p.append(rect_fill(46, 74, 36, 20, 8, ol))
    p.append(rect(46, 74, 36, 20, 8, "none", sw=4))
    p.append(rect(34, 32, 60, 58, 16, "none"))
    p.append(circ_fill(50, 54, 4, OUTLINE))
    p.append(circ_fill(78, 54, 4, OUTLINE))
    p.append(circ_fill(58, 84, 3, OUTLINE))
    p.append(circ_fill(70, 84, 3, OUTLINE))
    p.append(sp(16, 112, 7))
    return "".join(p)

# ---------------------------------------------------------------- 39 market-down
def market_down():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(line(20, 20, 20, 108, OUTLINE, sw=6))
    p.append(line(20, 108, 108, 108, OUTLINE, sw=6))
    p.append(polyline("28,36 52,52 76,48 100,84", v, 6))
    p.append(polygon("100,84 84,80 90,94", v, sw=4))
    p.append(sp(110, 16, 8))
    return "".join(p)

# ---------------------------------------------------------------- 40 rocket-chart
def rocket_chart():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    o, os_, ol = FAM["laranja"]
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(polyline("14,104 32,90 50,96 66,78", g, 6))
    p.append(polygon("66,78 52,74 58,88", g, sw=4))
    p.append(polygon("68,58 54,78 68,72", v, sw=4))
    p.append(polygon("100,58 114,78 100,72", v, sw=4))
    p.append(path_fill("M 84 12 Q 100 30 100 52 L 100 66 L 68 66 L 68 52 Q 68 30 84 12 Z", WHITE))
    p.append(path("M 84 12 Q 100 30 100 52 L 100 66 L 68 66 L 68 52 Q 68 30 84 12 Z", "none"))
    p.append(circ_fill(84, 44, 8, c))
    p.append(circ(84, 44, 8, "none", sw=4))
    p.append(polygon("76,66 84,86 92,66", o, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 41 moon-coin
def moon_coin():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(path_fill("M 64 20 A 44 44 0 1 0 64 108 A 58 58 0 0 1 64 20 Z", a_l))
    p.append(light_line(30, 36, 36, 28, WHITE, sw=6))
    p.append(circ_fill(36, 52, 5, a_s))
    p.append(circ_fill(34, 78, 4, a_s))
    p.append(path("M 64 20 A 44 44 0 1 0 64 108 A 58 58 0 0 1 64 20 Z", "none"))
    p += coin(94, 94, 16, a, a_s, a_l)
    p.append(bolt(94, 94, 8, WHITE, sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 42 wallet-seed
def wallet_seed():
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(double_line(64, 52, 64, 30, g, w=8))
    p.append(path_fill("M 64 36 Q 46 26 40 14 Q 58 16 64 30 Z", g))
    p.append(path("M 64 36 Q 46 26 40 14 Q 58 16 64 30 Z", "none", sw=4))
    p.append(path_fill("M 64 36 Q 82 26 88 14 Q 70 16 64 30 Z", g))
    p.append(path("M 64 36 Q 82 26 88 14 Q 70 16 64 30 Z", "none", sw=4))
    p += wallet_body(16, 52, 96, 52, g, gs, gl)
    p.append(line(16, 74, 112, 74, OUTLINE))
    p.append(circ(88, 84, 9, a))
    p.append(circ_fill(88, 84, 3, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 seed-phrase
def seed_phrase():
    a, a_s, a_l = FAM["amarelo"]
    cols = [FAM["azul"][0], FAM["verde"][0], FAM["roxo"][0], FAM["laranja"][0], FAM["rosa"][0]]
    p = []
    p.append(rect_fill(24, 14, 80, 100, 10, WHITE))
    for i, y in enumerate([34, 52, 70, 88, 104]):
        p.append(circ_fill(38, y, 5, cols[i]))
        p.append(line(50, y, 94, y, OUTLINE, sw=5))
    p.append(rect(24, 14, 80, 100, 10, "none"))
    p += coin(96, 20, 12, a, a_s, a_l)
    p.append(bolt(96, 20, 6, WHITE, sw=4))
    p.append(sp(14, 114, 6))
    return "".join(p)

# ---------------------------------------------------------------- 44 private-key
def private_key():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(circ_fill(36, 36, 16, a))
    p.append(circ(36, 36, 16, "none"))
    p.append(circ_fill(36, 36, 7, WHITE))
    p.append(circ(36, 36, 7, "none", sw=4))
    p.append(double_line(48, 48, 100, 100, a, w=12))
    p.append(polygon("76,80 84,72 88,76 80,84", a, sw=4))
    p.append(polygon("88,92 96,84 100,88 92,96", a, sw=4))
    p.append(path("M 24 84 A 7 7 0 0 1 38 84", "none", sw=5, stroke=OUTLINE))
    p.append(rect_fill(18, 84, 26, 22, 5, b))
    p.append(rect(18, 84, 26, 22, 5, "none", sw=4))
    p.append(circ_fill(31, 95, 3, OUTLINE))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 45 public-key
def public_key():
    a, a_s, a_l = FAM["amarelo"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(path("M 52 46 A 16 16 0 0 1 76 46", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 44 38 A 28 28 0 0 1 84 38", "none", sw=5, stroke=OUTLINE))
    p.append(path("M 36 30 A 40 40 0 0 1 92 30", "none", sw=5, stroke=OUTLINE))
    p.append(circ_fill(64, 58, 6, b))
    p.append(circ_fill(32, 92, 14, a))
    p.append(circ(32, 92, 14, "none"))
    p.append(circ_fill(32, 92, 6, WHITE))
    p.append(circ(32, 92, 6, "none", sw=4))
    p.append(double_line(46, 92, 108, 92, a, w=10))
    p.append(rect_fill(70, 92, 8, 12, 2, a))
    p.append(rect(70, 92, 8, 12, 2, "none", sw=4))
    p.append(rect_fill(88, 92, 8, 12, 2, a))
    p.append(rect(88, 92, 8, 12, 2, "none", sw=4))
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 46 qr-pay
def qr_pay():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(16, 16, 72, 72, 10, WHITE))
    for (fx, fy) in [(24, 24), (62, 24), (24, 62)]:
        p.append(rect_fill(fx, fy, 18, 18, 3, OUTLINE))
        p.append(rect_fill(fx + 4, fy + 4, 10, 10, 2, WHITE))
        p.append(rect_fill(fx + 7, fy + 7, 4, 4, 1, OUTLINE))
    for (mx, my) in [(48, 26), (60, 40), (72, 52), (46, 52), (60, 66), (74, 70), (46, 76), (68, 78)]:
        p.append(rect_fill(mx, my, 8, 8, 2, OUTLINE))
    p.append(rect(16, 16, 72, 72, 10, "none"))
    p += coin(96, 96, 18, a, a_s, a_l)
    p.append(bolt(96, 96, 10, WHITE, sw=4))
    p.append(sp(112, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 qr-wallet
def qr_wallet():
    b, bs, bl = FAM["azul"]
    p = []
    p += wallet_body(14, 36, 100, 68, b, bs, bl)
    p.append(rect_fill(28, 50, 40, 40, 6, WHITE))
    p.append(rect(28, 50, 40, 40, 6, "none", sw=4))
    for (fx, fy) in [(32, 54), (54, 54), (32, 76)]:
        p.append(rect_fill(fx, fy, 10, 10, 2, OUTLINE))
    for (mx, my) in [(46, 58), (58, 68), (46, 80), (58, 80)]:
        p.append(rect_fill(mx, my, 6, 6, 1, OUTLINE))
    p.append(line(76, 58, 104, 58, OUTLINE))
    p.append(line(76, 70, 104, 70, OUTLINE))
    p.append(line(76, 82, 96, 82, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 pay-link
def pay_link():
    a, a_s, a_l = FAM["amarelo"]
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 44, 46, 32, 16, c))
    p.append(rect(16, 44, 46, 32, 16, "none"))
    p.append(rect_fill(28, 54, 20, 12, 6, WHITE))
    p.append(rect(28, 54, 20, 12, 6, "none", sw=4))
    p.append(rect_fill(56, 58, 46, 32, 16, r))
    p.append(rect(56, 58, 46, 32, 16, "none"))
    p.append(rect_fill(68, 68, 20, 12, 6, WHITE))
    p.append(rect(68, 68, 20, 12, 6, "none", sw=4))
    p += coin(96, 26, 14, a, a_s, a_l)
    p.append(bolt(96, 26, 7, WHITE, sw=4))
    p += coin(28, 96, 14, g, gs, gl)
    p.append(lozenge(28, 96, 12, 16, WHITE, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 tap-pay
def tap_pay():
    b, bs, bl = FAM["azul"]
    a, a_s, a_l = FAM["amarelo"]
    ro, ros, rol = FAM["rosa"]
    p = []
    p.append(rect_fill(28, 56, 84, 48, 10, bs))
    p.append(rect(28, 56, 84, 48, 10, "none", sw=4))
    p.append(rect_fill(16, 40, 84, 48, 10, b))
    p.append(rect_fill(28, 56, 20, 16, 3, a))
    p.append(rect(28, 56, 20, 16, 3, "none", sw=4))
    p.append(line(38, 56, 38, 72, OUTLINE))
    p.append(path("M 66 58 A 12 12 0 0 1 66 74", "none", sw=4, stroke=WHITE))
    p.append(path("M 72 54 A 18 18 0 0 1 72 78", "none", sw=4, stroke=WHITE))
    p.append(path("M 78 50 A 24 24 0 0 1 78 82", "none", sw=4, stroke=WHITE))
    p.append(rect(16, 40, 84, 48, 10, "none"))
    p.append(rect_fill(88, 12, 16, 44, 8, rol))
    p.append(rect(88, 12, 16, 44, 8, "none", sw=4))
    p.append(circ(96, 60, 10, "none", sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 50 nfc-pay
def nfc_pay():
    a, a_s, a_l = FAM["amarelo"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 30, 96, 68, 12, r))
    p.append(rect_fill(30, 48, 22, 18, 4, a))
    p.append(rect(30, 48, 22, 18, 4, "none", sw=4))
    p.append(path("M 76 56 A 12 12 0 0 1 76 72", "none", sw=5, stroke=WHITE))
    p.append(path("M 82 50 A 20 20 0 0 1 82 78", "none", sw=5, stroke=WHITE))
    p.append(path("M 88 44 A 28 28 0 0 1 88 84", "none", sw=5, stroke=WHITE))
    p.append(line(30, 84, 66, 84, WHITE))
    p.append(line(30, 92, 54, 92, WHITE))
    p.append(rect(16, 30, 96, 68, 12, "none"))
    p += coin(100, 20, 12, a, a_s, a_l)
    p.append(bolt(100, 20, 6, WHITE, sw=4))
    p.append(sp(16, 16, 7))
    return "".join(p)

CRYPTO = [
    ("bitcoin", bitcoin), ("ethereum", ethereum), ("crypto-coin", crypto_coin),
    ("crypto-wallet", crypto_wallet), ("digital-wallet", digital_wallet),
    ("wallet-connect", wallet_connect), ("blockchain", blockchain),
    ("blockchain-link", blockchain_link), ("blockchain-node", blockchain_node),
    ("mining", mining), ("mining-pick", mining_pick), ("hash", hash_),
    ("hash-rate", hash_rate), ("nft", nft), ("nft-art", nft_art),
    ("nft-token", nft_token), ("token", token), ("token-swap", token_swap),
    ("token-burn", token_burn), ("smart-contract", smart_contract),
    ("contract-sign", contract_sign), ("defi", defi), ("defi-chart", defi_chart),
    ("staking", staking), ("staking-coins", staking_coins), ("yield", yield_),
    ("yield-farm", yield_farm), ("liquidity", liquidity),
    ("liquidity-pool", liquidity_pool), ("exchange", exchange),
    ("exchange-arrows", exchange_arrows), ("trade", trade),
    ("trade-chart", trade_chart), ("candlestick", candlestick),
    ("candlestick-chart", candlestick_chart), ("bull-market", bull_market),
    ("bear-market", bear_market), ("bull", bull), ("market-down", market_down),
    ("rocket-chart", rocket_chart), ("moon-coin", moon_coin),
    ("wallet-seed", wallet_seed), ("seed-phrase", seed_phrase),
    ("private-key", private_key), ("public-key", public_key),
    ("qr-pay", qr_pay), ("qr-wallet", qr_wallet), ("pay-link", pay_link),
    ("tap-pay", tap_pay), ("nfc-pay", nfc_pay),
]

if __name__ == "__main__":
    assert len(CRYPTO) == 50, len(CRYPTO)
    for name, fn in CRYPTO:
        save(name, fn())
