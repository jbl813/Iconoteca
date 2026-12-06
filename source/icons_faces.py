#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de ROSTOS E EMOÇÕES (Expansão 2, source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Rosto base: círculo amarelo r=50 centrado em (64,64); a emoção muda nos
olhos/boca e nos acessórios. Monstros/personagens usam a cor própria do
personagem no lugar do amarelo.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

Y, YD, YL = FAM["amarelo"]
R, RD, RL = FAM["vermelho"]
B, BD, BL = FAM["azul"]
G, GD, GL = FAM["verde"]
O, OD, OL = FAM["laranja"]
P, PD, PL = FAM["roxo"]
C, CD, CL = FAM["ciano"]
PK, PKD, PKL = FAM["rosa"]

# Nomes que já existiam em source/svg/ antes desta expansão (de outros
# pacotes): estes nunca são sobrescritos; os meus vão para <-faces.svg>.
# Estabelecido na primeira gravação; os outros 42 nomes são meus.
COLLIDED = {"blush", "devil", "angel", "ghost", "skull", "alien", "zombie", "vampire"}

def save(name, inner):
    content = svg_wrap(inner, name)
    p = os.path.join(OUT, name + ".svg")
    if name in COLLIDED:
        p = os.path.join(OUT, name + "-faces.svg")
        print("COLISAO:", name, "->", os.path.basename(p))
    elif os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            existing = f.read()
        if existing == content:
            # já é o meu arquivo (re-execução): não duplicar
            print(name, "(já era meu)", os.path.getsize(p), "bytes")
            return
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def face(base=Y, shadow=YD, light=YL, cx=64, cy=64, r=50):
    """Rosto: base sem traço, sombra (calota inferior), luz, contorno."""
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
            circ(cx, cy, r, "none")]

def ell(cx, cy, rx, ry, fill, sw=None, stroke=None):
    if sw is None:
        return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{s} '
            'stroke-linecap="round" stroke-linejoin="round"/>')

def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def eyes_dot(y=56, dx=18):
    return eye(64 - dx, y) + eye(64 + dx, y)

def eyes_happy(y=56, dx=18):
    """Olhos fechados felizes (arcos para cima)."""
    s = ""
    for x in (64 - dx, 64 + dx):
        s += path(f"M {x-9} {y} Q {x} {y-11} {x+9} {y}", "none", sw=4)
    return s

def eyes_closed(y=56, dx=18):
    """Olhos fechados calmos (arcos para baixo)."""
    s = ""
    for x in (64 - dx, 64 + dx):
        s += path(f"M {x-9} {y} Q {x} {y+10} {x+9} {y}", "none", sw=4)
    return s

def eyes_x(y=56, dx=18):
    s = ""
    for x in (64 - dx, 64 + dx):
        s += line(x - 7, y - 7, x + 7, y + 7, OUTLINE)
        s += line(x - 7, y + 7, x + 7, y - 7, OUTLINE)
    return s

def eyes_wide(y=54, dx=18, r=10):
    """Olhos bem abertos: branco + pupila."""
    s = ""
    for x in (64 - dx, 64 + dx):
        s += circ_fill(x, y, r, WHITE) + circ(x, y, r, "none", sw=4)
        s += circ_fill(x, y, 4, OUTLINE)
    return s

def eyes_dizzy(y=56, dx=18):
    """Olhos tontos: círculo + pupila (espiral simplificada)."""
    s = ""
    for x in (64 - dx, 64 + dx):
        s += circ(x, y, 9, "none", sw=4) + circ_fill(x, y, 3, OUTLINE)
    return s

def brow(x, y, dx=9, up=True):
    d = -8 if up else 8
    return path(f"M {x-dx} {y} Q {x} {y+d} {x+dx} {y}", "none", sw=4)

def brow_slant_down(x1, y1, x2, y2):
    """Sobrancelha inclinada (bravo): ponta interna mais baixa."""
    return line(x1, y1, x2, y2, OUTLINE, sw=5)

def m_smile(y=78, w=16, lift=14):
    return path(f"M {64-w} {y} Q 64 {y+lift} {64+w} {y}", "none", sw=4)

