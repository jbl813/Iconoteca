#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de GESTOS E MÃOS (source, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
Mão em tom de pele neutro (família laranja clara); manga colorida.
"""
import hashlib, json, math, os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
MANIFEST = os.path.join(BASE, "gestures_manifest.json")
os.makedirs(OUT, exist_ok=True)

SKIN = "#FFC9A3"      # pele (laranja claro da paleta)
SKIN_SH = "#FF8A3D"   # sombra da pele (base laranja)
SKIN_LT = "#FFFFFF"   # luz

def _load_manifest():
    try:
        with open(MANIFEST, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def save(name, inner):
    """Grava source/svg/<nome>.svg. Se o arquivo existir e não for meu
    (hash fora do manifesto), grava com sufixo -gestures sem sobrescrever.
    Arquivos meus de corridas anteriores são sobrescritos normalmente."""
    content = svg_wrap(inner, name)
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    man = _load_manifest()
    target, p = name, os.path.join(OUT, name + ".svg")
    if os.path.exists(p) and man.get(name) != _sha(p):
        target = name + "-gestures"
        p = os.path.join(OUT, target + ".svg")
        print("AVISO colisão:", name, "->", os.path.basename(p))
    if os.path.exists(p):
        if _sha(p) == digest:
            print(name, "ok (sem alteração)")
            return
        if man.get(target) != _sha(p):
            print("AVISO colisão inesperada em", os.path.basename(p),
                  "— não sobrescrevo")
            return
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    man[target] = digest
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1, sort_keys=True)
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def cap(x1, y1, x2, y2, w=13, fill=SKIN, sw=SW_MAIN, stroke=OUTLINE):
    """Cápsula (dedo/polegar/lápis) de (x1,y1) a (x2,y2), largura w."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    px, py = -uy * w / 2, ux * w / 2
    r = w / 2
    d = (f"M {x1+px:.1f} {y1+py:.1f} L {x2+px:.1f} {y2+py:.1f} "
         f"A {r:.1f} {r:.1f} 0 0 0 {x2-px:.1f} {y2-py:.1f} "
         f"L {x1-px:.1f} {y1-py:.1f} A {r:.1f} {r:.1f} 0 0 0 {x1+px:.1f} {y1+py:.1f} Z")
    return path(d, fill, sw=sw, stroke=stroke)

def finger(x, y_top, y_base=56, w=13):
    """Dedo vertical erguido, base em y_base (coberta pela palma)."""
    return cap(x, y_base, x, y_top, w)

def bump(x, y, r=7, fill=SKIN):
    """Dedo dobrado: protuberância redonda com contorno (base sob a palma)."""
    return circ_fill(x, y, r, fill) + circ(x, y, r, "none", sw=4)

def palm_blob(x, y, w, h, rx=16):
    """Palma: base, sombra inferior, luz superior-esquerda, contorno."""
    return [rect_fill(x, y, w, h, rx, SKIN),
            rect_fill(x + 6, y + h - 16, w - 12, 10, 5, SKIN_SH),
            light_line(x + 10, y + 16, x + 18, y + 8, SKIN_LT, sw=8),
            rect(x, y, w, h, rx, "none")]

def cuff(x, y, w, h, fam, rx=8):
    """Manga/punho colorido com sombra inferior e contorno."""
    base, dark, light = fam
    return [rect_fill(x, y, w, h, rx, base),
            rect_fill(x + 4, y + h - 9, w - 8, 5, 2, dark),
            rect(x, y, w, h, rx, "none")]

def nail(cx, cy, rx=5, ry=7, fill="#FF74B1"):
    """Unha: elipse colorida na ponta do dedo."""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>'

def heart(cx, cy, s, fill):
    """Coração centrado em (cx,cy), meia-largura s."""
    d = (f"M {cx} {cy+s*0.9} "
         f"C {cx-s*0.9} {cy+s*0.1} {cx-s} {cy-s*0.5} {cx-s*0.55} {cy-s*0.8} "
         f"C {cx-s*0.2} {cy-s} {cx} {cy-s*0.55} {cx} {cy-s*0.3} "
         f"C {cx} {cy-s*0.55} {cx+s*0.2} {cy-s} {cx+s*0.55} {cy-s*0.8} "
         f"C {cx+s} {cy-s*0.5} {cx+s*0.9} {cy+s*0.1} {cx} {cy+s*0.9} Z")
    return path(d, fill)

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