def m_frown(y=88, w=16, lift=12):
    return path(f"M {64-w} {y} Q 64 {y-lift} {64+w} {y}", "none", sw=4)

def m_open(cx=64, cy=82, rx=16, ry=12):
    return ell(cx, cy, rx, ry, OUTLINE, sw=4, stroke=OUTLINE)

def m_open_smile(cx=64, y=72, w=20, depth=26):
    """Boca aberta em meia-lua (sorriso grande)."""
    return path_fill(f"M {cx-w} {y} Q {cx} {y+depth} {cx+w} {y} "
                     f"Q {cx} {y+8} {cx-w} {y} Z", OUTLINE)

def m_tongue_in(cx=64, cy=88, rx=9, ry=5):
    return ell(cx, cy, rx, ry, R)

def m_wavy(y=82):
    return path(f"M 46 {y} Q 55 {y-7} 64 {y} Q 73 {y+7} 82 {y}", "none", sw=4)

def m_line(y=84, x0=52, x1=76):
    return line(x0, y, x1, y, OUTLINE)

def cheek(x, y, r=8, fill=PKL):
    return circ_fill(x, y, r, fill)

def heart_path(cx, cy, s):
    return (f"M {cx} {cy+s} Q {cx-1.5*s} {cy-0.2*s} {cx-0.75*s} {cy-s} "
            f"Q {cx-0.25*s} {cy-1.3*s} {cx} {cy-0.6*s} "
            f"Q {cx+0.25*s} {cy-1.3*s} {cx+0.75*s} {cy-s} "
            f"Q {cx+1.5*s} {cy-0.2*s} {cx} {cy+s} Z")

def heart(cx, cy, s, fill=R):
    return path(heart_path(cx, cy, s), fill, sw=4)

def tear(x, y, s=8, fill=C):
    """Gota (lágrima/suor) com a ponta para cima."""
    return path(f"M {x} {y-s} Q {x+s} {y+s*0.3} {x} {y+s} "
                f"Q {x-s} {y+s*0.3} {x} {y-s} Z", fill, sw=4)

def star_eye(x, y, r1=11, r2=5):
    d, _ = star5_path(x, y, r1, r2)
    return path(d, O, sw=4)

def tongue_out(x, y, w=16, h=18):
    return (rect_fill(x, y, w, h, 8, R) + rect(x, y, w, h, 8, "none", sw=4)
            + line(x + w // 2, y + 4, x + w // 2, y + h - 5, RD))

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def thermometer(x=72, y=82):
    """Termômetro na boca, na horizontal."""
    return (rect_fill(x, y, 24, 9, 4, WHITE) + rect(x, y, 24, 9, 4, "none", sw=4)
            + circ(x + 26, y + 4, 5, R, sw=4))

# ---------------------------------------------------------------- 1 smile
def smile():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(m_smile())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 smile-big
def smile_big():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(m_open_smile())
    p.append(m_tongue_in(64, 82))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 smile-wink
def smile_wink():
    p = []
    p += face()
    p.append(eye(46, 56))
    p.append(path("M 73 56 Q 82 47 91 56", "none", sw=4))
    p.append(m_smile())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 laugh
def laugh():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(m_open(64, 82, 18, 13))
    p.append(m_tongue_in(64, 88, 10, 5))
    p.append(cheek(38, 70))
    p.append(cheek(90, 70))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 laugh-tears
def laugh_tears():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(m_open(64, 82, 18, 13))
    p.append(m_tongue_in(64, 88, 10, 5))
    p.append(tear(36, 62))
    p.append(tear(92, 62))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 grin
def grin():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(path("M 42 74 Q 64 92 86 74 Q 64 82 42 74 Z", WHITE, sw=4))
    p.append(line(64, 79, 64, 84, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 smirk
def smirk():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(brow(46, 42, 9, True))
    p.append(brow(82, 48, 9, True))
    p.append(path("M 50 80 Q 66 88 80 74", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 cool-face
def cool_face():
    p = []
    p += face()
    # óculos escuros retangulares
    p.append(rect(36, 46, 22, 15, 6, OUTLINE))
    p.append(rect(70, 46, 22, 15, 6, OUTLINE))
    p.append(line(58, 52, 70, 52, OUTLINE, sw=5))
    p.append(line(36, 52, 22, 48, OUTLINE, sw=5))
    p.append(line(92, 52, 106, 48, OUTLINE, sw=5))
    p.append(line(42, 50, 48, 56, WHITE, sw=4))
    p.append(line(76, 50, 82, 56, WHITE, sw=4))
    p.append(path("M 52 80 Q 66 87 78 76", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 sunglasses-face
def sunglasses_face():
    p = []
    p += face()
    # óculos de aviador: lentes grandes arredondadas
    p.append(rect(32, 44, 28, 20, 10, OUTLINE))
    p.append(rect(68, 44, 28, 20, 10, OUTLINE))
    p.append(line(60, 52, 68, 52, OUTLINE, sw=5))
    p.append(line(32, 52, 20, 48, OUTLINE, sw=5))
    p.append(line(96, 52, 108, 48, OUTLINE, sw=5))
    p.append(line(38, 48, 50, 60, WHITE, sw=4))
    p.append(line(74, 48, 86, 60, WHITE, sw=4))
    p.append(m_open_smile())
    p.append(m_tongue_in(64, 82))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 heart-eyes
def heart_eyes():
    p = []
    p += face()
    p.append(heart(46, 54, 10))
    p.append(heart(82, 54, 10))
    p.append(m_smile())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 star-eyes
def star_eyes():
    p = []
    p += face()
    p.append(star_eye(46, 54))
    p.append(star_eye(82, 54))
    p.append(m_open_smile())
    p.append(m_tongue_in(64, 82))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 kiss
def kiss():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(path("M 56 80 Q 60 73 64 79 Q 68 73 72 80 Q 70 88 64 88 "
                  "Q 58 88 56 80 Z", R, sw=4))
    p.append(cheek(40, 72))
    p.append(cheek(88, 72))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 kiss-heart
def kiss_heart():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(path("M 56 80 Q 60 73 64 79 Q 68 73 72 80 Q 70 88 64 88 "
                  "Q 58 88 56 80 Z", R, sw=4))
    p.append(heart(100, 44, 7))
    p.append(cheek(40, 72))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 blush
def blush():
    p = []
    p += face()
    p.append(eyes_happy())
    p.append(m_smile())
    p.append(cheek(40, 72, 9))
    p.append(cheek(88, 72, 9))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 shy
def shy():
    p = []
    p += face()
    # olhos olhando para baixo + sobrancelhas levantadas
    p.append(eye(46, 60, 4))
    p.append(eye(82, 60, 4))
    p.append(brow(46, 42, 9, True))
    p.append(brow(82, 42, 9, True))
    p.append(m_smile(y=80, w=10, lift=8))
    p.append(cheek(40, 74, 9))
    p.append(cheek(88, 74, 9))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 tongue
def tongue():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(m_smile(y=76))
    p.append(tongue_out(56, 78))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 tongue-wink
def tongue_wink():
    p = []
    p += face()
    p.append(eye(46, 56))
    p.append(path("M 73 56 Q 82 47 91 56", "none", sw=4))
    p.append(m_smile(y=76, w=14))
    p.append(tongue_out(64, 78))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 silly
def silly():
    p = []
    p += face()
    p.append(eye(44, 54, 7))
    p.append(eye(84, 56, 4))
    p.append(brow(44, 40, 9, True))
    p.append(path("M 46 78 Q 58 84 66 80", "none", sw=4))
    p.append(tongue_out(66, 78, 15, 17))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 crazy
def crazy():
    p = []
    p += face()
    # tufos de cabelo
    p.append(line(56, 16, 50, 8, OUTLINE, sw=5))
    p.append(line(72, 16, 78, 8, OUTLINE, sw=5))
    # olhos enormes, pupilas para lados opostos
    p.append(circ_fill(46, 54, 11, WHITE))
    p.append(circ(46, 54, 11, "none", sw=4))
    p.append(circ_fill(82, 54, 11, WHITE))
    p.append(circ(82, 54, 11, "none", sw=4))
    p.append(circ_fill(50, 54, 4, OUTLINE))
    p.append(circ_fill(78, 54, 4, OUTLINE))
    p.append(line(36, 38, 56, 44, OUTLINE, sw=5))
    p.append(line(92, 38, 72, 44, OUTLINE, sw=5))
    p.append(path("M 42 74 Q 64 92 86 74 Q 64 82 42 74 Z", WHITE, sw=4))
    p.append(line(64, 79, 64, 84, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 dizzy
def dizzy():
    p = []
    p += face()
    p.append(eyes_dizzy())
    p.append(m_wavy())
    p.append(tear(100, 38, 7))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 sleepy
def sleepy():
    p = []
    p += face()
    # touca de dormir azul + pompom
    p.append(path_fill("M 24 44 Q 28 8 64 8 Q 100 8 104 44 Q 64 30 24 44 Z", B))
    p.append(path("M 24 44 Q 28 8 64 8 Q 100 8 104 44 Q 64 30 24 44 Z", "none"))
    p.append(circ_fill(102, 40, 6, WHITE))
    p.append(circ(102, 40, 6, "none", sw=4))
    p.append(eyes_closed())
    p.append(m_open(64, 84, 7, 5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 yawn
def yawn():
    p = []
    p += face()
    p.append(eyes_closed())
    p.append(m_open(64, 84, 10, 13))
    p.append(tear(36, 58, 7))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 sick
def sick():
    p = []
    p += face()
    p.append(eyes_dot(y=54))
    p.append(line(38, 44, 54, 46, OUTLINE))
    p.append(line(74, 44, 90, 46, OUTLINE))
    p.append(cheek(42, 74, 8, GL))
    p.append(m_line(84, 54, 70))
    p.append(thermometer())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 fever
def fever():
    p = []
    p += face()
    p.append(eyes_dot(y=54))
    p.append(brow(46, 42, 9, True))
    p.append(brow(82, 42, 9, True))
    p.append(cheek(40, 72, 8, RL))
    p.append(cheek(88, 72, 8, RL))
    p.append(tear(34, 40, 6))
    p.append(tear(94, 36, 6))
    p.append(m_line(82, 52, 68))
    p.append(thermometer())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 cry
def cry():
    p = []
    p += face()
    p.append(eyes_closed())
    p.append(brow_slant_down(38, 42, 54, 48))
    p.append(brow_slant_down(90, 42, 74, 48))
    p.append(tear(46, 66, 8))
    p.append(tear(82, 66, 8))
    p.append(m_open(64, 86, 10, 12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 tears
def tears():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(brow_slant_down(38, 42, 54, 48))
    p.append(brow_slant_down(90, 42, 74, 48))
    p.append(tear(46, 64, 9))
    p.append(tear(82, 64, 9))
    p.append(m_frown())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 sad
def sad():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(brow_slant_down(38, 42, 54, 48))
    p.append(brow_slant_down(90, 42, 74, 48))
    p.append(m_frown())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 sad-tear
def sad_tear():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(brow_slant_down(38, 42, 54, 48))
    p.append(brow_slant_down(90, 42, 74, 48))
    p.append(tear(46, 64, 9))
    p.append(m_frown())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 disappointed
def disappointed():
    p = []
    p += face()
    p.append(eye(46, 60))
    p.append(eye(82, 60))
    p.append(line(38, 50, 54, 50, OUTLINE))
    p.append(line(74, 50, 90, 50, OUTLINE))
    p.append(path("M 54 86 Q 64 80 74 86", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 worried
def worried():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(brow(46, 42, 9, True))
    p.append(brow(82, 42, 9, True))
    p.append(m_wavy(84))
    p.append(tear(102, 44, 7))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 confused
def confused():
    p = []
    p += face()
    # olhos olhando para lados opostos
    p.append(circ_fill(46, 56, 8, WHITE))
    p.append(circ(46, 56, 8, "none", sw=4))
    p.append(circ_fill(82, 56, 8, WHITE))
    p.append(circ(82, 56, 8, "none", sw=4))
    p.append(circ_fill(49, 56, 3, OUTLINE))
    p.append(circ_fill(79, 56, 3, OUTLINE))
    p.append(brow(46, 40, 9, True))
    p.append(line(74, 48, 90, 44, OUTLINE, sw=5))
    p.append(path("M 48 84 Q 56 78 64 82 Q 72 86 80 80", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 thinking
def thinking():
    p = []
    p += face()
    # bolhas de pensamento (canto superior esquerdo)
    p.append(circ(18, 20, 8, BL, sw=4))
    p.append(circ(30, 32, 6, BL, sw=4))
    # olhos olhando para cima
    p.append(circ_fill(46, 54, 8, WHITE))
    p.append(circ(46, 54, 8, "none", sw=4))
    p.append(circ_fill(82, 54, 8, WHITE))
    p.append(circ(82, 54, 8, "none", sw=4))
    p.append(circ_fill(46, 51, 3, OUTLINE))
    p.append(circ_fill(82, 51, 3, OUTLINE))
    p.append(brow(82, 42, 9, True))
    p.append(m_line(82, 56, 72))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 nerd-face
def nerd_face():
    p = []
    p += face()
    # óculos redondos grandes
    p.append(circ(46, 56, 13, "none", sw=4))
    p.append(circ(82, 56, 13, "none", sw=4))
    p.append(line(59, 56, 69, 56, OUTLINE))
    p.append(line(33, 56, 20, 52, OUTLINE))
    p.append(line(95, 56, 108, 52, OUTLINE))
    p.append(eye(46, 56))
    p.append(eye(82, 56))
    # dentinho
    p.append(rect_fill(58, 80, 12, 10, 3, WHITE))
    p.append(rect(58, 80, 12, 10, 3, "none", sw=4))
    p.append(line(64, 80, 64, 90, OUTLINE))
    p.append(path("M 46 80 Q 52 84 58 82", "none", sw=4))
    p.append(path("M 70 82 Q 76 84 82 80", "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 angry
def angry():
    p = []
    p += face()
    p.append(brow_slant_down(38, 40, 54, 50))
    p.append(brow_slant_down(90, 40, 74, 50))
    p.append(eyes_dot())
    p.append(m_frown())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 angry-red
def angry_red():
    p = []
    p += face(base=R, shadow=RD, light=RL)
    p.append(brow_slant_down(38, 40, 54, 50))
    p.append(brow_slant_down(90, 40, 74, 50))
    p.append(eyes_dot())
    p.append(m_frown())
    # veia de raiva (cruz vermelha-escura na têmpora)
    p.append(line(102, 28, 102, 44, RD))
    p.append(line(94, 36, 110, 36, RD))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 rage
def rage():
    p = []
    p += face(base=R, shadow=RD, light=RL)
    p.append(brow_slant_down(36, 38, 56, 52))
    p.append(brow_slant_down(92, 38, 72, 52))
    p.append(circ_fill(46, 56, 9, WHITE))
    p.append(circ(46, 56, 9, "none", sw=4))
    p.append(circ_fill(82, 56, 9, WHITE))
    p.append(circ(82, 56, 9, "none", sw=4))
    p.append(circ_fill(46, 56, 4, OUTLINE))
    p.append(circ_fill(82, 56, 4, OUTLINE))
    p.append(m_open(64, 84, 13, 11))
    p.append(line(26, 32, 26, 48, RD))
    p.append(line(18, 40, 34, 40, RD))
    p.append(line(102, 32, 102, 48, RD))
    p.append(line(94, 40, 110, 40, RD))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 devil
def devil():
    p = []
    p += face(base=R, shadow=RD, light=RL)
    # chifres amarelos
    p.append(polygon("30,32 24,8 50,22", Y))
    p.append(polygon("98,32 104,8 78,22", Y))
    # cavanhaque
    p.append(polygon("56,106 72,106 64,112", OUTLINE, sw=4))
    p.append(brow_slant_down(38, 40, 54, 50))
    p.append(brow_slant_down(90, 40, 74, 50))
    p.append(eyes_dot())
    # sorriso mau com presa
    p.append(path("M 44 76 Q 64 92 84 76 Q 64 83 44 76 Z", WHITE, sw=4))
    p.append(polygon("72,82 78,82 75,90", WHITE, sw=4))
    p.append(sp(18, 104, 7))
    return "".join(p)

# ---------------------------------------------------------------- 38 angel
def angel():
    p = []
    p += face()
    # auréola
    p.append(ell(64, 14, 20, 5, YL, sw=4, stroke=OUTLINE))
    p.append(eyes_happy())
    p.append(m_smile())
    p.append(cheek(40, 72))
    p.append(cheek(88, 72))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 ghost
def ghost():
    d = ("M 14 112 L 14 64 A 50 54 0 0 1 114 64 L 114 112 "
         "Q 105 102 96 112 Q 87 102 78 112 Q 69 102 60 112 "
         "Q 51 102 42 112 Q 33 102 24 112 Q 19 107 14 112 Z")
    p = []
    p.append(path_fill(d, WHITE))
    p.append(ell(64, 100, 40, 8, NEUTRAL_MID))
    p.append(light_line(34, 36, 50, 26, NEUTRAL_LIGHT, sw=8))
    p.append(path(d, "none"))
    p.append(ell(46, 56, 6, 9, OUTLINE))
    p.append(ell(82, 56, 6, 9, OUTLINE))
    p.append(ell(64, 78, 7, 9, OUTLINE))
    p.append(cheek(38, 72, 7))
    p.append(cheek(90, 72, 7))
    p.append(sp(96, 32, 7))
    return "".join(p)

# ---------------------------------------------------------------- 40 skull
def skull():
    p = []
    p.append(circ_fill(64, 60, 50, WHITE))
    p.append(shadow_cap_circle(64, 60, 50, 60 + 22, NEUTRAL_MID))
    p.append(light_line(37, 33, 53, 25, NEUTRAL_LIGHT, sw=8))
    p.append(circ(64, 60, 50, "none"))
    # mandíbula
    p.append(rect_fill(46, 88, 36, 24, 8, WHITE))
    p.append(rect(46, 88, 36, 24, 8, "none", sw=4))
    p.append(circ_fill(46, 58, 9, OUTLINE))
    p.append(circ_fill(82, 58, 9, OUTLINE))
    p.append(polygon("58,76 70,76 64,86", OUTLINE, sw=4))
    p.append(line(56, 94, 56, 108, OUTLINE))
    p.append(line(64, 94, 64, 108, OUTLINE))
    p.append(line(72, 94, 72, 108, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 alien
def alien():
    d = ("M 16 62 A 48 48 0 0 1 112 62 "
         "Q 110 100 64 112 Q 18 100 16 62 Z")
    p = []
    # antenas
    p.append(line(46, 20, 38, 12, OUTLINE, sw=5))
    p.append(line(82, 20, 90, 12, OUTLINE, sw=5))
    p.append(circ_fill(38, 12, 4, GD))
    p.append(circ(38, 12, 4, "none", sw=4))
    p.append(circ_fill(90, 12, 4, GD))
    p.append(circ(90, 12, 4, "none", sw=4))
    p.append(path_fill(d, G))
    p.append(path_fill("M 20 92 Q 64 104 108 92 Q 100 108 64 112 Q 28 108 20 92 Z", GD))
    p.append(light_line(34, 34, 50, 26, GL, sw=8))
    p.append(path(d, "none"))
    # olhos amendoados
    p.append(path_fill("M 34 52 Q 46 40 58 52 Q 46 64 34 52 Z", OUTLINE))
    p.append(path_fill("M 70 52 Q 82 40 94 52 Q 82 64 70 52 Z", OUTLINE))
    p.append(circ_fill(48, 50, 3, WHITE))
    p.append(circ_fill(80, 50, 3, WHITE))
    p.append(m_line(84, 58, 70))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 robot-face
def robot_face():
    p = []
    # orelhas laterais
    p.append(rect_fill(8, 56, 8, 16, 4, NEUTRAL_DARK))
    p.append(rect(8, 56, 8, 16, 4, "none", sw=4))
    p.append(rect_fill(112, 56, 8, 16, 4, NEUTRAL_DARK))
    p.append(rect(112, 56, 8, 16, 4, "none", sw=4))
    # antena
    p.append(line(64, 18, 64, 12, OUTLINE, sw=5))
    p.append(circ_fill(64, 12, 4, R))
    # cabeça
    p.append(rect_fill(14, 18, 100, 92, 14, NEUTRAL_MID))
    p.append(rect_fill(14, 92, 100, 18, 8, NEUTRAL_DARK))
    p.append(light_line(28, 32, 44, 26, WHITE, sw=8))
    p.append(rect(14, 18, 100, 92, 14, "none"))
    # parafusos
    p.append(circ_fill(24, 32, 4, OUTLINE))
    p.append(circ_fill(104, 32, 4, OUTLINE))
    # olhos ciano
    p.append(rect_fill(36, 48, 18, 14, 5, C))
    p.append(rect(36, 48, 18, 14, 5, "none", sw=4))
    p.append(rect_fill(74, 48, 18, 14, 5, C))
    p.append(rect(74, 48, 18, 14, 5, "none", sw=4))
    # boca em grade
    p.append(line(46, 78, 82, 78, OUTLINE))
    p.append(line(46, 86, 82, 86, OUTLINE))
    p.append(line(46, 94, 82, 94, OUTLINE))
    p.append(sp(100, 100, 6))
    return "".join(p)

# ---------------------------------------------------------------- 43 clown
def clown():
    p = []
    p += face()
    # tufos de cabelo coloridos nas laterais
    p.append(circ_fill(17, 48, 9, O))
    p.append(circ(17, 48, 9, "none", sw=4))
    p.append(circ_fill(17, 74, 9, G))
    p.append(circ(17, 74, 9, "none", sw=4))
    p.append(circ_fill(111, 48, 9, B))
    p.append(circ(111, 48, 9, "none", sw=4))
    p.append(circ_fill(111, 74, 9, P))
    p.append(circ(111, 74, 9, "none", sw=4))
    # sobrancelhas azuis
    p.append(path("M 37 44 Q 46 36 55 44", "none", sw=4, stroke=B))
    p.append(path("M 73 44 Q 82 36 91 44", "none", sw=4, stroke=B))
    p.append(eyes_dot())
    # nariz vermelho
    p.append(circ_fill(64, 68, 9, R))
    p.append(circ(64, 68, 9, "none", sw=4))
    p.append(m_open_smile(y=80, w=20, depth=22))
    p.append(m_tongue_in(64, 90, 9, 4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 mime
def mime():
    p = []
    p += face(base=WHITE, shadow=NEUTRAL_MID, light=NEUTRAL_LIGHT)
    # boina preta
    p.append(path_fill("M 28 36 Q 36 8 64 8 Q 92 8 100 36 Q 64 24 28 36 Z", OUTLINE))
    p.append(path("M 28 36 Q 36 8 64 8 Q 92 8 100 36 Q 64 24 28 36 Z", "none", sw=4))
    p.append(eyes_dot())
    p.append(brow(46, 44, 9, True))
    p.append(brow(82, 44, 9, True))
    # lágrima preta na bochecha
    p.append(tear(88, 66, 8, fill=OUTLINE))
    p.append(m_frown(y=86, w=10, lift=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 zombie
def zombie():
    p = []
    p += face(base=G, shadow=GD, light=GL)
    # olho em X + olho normal
    p.append(line(39, 49, 53, 63, OUTLINE))
    p.append(line(39, 63, 53, 49, OUTLINE))
    p.append(eye(82, 56))
    # pontos de sutura na testa e na bochecha
    p.append(line(40, 34, 58, 30, OUTLINE))
    p.append(line(44, 30, 44, 38, OUTLINE))
    p.append(line(49, 29, 49, 37, OUTLINE))
    p.append(line(54, 28, 54, 36, OUTLINE))
    p.append(line(84, 84, 100, 80, OUTLINE))
    p.append(line(88, 80, 88, 88, OUTLINE))
    p.append(line(93, 79, 93, 87, OUTLINE))
    p.append(m_wavy())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 vampire
def vampire():
    p = []
    # capa atrás
    p.append(polygon("12,96 26,118 42,102", OUTLINE, sw=4))
    p.append(polygon("116,96 102,118 86,102", OUTLINE, sw=4))
    p += face(base=NEUTRAL_LIGHT, shadow=NEUTRAL_MID, light=WHITE)
    # cabelo com bico de viúva
    p.append(path_fill("M 16 56 Q 14 14 64 14 Q 114 14 112 56 "
                       "Q 96 32 80 36 Q 72 38 68 30 Q 64 40 60 30 "
                       "Q 56 38 48 36 Q 32 32 16 56 Z", OUTLINE))
    p.append(path("M 16 56 Q 14 14 64 14 Q 114 14 112 56 "
                  "Q 96 32 80 36 Q 72 38 68 30 Q 64 40 60 30 "
                  "Q 56 38 48 36 Q 32 32 16 56 Z", "none", sw=4))
    p.append(brow_slant_down(38, 40, 54, 50))
    p.append(brow_slant_down(90, 40, 74, 50))
    # olhos vermelhos
    p.append(circ_fill(46, 56, 5, R))
    p.append(circ_fill(82, 56, 5, R))
    p.append(m_line(84, 54, 74))
    # presas
    p.append(polygon("56,84 62,84 59,92", WHITE, sw=4))
    p.append(polygon("66,84 72,84 69,92", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 cowboy
def cowboy():
    p = []
    p += face()
    p.append(eyes_dot())
    p.append(m_smile())
    # chapéu: aba elíptica + copa + faixa
    p.append(ell(64, 28, 50, 9, O, sw=6, stroke=OUTLINE))
    p.append(path_fill("M 40 28 Q 42 10 64 10 Q 86 10 88 28 Z", O))
    p.append(path("M 40 28 Q 42 10 64 10 Q 86 10 88 28 Z", "none"))
    p.append(path("M 42 24 Q 64 30 86 24", "none", sw=4, stroke=OD))
    p.append(sp(20, 108, 7))
    return "".join(p)

# ---------------------------------------------------------------- 48 surprised
def surprised():
    p = []
    p += face()
    p.append(eyes_wide())
    p.append(brow(46, 40, 9, True))
    p.append(brow(82, 40, 9, True))
    p.append(m_open(64, 84, 8, 11))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 scared
def scared():
    p = []
    p += face()
    p.append(eyes_wide())
    p.append(brow(46, 40, 9, True))
    p.append(brow(82, 40, 9, True))
    p.append(tear(34, 44, 6))
    p.append(tear(94, 44, 6))
    p.append(m_wavy())
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 scream
def scream():
    p = []
    p += face()
    p.append(eyes_wide())
    p.append(brow(46, 40, 9, True))
    p.append(brow(82, 40, 9, True))
    # mãos nas bochechas
    p.append(circ_fill(28, 86, 10, YL))
    p.append(circ(28, 86, 10, "none", sw=4))
    p.append(circ_fill(100, 86, 10, YL))
    p.append(circ(100, 86, 10, "none", sw=4))
    p.append(m_open(64, 84, 12, 16))
    p.append(sp())
    return "".join(p)

FACES = [
    ("smile", smile), ("smile-big", smile_big), ("smile-wink", smile_wink),
    ("laugh", laugh), ("laugh-tears", laugh_tears), ("grin", grin),
    ("smirk", smirk), ("cool-face", cool_face), ("sunglasses-face", sunglasses_face),
    ("heart-eyes", heart_eyes), ("star-eyes", star_eyes), ("kiss", kiss),
    ("kiss-heart", kiss_heart), ("blush", blush), ("shy", shy),
    ("tongue", tongue), ("tongue-wink", tongue_wink), ("silly", silly),
    ("crazy", crazy), ("dizzy", dizzy), ("sleepy", sleepy), ("yawn", yawn),
    ("sick", sick), ("fever", fever), ("cry", cry), ("tears", tears),
    ("sad", sad), ("sad-tear", sad_tear), ("disappointed", disappointed),
    ("worried", worried), ("confused", confused), ("thinking", thinking),
    ("nerd-face", nerd_face), ("angry", angry), ("angry-red", angry_red),
    ("rage", rage), ("devil", devil), ("angel", angel), ("ghost", ghost),
    ("skull", skull), ("alien", alien), ("robot-face", robot_face),
    ("clown", clown), ("mime", mime), ("zombie", zombie), ("vampire", vampire),
    ("cowboy", cowboy), ("surprised", surprised), ("scared", scared),
    ("scream", scream),
]

if __name__ == "__main__":
    assert len(FACES) == 50, len(FACES)
    for name, fn in FACES:
        save(name, fn())