# ---------------------------------------------------------------- 1 thumbs-up
def thumbs_up():
    p = []
    p.append(cap(50, 58, 50, 16, 15))          # polegar para cima
    p.append(nail(50, 24, 5, 7))
    for x in (45, 58, 71, 84):
        p.append(bump(x, 48))                  # dedos dobrados
    p += palm_blob(36, 50, 56, 52)
    p.append(line(56, 66, 56, 80, OUTLINE))    # juntas
    p.append(line(70, 66, 70, 80, OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["azul"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 thumbs-down
def thumbs_down():
    p = []
    p.append(cap(50, 70, 50, 110, 15))         # polegar para baixo
    p.append(nail(50, 102, 5, 7))
    for x in (45, 58, 71, 84):
        p.append(bump(x, 80))                  # dedos dobrados
    p += palm_blob(36, 26, 56, 52)
    p.append(line(56, 48, 56, 62, OUTLINE))
    p.append(line(70, 48, 70, 62, OUTLINE))
    p += cuff(38, 10, 52, 22, FAM["verde"])
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 3 ok-hand
def ok_hand():
    p = []
    p.append(circ(46, 34, 11, "none", sw=6))   # anel polegar+indicador
    p.append(cap(42, 58, 40, 44, 13))          # polegar (lado do anel)
    p.append(finger(58, 16))
    p.append(finger(71, 20))
    p.append(finger(84, 28, w=11))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 victory-hand
def victory_hand():
    p = []
    p.append(finger(45, 14))
    p.append(finger(58, 14))
    p.append(bump(71, 48))
    p.append(bump(84, 50))
    p.append(cap(38, 70, 60, 58, 13))          # polegar segurando os dobrados
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["roxo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 rock-hand
def rock_hand():
    p = []
    p.append(finger(45, 14))
    p.append(finger(84, 20, w=11))
    p.append(bump(58, 48))
    p.append(bump(71, 48))
    p.append(cap(38, 68, 58, 60, 13))          # polegar segurando os dobrados
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["vermelho"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 call-me-hand
def call_me_hand():
    p = []
    p.append(cap(38, 56, 18, 28, 14))          # polegar para cima-esquerda
    p.append(nail(22, 32, 5, 7))
    p.append(cap(38, 84, 18, 108, 12))         # mindinho para baixo-esquerda
    p.append(nail(20, 104, 4, 6))
    p += palm_blob(30, 46, 52, 46)
    p.append(line(66, 60, 78, 60, OUTLINE))    # dedos dobrados (linhas)
    p.append(line(66, 76, 78, 76, OUTLINE))
    p += cuff(78, 50, 36, 38, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 pointing-up
def pointing_up():
    p = []
    p.append(finger(45, 12))
    for x in (58, 71, 84):
        p.append(bump(x, 48))
    p.append(cap(38, 70, 60, 58, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 pointing-down
def pointing_down():
    p = []
    p.append(cap(58, 72, 58, 112, 13))         # indicador para baixo
    p.append(nail(58, 104, 5, 7))
    for x in (45, 71, 84):
        p.append(bump(x, 80))
    p.append(cap(38, 58, 62, 68, 13))          # polegar atravessado
    p += palm_blob(36, 26, 56, 52)
    p += cuff(38, 10, 52, 22, FAM["ciano"])
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 9 pointing-left
def pointing_left():
    p = []
    p.append(cap(48, 58, 14, 58, 13))          # indicador para a esquerda
    p.append(nail(22, 58, 7, 5))
    for x in (62, 76, 90):
        p.append(bump(x, 38, 6))               # dedos dobrados (topo)
    p += palm_blob(46, 36, 52, 44)
    p.append(cap(56, 80, 78, 88, 13))          # polegar embaixo
    p += cuff(92, 40, 26, 36, FAM["roxo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 pointing-right
def pointing_right():
    p = []
    p.append(cap(80, 58, 114, 58, 13))         # indicador para a direita
    p.append(nail(106, 58, 7, 5))
    for x in (38, 52, 66):
        p.append(bump(x, 38, 6))               # dedos dobrados (topo)
    p += palm_blob(30, 36, 52, 44)
    p.append(cap(50, 80, 72, 88, 13))          # polegar embaixo
    p += cuff(10, 40, 26, 36, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 open-hand
def open_hand():
    p = []
    p.append(cap(42, 54, 30, 22, 13))          # dedos abertos em leque
    p.append(cap(54, 52, 48, 14, 13))
    p.append(cap(66, 52, 66, 12, 13))
    p.append(cap(78, 52, 84, 16, 13))
    p.append(cap(88, 54, 100, 28, 11))
    p.append(cap(38, 68, 22, 48, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p.append(path("M 48 72 Q 64 80 80 72", "none", sw=4, stroke=OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["azul"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 raised-hand
def raised_hand():
    p = []
    for x, yt in ((45, 16), (58, 12), (71, 12), (84, 16)):
        p.append(finger(x, yt))
    p.append(cap(38, 66, 24, 48, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p.append(path("M 16 44 Q 10 60 16 76", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 112 44 Q 118 60 112 76", "none", sw=4, stroke=OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 waving-hand
def waving_hand():
    p = []
    p.append(cap(42, 54, 32, 20, 13))          # dedos abertos em leque
    p.append(cap(54, 52, 48, 14, 13))
    p.append(cap(66, 52, 66, 14, 13))
    p.append(cap(78, 52, 84, 14, 13))
    p.append(cap(88, 54, 98, 26, 11))
    p.append(cap(38, 68, 22, 48, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p.append(path("M 104 40 Q 112 56 104 72", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 112 36 Q 120 56 112 76", "none", sw=4, stroke=OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["roxo"])
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 14 clapping-hands
def clapping_hands():
    p = []
    # mão esquerda (dedos para cima-esquerda)
    p.append(cap(30, 52, 22, 24, 12))
    p.append(cap(40, 50, 38, 16, 12))
    p.append(cap(50, 50, 54, 18, 12))
    p += palm_blob(18, 48, 40, 44, 14)
    p.append(cap(52, 70, 62, 56, 12))          # polegar p/ o centro
    p += cuff(20, 88, 36, 20, FAM["azul"])
    # mão direita (dedos para cima-direita)
    p.append(cap(98, 52, 106, 24, 12))
    p.append(cap(88, 50, 90, 16, 12))
    p.append(cap(78, 50, 74, 18, 12))
    p += palm_blob(70, 48, 40, 44, 14)
    p.append(cap(76, 70, 66, 56, 12))          # polegar p/ o centro
    p += cuff(72, 88, 36, 20, FAM["verde"])
    p.append(path("M 52 14 Q 64 8 76 14", "none", sw=4, stroke=OUTLINE))
    p.append(sp(64, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 15 praying-hands
def praying_hands():
    p = []
    p.append(cap(36, 54, 32, 20, 12))          # dedos da mão esquerda
    p.append(cap(46, 54, 46, 14, 12))
    p.append(cap(56, 54, 58, 18, 12))
    p.append(cap(92, 54, 96, 20, 12))          # dedos da mão direita
    p.append(cap(82, 54, 82, 14, 12))
    p.append(cap(72, 54, 70, 18, 12))
    p += palm_blob(28, 52, 32, 52, 14)
    p += palm_blob(68, 52, 32, 52, 14)
    p.append(cap(58, 78, 50, 62, 12))          # polegares juntos
    p.append(cap(70, 78, 78, 62, 12))
    p += cuff(30, 98, 28, 20, FAM["amarelo"])
    p += cuff(70, 98, 28, 20, FAM["amarelo"])
    p.append(sp(14, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 16 shaking-hands
def shaking_hands():
    p = []
    p += palm_blob(26, 50, 40, 40, 14)         # mão esquerda
    p += palm_blob(62, 50, 40, 40, 14)         # mão direita (por cima)
    p.append(cap(58, 56, 58, 74, 10))          # dedos entrelaçados
    p.append(cap(66, 58, 66, 76, 10))
    p.append(cap(74, 56, 74, 74, 10))
    p.append(cap(60, 86, 74, 78, 12))          # polegar do aperto
    p += cuff(6, 56, 22, 28, FAM["azul"])
    p += cuff(98, 56, 22, 28, FAM["vermelho"])
    p.append(path("M 54 40 Q 64 34 74 40", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 fist
def fist():
    p = []
    for x, y in ((45, 44), (58, 42), (71, 42), (84, 44)):
        p.append(bump(x, y, 8))                 # juntas dos dedos
    p += palm_blob(36, 44, 56, 52, 16)
    for x in (52, 64, 76):
        p.append(line(x, 58, x, 68, OUTLINE))   # separadores dos dedos
    p.append(cap(38, 74, 78, 74, 13))          # polegar atravessado
    p.append(nail(72, 74, 7, 5))
    p += cuff(38, 92, 52, 24, FAM["azul"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 fist-bump
def fist_bump():
    p = []
    for x, y in ((18, 48), (30, 46), (42, 46)):
        p.append(bump(x, y, 7))                 # punho esquerdo
    p += palm_blob(10, 48, 44, 44, 14)
    p.append(cap(50, 70, 62, 62, 12))
    for x, y in ((86, 46), (98, 46), (110, 48)):
        p.append(bump(x, y, 7))                 # punho direito
    p += palm_blob(74, 48, 44, 44, 14)
    p.append(cap(78, 70, 66, 62, 12))
    p += cuff(12, 88, 40, 20, FAM["azul"])
    p += cuff(76, 88, 40, 20, FAM["vermelho"])
    p.append(spark(64, 32, 9))                  # impacto no meio
    return "".join(p)

# ---------------------------------------------------------------- 19 raised-fist
def raised_fist():
    p = []
    for x, y in ((45, 36), (58, 34), (71, 34), (84, 36)):
        p.append(bump(x, y, 8))
    p += palm_blob(36, 36, 56, 48, 16)
    for x in (52, 64, 76):
        p.append(line(x, 50, x, 60, OUTLINE))
    p.append(cap(40, 62, 76, 62, 13))          # polegar atravessado
    p.append(nail(70, 62, 7, 5))
    p += cuff(38, 80, 52, 36, FAM["verde"])     # manga longa
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 hand-tiny
def hand_tiny():
    p = []
    p.append(cap(52, 54, 52, 26, 13))          # indicador para cima
    p.append(cap(42, 60, 54, 30, 13))          # polegar quase tocando a ponta
    p.append(bump(71, 48))
    p.append(bump(84, 48))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["rosa"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 pinching-hand
def pinching_hand():
    p = []
    p.append(cap(58, 54, 58, 22, 13))          # indicador para cima
    p.append(cap(44, 60, 58, 26, 13))          # polegar tocando a ponta
    p.append(circ_fill(58, 16, 5, FAM["amarelo"][0]))  # objeto pinçado
    p.append(circ(58, 16, 5, "none", sw=4))
    p.append(bump(72, 48))
    p.append(bump(84, 48))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["ciano"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 palm-up
def palm_up():
    p = []
    p.append(cap(86, 62, 114, 62, 12))         # dedos para a direita
    p.append(cap(86, 72, 116, 72, 12))
    p.append(cap(86, 82, 112, 82, 11))
    p.append(cap(36, 60, 20, 46, 12))          # polegar para cima
    p.append(nail(22, 48, 5, 7))
    p += palm_blob(30, 54, 56, 36, 14)
    p.append(line(42, 72, 74, 72, OUTLINE))    # linha da palma
    p += cuff(8, 58, 24, 28, FAM["azul"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 palm-down
def palm_down():
    p = []
    p.append(cap(86, 62, 114, 62, 12))         # dedos para a direita
    p.append(cap(86, 72, 116, 72, 12))
    p.append(cap(86, 82, 112, 82, 11))
    p += palm_blob(30, 54, 56, 36, 14)
    p.append(rect_fill(36, 58, 44, 8, 4, SKIN_SH))  # dorso sombreado
    p.append(line(94, 60, 94, 84, OUTLINE))    # juntas dos dedos
    p.append(line(104, 60, 104, 84, OUTLINE))
    p.append(cap(38, 88, 26, 102, 12))         # polegar embaixo
    p.append(nail(28, 100, 5, 7))
    p += cuff(8, 58, 24, 28, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 hand-heart
def hand_heart():
    p = []
    p.append(heart(64, 58, 26, FAM["rosa"][0]))  # coração no centro
    p.append(cap(22, 82, 36, 46, 12))          # indicador esquerdo
    p.append(cap(106, 82, 92, 46, 12))         # indicador direito
    p += palm_blob(14, 80, 30, 30, 12)
    p += palm_blob(84, 80, 30, 30, 12)
    p.append(cap(40, 88, 56, 76, 11))          # polegares p/ o coração
    p.append(cap(88, 88, 72, 76, 11))
    p += cuff(12, 104, 32, 14, FAM["azul"])
    p += cuff(84, 104, 32, 14, FAM["azul"])
    p.append(sp(16, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 love-you-hand
def love_you_hand():
    p = []
    p.append(finger(45, 14))
    p.append(finger(84, 20, w=11))
    p.append(bump(58, 48))
    p.append(bump(71, 48))
    p.append(cap(38, 68, 20, 52, 13))          # polegar aberto
    p.append(nail(22, 54, 5, 7))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 crossed-fingers
def crossed_fingers():
    p = []
    p.append(cap(64, 54, 74, 14, 13))          # médio inclinado p/ direita
    p.append(cap(50, 54, 42, 16, 13))          # indicador cruzando p/ esquerda
    p.append(bump(76, 48, 6))
    p.append(bump(86, 48, 6))
    p.append(cap(38, 70, 60, 58, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["roxo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 vulcan-hand
def vulcan_hand():
    p = []
    p.append(cap(46, 54, 36, 16, 13))          # par esquerdo (indicador+médio)
    p.append(cap(60, 54, 54, 12, 13))
    p.append(cap(74, 54, 84, 14, 13))          # par direito (anelar+mindinho)
    p.append(cap(86, 54, 98, 20, 11))
    p.append(cap(38, 70, 22, 54, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["ciano"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 writing-hand
def writing_hand():
    p = []
    p.append(cap(28, 102, 76, 42, 12, fill=FAM["amarelo"][0]))  # lápis
    p.append(polygon("20,110 36,106 26,118", FAM["laranja"][0], sw=4))
    p.append(polygon("24,112 30,110 26,118", OUTLINE, sw=4))
    p.append(cap(76, 42, 84, 32, 12, fill=FAM["rosa"][0]))      # borracha
    for x, y in ((50, 52), (62, 50), (74, 52)):
        p.append(bump(x, y, 6))                 # dedos segurando
    p += palm_blob(42, 52, 44, 44, 14)
    p.append(cap(46, 66, 66, 58, 12))           # polegar sobre o lápis
    p += cuff(44, 92, 40, 18, FAM["azul"])
    p.append(line(12, 118, 46, 118, OUTLINE, sw=4))  # linha escrita
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 nail-polish
def nail_polish():
    p = []
    for x, yt, w in ((45, 20, 13), (58, 14, 13), (71, 14, 13), (84, 20, 11)):
        p.append(finger(x, yt, w=w))
    p.append(nail(45, 26, 5, 7, fill=FAM["vermelho"][0]))
    p.append(nail(58, 20, 5, 7))
    p.append(nail(71, 20, 5, 7, fill=FAM["vermelho"][0]))
    p.append(nail(84, 26, 5, 7))
    p.append(cap(38, 66, 22, 48, 13))          # polegar
    p.append(nail(24, 50, 5, 7, fill=FAM["vermelho"][0]))
    p += palm_blob(36, 50, 56, 52)
    p.append(rect_fill(92, 88, 20, 24, 6, FAM["vermelho"][0]))  # frasco
    p.append(rect(92, 88, 20, 24, 6, "none", sw=4))
    p.append(rect_fill(96, 96, 12, 8, 2, WHITE))
    p.append(rect(97, 80, 10, 10, 3, OUTLINE, sw=4))  # tampa
    p += cuff(38, 96, 52, 22, FAM["azul"])
    p.append(sp(16, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 30 stop-hand
def stop_hand():
    p = []
    for x, yt in ((45, 20), (58, 16), (71, 16), (84, 20)):
        p.append(finger(x, yt))
    p.append(cap(38, 68, 24, 52, 13))          # polegar
    p += palm_blob(36, 52, 56, 50, 16)
    p.append(line(52, 72, 52, 84, OUTLINE))    # linhas da palma
    p.append(line(66, 72, 66, 84, OUTLINE))
    p += cuff(38, 98, 52, 20, FAM["vermelho"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 high-five
def high_five():
    p = []
    p.append(cap(42, 54, 30, 22, 13))          # dedos abertos em leque
    p.append(cap(54, 52, 48, 14, 13))
    p.append(cap(66, 52, 66, 12, 13))
    p.append(cap(78, 52, 84, 16, 13))
    p.append(cap(88, 54, 100, 28, 11))
    p.append(cap(38, 68, 22, 48, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p.append(path("M 16 44 Q 10 60 16 76", "none", sw=4, stroke=OUTLINE))
    p.append(path("M 112 44 Q 118 60 112 76", "none", sw=4, stroke=OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["verde"])
    p.append(sp(110, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 32 middle-finger
def middle_finger():
    p = []
    p.append(finger(58, 12))                   # dedo do meio erguido
    for x in (45, 71, 84):
        p.append(bump(x, 48))
    p.append(cap(38, 70, 60, 58, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["roxo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 palm
def palm():
    p = []
    for x, yt in ((45, 22), (58, 18), (71, 18), (84, 22)):
        p.append(finger(x, yt))
    p.append(cap(36, 70, 22, 54, 13))          # polegar
    p += palm_blob(36, 50, 56, 54, 16)
    p.append(path("M 48 72 Q 64 80 80 72", "none", sw=4, stroke=OUTLINE))
    p.append(line(64, 80, 64, 94, OUTLINE))    # linhas da palma
    p += cuff(38, 100, 52, 18, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 finger-heart
def finger_heart():
    p = []
    p.append(cap(56, 56, 56, 26, 13))          # indicador para cima
    p.append(cap(42, 62, 62, 30, 13))          # polegar cruzando
    p.append(heart(62, 20, 12, FAM["rosa"][0]))  # mini coração nas pontas
    p.append(bump(72, 50, 6))
    p.append(bump(86, 50, 6))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["ciano"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 hand-pointing
def hand_pointing():
    p = []
    p.append(cap(74, 66, 112, 28, 13))         # indicador na diagonal
    p.append(nail(104, 36, 7, 5))
    p.append(bump(40, 58, 6))                  # dedos dobrados (topo)
    p.append(bump(54, 58, 6))
    p += palm_blob(30, 58, 48, 44, 16)
    p.append(cap(44, 98, 64, 104, 12))         # polegar embaixo
    p += cuff(8, 62, 24, 36, FAM["azul"])
    p.append(sp(16, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 36 hand-fingers
def hand_fingers():
    p = []
    p.append(cap(44, 54, 30, 18, 13))          # cinco dedos em leque
    p.append(cap(56, 52, 50, 12, 13))
    p.append(cap(68, 52, 70, 12, 13))
    p.append(cap(80, 52, 90, 16, 13))
    p.append(cap(90, 54, 106, 26, 11))
    p += palm_blob(36, 52, 56, 48, 16)
    p += cuff(38, 96, 52, 22, FAM["rosa"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 hand-pinky
def hand_pinky():
    p = []
    p.append(cap(84, 54, 84, 16, 11))          # mindinho erguido
    p.append(nail(84, 22, 4, 6))
    for x in (45, 58, 71):
        p.append(bump(x, 48))
    p.append(cap(38, 70, 60, 58, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 hand-finger-gun
def hand_finger_gun():
    p = []
    p.append(cap(76, 58, 116, 58, 12))         # indicador ("cano")
    p.append(nail(110, 58, 7, 5))
    p.append(cap(40, 52, 40, 22, 13))          # polegar ("cão")
    p.append(nail(40, 28, 5, 7))
    p += palm_blob(30, 50, 48, 40, 14)
    p.append(bump(76, 70, 6))                  # dedos dobrados (lado)
    p.append(bump(76, 82, 6))
    p += cuff(8, 54, 24, 32, FAM["vermelho"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 hand-phone
def hand_phone():
    p = []
    p.append(cap(48, 52, 48, 16, 14))          # polegar p/ cima (orelha)
    p.append(nail(48, 22, 5, 7))
    p.append(bump(60, 46, 7))                  # dedos dobrados
    p.append(bump(72, 46, 7))
    p += palm_blob(36, 46, 56, 52, 16)
    p += cuff(38, 94, 52, 20, FAM["azul"])
    p.append(cap(80, 94, 80, 114, 11))         # mindinho p/ baixo (boca)
    p.append(nail(80, 108, 4, 6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 hand-blessing
def hand_blessing():
    p = []
    p.append(cap(54, 54, 52, 14, 13))          # indicador+médio juntos
    p.append(cap(68, 54, 68, 14, 13))
    p.append(bump(78, 48, 6))
    p.append(bump(86, 48, 6))
    p.append(cap(38, 70, 62, 60, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 hand-greeting
def hand_greeting():
    p = []
    for x, yt in ((45, 18), (58, 14), (71, 14), (84, 18)):
        p.append(finger(x, yt))                # dedos juntos
    p.append(cap(38, 66, 24, 50, 13))          # polegar
    p += palm_blob(36, 50, 56, 52)
    p.append(path("M 104 40 Q 112 56 104 72", "none", sw=4, stroke=OUTLINE))
    p += cuff(38, 96, 52, 22, FAM["roxo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 hand-snap
def hand_snap():
    p = []
    p.append(cap(50, 54, 50, 18, 13))          # indicador erguido
    p.append(cap(64, 54, 64, 36, 13))          # médio dobrado
    p.append(cap(44, 58, 64, 34, 13))          # polegar pressionando
    p.append(bump(76, 48, 6))
    p.append(bump(86, 48, 6))
    p.append(line(70, 26, 78, 20, OUTLINE, sw=4))  # estalo (movimento)
    p.append(line(72, 32, 80, 30, OUTLINE, sw=4))
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["ciano"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 hand-counting
def hand_counting():
    p = []
    for x, yt in ((45, 16), (58, 12), (71, 16)):
        p.append(finger(x, yt))                # três dedos (contando)
    p.append(bump(84, 48))
    p.append(cap(38, 70, 60, 58, 13))          # polegar atravessado
    p += palm_blob(36, 50, 56, 52)
    p += cuff(38, 96, 52, 22, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 hand-holding
def hand_holding():
    p = []
    # mão esquerda (manga azul), dedos p/ a direita
    p.append(cap(64, 50, 92, 50, 11))
    p.append(cap(64, 62, 94, 62, 11))
    p.append(cap(64, 74, 90, 74, 10))
    p += palm_blob(26, 40, 40, 40, 14)
    p.append(cap(34, 76, 50, 68, 12))          # polegar esquerdo
    p += cuff(6, 44, 22, 30, FAM["azul"])
    # mão direita (manga vermelha), dedos p/ a esquerda, alturas alternadas
    p.append(cap(64, 60, 36, 60, 11))
    p.append(cap(64, 72, 34, 72, 11))
    p.append(cap(64, 84, 38, 84, 10))
    p += palm_blob(62, 54, 40, 40, 14)
    p.append(cap(94, 60, 78, 68, 12))          # polegar direito
    p += cuff(100, 54, 22, 30, FAM["vermelho"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 hand-giving
def hand_giving():
    p = []
    p.append(heart(64, 26, 14, FAM["rosa"][0]))  # coração ofertado
    p.append(cap(86, 66, 114, 66, 12))         # dedos para a direita
    p.append(cap(86, 76, 116, 76, 12))
    p.append(cap(86, 86, 112, 86, 11))
    p.append(cap(36, 64, 20, 50, 12))          # polegar
    p += palm_blob(30, 58, 56, 36, 14)
    p += cuff(8, 62, 24, 28, FAM["amarelo"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 hand-receiving
def hand_receiving():
    p = []
    p.append(cap(22, 62, 18, 36, 11))          # dedos da mão esquerda
    p.append(cap(34, 60, 32, 30, 11))
    p.append(cap(46, 60, 48, 32, 11))
    p.append(cap(80, 60, 78, 32, 11))          # dedos da mão direita
    p.append(cap(92, 60, 94, 30, 11))
    p.append(cap(104, 62, 108, 36, 11))
    p += palm_blob(14, 60, 46, 36, 14)
    p += palm_blob(68, 60, 46, 36, 14)
    p.append(cap(58, 88, 50, 72, 11))          # polegares p/ o centro
    p.append(cap(70, 88, 78, 72, 11))
    p += cuff(16, 92, 42, 18, FAM["azul"])
    p += cuff(70, 92, 42, 18, FAM["azul"])
    p.append(sp(64, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 47 hand-support
def hand_support():
    p = []
    d, _pts = star5_path(56, 34, 16, 7)        # estrela sustentada
    p.append(path(d, FAM["amarelo"][0]))
    p.append(cap(84, 74, 112, 74, 11))         # dedos para a direita
    p.append(cap(84, 84, 110, 84, 11))
    p.append(cap(84, 94, 106, 94, 10))
    p.append(cap(34, 70, 20, 58, 12))          # polegar
    p += palm_blob(28, 66, 56, 34, 14)
    p += cuff(8, 70, 22, 26, FAM["verde"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 hand-helping
def hand_helping():
    p = []
    p.append(cap(46, 46, 46, 66, 12))          # mão de cima (dedos p/ baixo)
    p.append(cap(60, 48, 60, 70, 12))
    p.append(cap(74, 46, 74, 66, 12))
    p.append(cap(38, 40, 24, 30, 12))          # polegar da mão de cima
    p += palm_blob(36, 8, 56, 40, 14)
    p.append(cap(54, 82, 54, 66, 12))          # mão de baixo (dedos p/ cima)
    p.append(cap(68, 82, 68, 62, 12))
    p.append(cap(82, 82, 82, 66, 12))
    p.append(cap(90, 84, 104, 74, 12))         # polegar da mão de baixo
    p += palm_blob(36, 80, 56, 40, 14)
    p += cuff(38, 102, 52, 16, FAM["vermelho"])
    p.append(sp(112, 16, 7))
    return "".join(p)

# ---------------------------------------------------------------- 49 hand-care
def hand_care():
    p = []
    p.append(heart(64, 46, 15, FAM["rosa"][0]))  # coração cuidado
    p.append(cap(24, 68, 20, 44, 11))          # dedos da mão esquerda
    p.append(cap(36, 66, 34, 38, 11))
    p.append(cap(48, 66, 50, 42, 11))
    p.append(cap(104, 68, 108, 44, 11))        # dedos da mão direita
    p.append(cap(92, 66, 94, 38, 11))
    p.append(cap(80, 66, 78, 42, 11))
    p += palm_blob(16, 66, 44, 32, 14)
    p += palm_blob(68, 66, 44, 32, 14)
    p.append(cap(56, 90, 62, 72, 11))          # polegares p/ o coração
    p.append(cap(72, 90, 66, 72, 11))
    p += cuff(18, 94, 40, 16, FAM["rosa"])
    p += cuff(70, 94, 40, 16, FAM["rosa"])
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 hand-protect
def hand_protect():
    p = []
    p.append(cap(44, 74, 44, 90, 12))          # dedos cobrindo (p/ baixo)
    p.append(cap(58, 76, 58, 92, 12))
    p.append(cap(72, 76, 72, 92, 12))
    p.append(cap(86, 74, 86, 90, 11))
    p += palm_blob(34, 36, 60, 40, 16)
    p.append(cap(36, 52, 22, 40, 12))          # polegar
    p += cuff(46, 10, 36, 28, FAM["azul"])
    p.append(heart(64, 102, 12, FAM["vermelho"][0]))  # coração visível abaixo
    p.append(sp())
    return "".join(p)

GESTURES = [
    ("thumbs-up", thumbs_up), ("thumbs-down", thumbs_down), ("ok-hand", ok_hand),
    ("victory-hand", victory_hand), ("rock-hand", rock_hand),
    ("call-me-hand", call_me_hand), ("pointing-up", pointing_up),
    ("pointing-down", pointing_down), ("pointing-left", pointing_left),
    ("pointing-right", pointing_right), ("open-hand", open_hand),
    ("raised-hand", raised_hand), ("waving-hand", waving_hand),
    ("clapping-hands", clapping_hands), ("praying-hands", praying_hands),
    ("shaking-hands", shaking_hands), ("fist", fist), ("fist-bump", fist_bump),
    ("raised-fist", raised_fist), ("hand-tiny", hand_tiny),
    ("pinching-hand", pinching_hand), ("palm-up", palm_up), ("palm-down", palm_down),
    ("hand-heart", hand_heart), ("love-you-hand", love_you_hand),
    ("crossed-fingers", crossed_fingers), ("vulcan-hand", vulcan_hand),
    ("writing-hand", writing_hand), ("nail-polish", nail_polish),
    ("stop-hand", stop_hand), ("high-five", high_five),
    ("middle-finger", middle_finger), ("palm", palm),
    ("finger-heart", finger_heart), ("hand-pointing", hand_pointing),
    ("hand-fingers", hand_fingers), ("hand-pinky", hand_pinky),
    ("hand-finger-gun", hand_finger_gun), ("hand-phone", hand_phone),
    ("hand-blessing", hand_blessing), ("hand-greeting", hand_greeting),
    ("hand-snap", hand_snap), ("hand-counting", hand_counting),
    ("hand-holding", hand_holding), ("hand-giving", hand_giving),
    ("hand-receiving", hand_receiving), ("hand-support", hand_support),
    ("hand-helping", hand_helping), ("hand-care", hand_care),
    ("hand-protect", hand_protect),
]

if __name__ == "__main__":
    assert len(GESTURES) == 50, len(GESTURES)
    for name, fn in GESTURES:
        save(name, fn())
