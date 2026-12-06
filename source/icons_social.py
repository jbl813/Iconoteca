#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de REDES SOCIAIS E COMUNICAÇÃO (Expansão 2).
Estilo Lineal Color, derivado do kit do Pacote 1 (emojis-p1/kit.py):
contorno #1B2433 sw=6, detalhes sw=4, paleta fechada, objeto apertado
100-112. Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg
(sem sobrescrever arquivos de outras levas: em caso de colisão, usa o
sufixo -social). Tudo genérico: sem logotipos de marcas.
"""
import hashlib, json, os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

# Manifesto de propriedade: {arquivo em source/svg: sha256 do conteúdo
# gravado por ESTA leva}. Um arquivo que existe em source/svg e não está
# no manifesto não é desta leva e nunca é sobrescrito.
MANIFEST = os.path.join(BASE, "social-files.json")
try:
    with open(MANIFEST, encoding="utf-8") as _f:
        MAN = json.load(_f)
except Exception:
    MAN = {}

def save(name, inner):
    data = svg_wrap(inner, name)
    digest = hashlib.sha256(data.encode("utf-8")).hexdigest()
    for fname in (name + ".svg", name + "-social.svg"):
        p = os.path.join(OUT, fname)
        if os.path.exists(p):
            with open(p, "rb") as f:
                cur = hashlib.sha256(f.read()).hexdigest()
            if cur == digest:
                print(name, "ok (já existe, idêntico)")
                MAN[fname] = cur
                return p
            if MAN.get(fname) == cur:
                # arquivo desta leva, de execução anterior: atualiza
                with open(p, "w", encoding="utf-8") as f:
                    f.write(data)
                print(name, os.path.getsize(p), "bytes (atualizado)")
                MAN[fname] = digest
                return p
            # existe e não é desta leva: tenta o próximo nome
            print("COLISAO:", name, "->", name + "-social.svg",
                  "(o arquivo", fname, "não é desta leva)")
            continue
        with open(p, "w", encoding="utf-8") as f:
            f.write(data)
        print(name, os.path.getsize(p), "bytes")
        MAN[fname] = digest
        return p
    print("ERRO:", name, "não foi possível gravar (colisão dupla)")
    return None

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def shadow_rect(x, y, w, h, rx, color, frac=0.62):
    """Faixa de sombra na metade inferior de um retângulo arredondado."""
    return path_fill(
        f"M {x} {y+h*frac} L {x+w} {y+h*frac} L {x+w} {y+h-rx} "
        f"Q {x+w} {y+h} {x+w-rx} {y+h} L {x+rx} {y+h} Q {x} {y+h} {x} {y+h-rx} Z",
        color)

def bubble(x, y, w, h, rx, base, shadow, light, tail="bl"):
    """Bolha de chat: base, sombra inferior, luz, contorno, rabinho."""
    p = [rect_fill(x, y, w, h, rx, base),
         shadow_rect(x, y, w, h, rx, shadow),
         light_line(x + 14, y + 16, x + 30, y + 8, light, sw=8)]
    if tail == "bl":
        p.append(polygon(f"{x+16},{y+h-2} {x+36},{y+h-2} {x+20},{y+h+18}",
                         base, stroke=None))
    elif tail == "br":
        p.append(polygon(f"{x+w-36},{y+h-2} {x+w-16},{y+h-2} {x+w-20},{y+h+18}",
                         base, stroke=None))
    p.append(rect(x, y, w, h, rx, "none"))
    if tail == "bl":
        p.append(polyline(f"{x+16},{y+h-2} {x+20},{y+h+18} {x+36},{y+h-2}",
                          OUTLINE, 4))
    elif tail == "br":
        p.append(polyline(f"{x+w-36},{y+h-2} {x+w-20},{y+h+18} {x+w-16},{y+h-2}",
                          OUTLINE, 4))
    return p

def heart_d(cx, cy, s):
    return (f"M {cx} {cy+0.75*s} "
            f"C {cx-1.05*s} {cy+0.1*s} {cx-0.85*s} {cy-0.62*s} {cx-0.38*s} {cy-0.62*s} "
            f"C {cx-0.12*s} {cy-0.62*s} {cx} {cy-0.38*s} {cx} {cy-0.22*s} "
            f"C {cx} {cy-0.38*s} {cx+0.12*s} {cy-0.62*s} {cx+0.38*s} {cy-0.62*s} "
            f"C {cx+0.85*s} {cy-0.62*s} {cx+1.05*s} {cy+0.1*s} {cx} {cy+0.75*s} Z")

def heart(cx, cy, s, base, shadow, light):
    p = [path_fill(heart_d(cx, cy, s), base),
         path_fill(f"M {cx-0.4*s} {cy+0.3*s} Q {cx} {cy+0.12*s} {cx+0.4*s} {cy+0.3*s} "
                   f"Q {cx} {cy+0.62*s} {cx-0.4*s} {cy+0.3*s} Z", shadow),
         light_line(round(cx - 0.55 * s), round(cy - 0.35 * s),
                    round(cx - 0.25 * s), round(cy - 0.5 * s), light, sw=8),
         path(heart_d(cx, cy, s), "none")]
    return p

def person(cx, cy, r, wb, base, shadow, light):
    """Busto de pessoa: tronco (retângulo de topo arredondado) + cabeça."""
    top = round(cy + r * 0.5)
    bot = cy + 44
    p = [rect_fill(cx - wb, top, 2 * wb, bot - top, 12, base),
         rect_fill(cx - wb, bot - 12, 2 * wb, 12, 6, shadow),
         rect(cx - wb, top, 2 * wb, bot - top, 12, "none", sw=4),
         circ_fill(cx, cy, r, base),
         shadow_cap_circle(cx, cy, r, cy + r * 0.45, shadow),
         light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                    round(cx - r * 0.2), round(cy - r * 0.7), light, sw=8),
         circ(cx, cy, r, "none")]
    return p

def bell(cx, cy, base, shadow, light):
    """Sino: cúpula, base, badalo e botão no topo. cy = centro."""
    d = (f"M {cx-32} {cy+20} L {cx-32} {cy} "
         f"C {cx-32} {cy-22} {cx-20} {cy-34} {cx} {cy-34} "
         f"C {cx+20} {cy-34} {cx+32} {cy-22} {cx+32} {cy} L {cx+32} {cy+20} Z")
    p = [path_fill(d, base),
         path_fill(f"M {cx-32} {cy+4} L {cx+32} {cy+4} "
                   f"L {cx+32} {cy+20} L {cx-32} {cy+20} Z", shadow),
         light_line(cx - 20, cy - 18, cx - 10, cy - 26, light, sw=8),
         path(d, "none"),
         rect_fill(cx - 40, cy + 20, 80, 12, 6, base),
         shadow_rect(cx - 40, cy + 20, 80, 12, 6, shadow, frac=0.5),
         rect(cx - 40, cy + 20, 80, 12, 6, "none", sw=4),
         circ_fill(cx, cy + 42, 9, base),
         circ(cx, cy + 42, 9, "none", sw=4),
         circ_fill(cx, cy - 38, 6, base),
         circ(cx, cy - 38, 6, "none", sw=4)]
    return p

def envelope(x, y, w, h, base, shadow, light):
    """Envelope fechado com aba em V."""
    p = [rect_fill(x, y, w, h, 12, base),
         shadow_rect(x, y, w, h, 12, shadow),
         light_line(x + 12, y + 12, x + 26, y + 6, light, sw=8),
         rect(x, y, w, h, 12, "none"),
         polyline(f"{x},{y} {x+w/2},{y+h*0.55} {x+w},{y}", OUTLINE, 4)]
    return p

def tray(x, y, w, h, base, shadow, light):
    """Bandeja de entrada/saída: trapézio aberto em cima."""
    d = f"M {x} {y} L {x+w} {y} L {x+w-8} {y+h} L {x+8} {y+h} Z"
    p = [path_fill(d, base),
         path_fill(f"M {x+4} {y+h*0.6} L {x+w-4} {y+h*0.6} "
                   f"L {x+w-8} {y+h} L {x+8} {y+h} Z", shadow),
         light_line(x + 12, y + 10, x + 24, y + 6, light, sw=8),
         path(d, "none"),
         line(x + 10, y + 10, x + w - 10, y + 10, OUTLINE)]
    return p

def mic(cx, cy, base, shadow, light):
    """Microfone: corpo, arco, haste e base. cy = centro do corpo."""
    p = [rect_fill(cx - 8, cy - 18, 16, 36, 8, base),
         rect_fill(cx - 8, cy + 6, 16, 12, 6, shadow),
         rect(cx - 8, cy - 18, 16, 36, 8, "none", sw=4),
         path(f"M {cx-14} {cy+8} Q {cx-14} {cy+26} {cx} {cy+26} "
              f"Q {cx+14} {cy+26} {cx+14} {cy+8}", "none", sw=4, stroke=OUTLINE),
         line(cx, cy + 26, cx, cy + 36, OUTLINE),
         line(cx - 10, cy + 36, cx + 10, cy + 36, OUTLINE)]
    return p

def handset(ex, ey, mx, my, r, base, shadow, light):
    """Telefone de mão genérico: arco + bocal (cima-esquerda) + auricular."""
    qx = (ex + mx) / 2 - 28
    qy = (ey + my) / 2 + 16
    p = [double_path(f"M {ex} {ey} Q {qx} {qy} {mx} {my}", base, w=14, ow=24),
         circ_fill(ex, ey, r, base),
         shadow_cap_circle(ex, ey, r, ey + r * 0.45, shadow),
         light_line(round(ex - r * 0.55), round(ey - r * 0.45),
                    round(ex - r * 0.2), round(ey - r * 0.7), light, sw=8),
         circ(ex, ey, r, "none"),
         circ_fill(mx, my, r, base),
         shadow_cap_circle(mx, my, r, my + r * 0.45, shadow),
         circ(mx, my, r, "none")]
    return p

# ---------------------------------------------------------------- 1 like-heart
def like_heart():
    r, rs, rl = FAM["vermelho"]
    p = heart(64, 62, 55, r, rs, rl)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 dislike
def dislike():
    p = heart(64, 62, 55, WHITE, NEUTRAL_MID, WHITE)
    p.append(polyline("64,30 56,48 70,60 58,74 66,98", FAM["vermelho"][0], 5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 share
def share():
    b, bs, bl = FAM["azul"]
    p = [double_line(64, 94, 64, 36, b, w=12, ow=22),
         polygon("64,20 50,42 78,42", b)]
    # bandeja em U: paredes + fundo
    p.append(rect_fill(26, 62, 14, 46, 6, b))
    p.append(rect(26, 62, 14, 46, 6, "none", sw=4))
    p.append(rect_fill(88, 62, 14, 46, 6, b))
    p.append(rect(88, 62, 14, 46, 6, "none", sw=4))
    p.append(rect_fill(26, 94, 76, 14, 6, b))
    p.append(rect_fill(26, 100, 76, 8, 4, bs))
    p.append(rect(26, 94, 76, 14, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 share-arrow
def share_arrow():
    b, bs, bl = FAM["azul"]
    p = [double_path("M 24 96 C 24 58 52 30 92 28", b, w=14, ow=24),
         polygon("104,28 84,16 86,40", b),
         circ_fill(24, 96, 8, b),
         circ(24, 96, 8, "none", sw=4),
         sp(112, 108, 7)]
    return "".join(p)

# ---------------------------------------------------------------- 5 share-nodes
def share_nodes():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    r, rs, rl = FAM["rosa"]
    p = [line(36, 36, 92, 52, OUTLINE),
         line(92, 52, 44, 96, OUTLINE)]
    for (cx, cy, c, cs) in [(36, 36, b, bs), (92, 52, g, gs), (44, 96, r, rs)]:
        p.append(circ_fill(cx, cy, 16, c))
        p.append(shadow_cap_circle(cx, cy, 16, cy + 7, cs))
        p.append(circ(cx, cy, 16, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 follow
def follow():
    b, bs, bl = FAM["azul"]
    p = person(88, 48, 14, 23, NEUTRAL_MID, NEUTRAL_DARK, NEUTRAL_LIGHT)
    p += person(48, 52, 18, 30, b, bs, bl)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 follow-plus
def follow_plus():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = person(54, 50, 19, 32, b, bs, bl)
    p += [circ_fill(96, 92, 15, g),
          circ(96, 92, 15, "none", sw=4),
          line(96, 84, 96, 100, WHITE, sw=5),
          line(88, 92, 104, 92, WHITE, sw=5),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 8 unfollow
def unfollow():
    r, rs, rl = FAM["roxo"]
    v, vs, vl = FAM["vermelho"]
    p = person(54, 50, 19, 32, r, rs, rl)
    p += [circ_fill(96, 92, 15, v),
          circ(96, 92, 15, "none", sw=4),
          line(88, 92, 104, 92, WHITE, sw=5),
          sp()]
    return "".join(p)

# ---------------------------------------------------------------- 9 subscribe
def subscribe():
    a, a_s, a_l = FAM["amarelo"]
    p = bell(64, 62, a, a_s, a_l)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 subscribe-bell
def subscribe_bell():
    o, os_, ol = FAM["laranja"]
    p = bell(64, 62, o, os_, ol)
    for d in ["M 18 48 Q 10 62 18 76", "M 110 48 Q 118 62 110 76"]:
        p.append(path(d, "none", sw=8, stroke=OUTLINE))
        p.append(path(d, "none", sw=4, stroke=o))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 comment
def comment():
    b, bs, bl = FAM["azul"]
    p = bubble(14, 16, 100, 72, 18, b, bs, bl, tail="bl")
    p += [line(30, 42, 98, 42, OUTLINE),
          line(30, 56, 98, 56, OUTLINE),
          line(30, 70, 74, 70, OUTLINE),
          sp(112, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 12 comment-bubble
def comment_bubble():
    g, gs, gl = FAM["verde"]
    p = bubble(14, 16, 100, 72, 18, g, gs, gl, tail="bl")
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 13 comment-dots
def comment_dots():
    r, rs, rl = FAM["rosa"]
    p = bubble(14, 16, 100, 72, 18, r, rs, rl, tail="bl")
    for x in (40, 64, 88):
        p.append(circ_fill(x, 52, 5, OUTLINE))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 14 reply
def reply():
    r, rs, rl = FAM["roxo"]
    p = [double_path("M 104 28 C 104 64 84 82 54 82", r, w=12, ow=22),
         polygon("28,82 62,66 62,98", r),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 15 reply-all
def reply_all():
    r, rs, rl = FAM["roxo"]
    p = [double_path("M 102 30 C 102 52 84 62 56 62", r, w=10, ow=20),
         polygon("34,62 62,48 62,76", r),
         double_path("M 102 66 C 102 88 84 98 56 98", r, w=10, ow=20),
         polygon("34,98 62,84 62,112", r),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 16 forward
def forward():
    g, gs, gl = FAM["verde"]
    p = [double_path("M 24 28 C 24 64 44 82 74 82", g, w=12, ow=22),
         polygon("100,82 66,66 66,98", g),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 17 forward-arrow
def forward_arrow():
    b, bs, bl = FAM["azul"]
    d = "M 16 52 L 88 52 L 88 38 L 114 64 L 88 90 L 88 76 L 16 76 Z"
    p = [path_fill(d, b),
         path_fill("M 16 64 L 88 64 L 114 64 L 88 90 L 88 76 L 16 76 Z", bs),
         light_line(28, 58, 52, 58, bl, sw=8),
         path(d, "none"),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 18 mention
def mention():
    c, cs, cl = FAM["ciano"]
    p = bubble(14, 16, 100, 72, 18, c, cs, cl, tail="bl")
    p += [circ_fill(64, 46, 12, WHITE),
          circ(64, 46, 12, "none", sw=4),
          path_fill("M 44 76 A 20 18 0 0 1 84 76 Z", WHITE),
          path("M 44 76 A 20 18 0 0 1 84 76 Z", "none", sw=4),
          sp(112, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 19 mention-at
def mention_at():
    b, bs, bl = FAM["azul"]
    p = [circ_fill(54, 60, 34, bl),
         shadow_cap_circle(54, 60, 34, 74, bs),
         light_line(32, 42, 42, 34, WHITE, sw=8),
         circ(54, 60, 34, "none"),
         circ_fill(54, 60, 14, WHITE),
         circ(54, 60, 14, "none", sw=4),
         path("M 80 36 C 92 58 94 86 86 100 C 84 108 76 112 66 110",
              "none", sw=16, stroke=OUTLINE),
         path("M 80 36 C 92 58 94 86 86 100 C 84 108 76 112 66 110",
              "none", sw=8, stroke=b),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 20 tag-social
def tag_social():
    b, bs, bl = FAM["azul"]
    p = [double_line(50, 18, 42, 110, b, w=10, ow=20),
         double_line(82, 18, 74, 110, b, w=10, ow=20),
         double_line(20, 50, 108, 42, b, w=10, ow=20),
         double_line(20, 82, 108, 74, b, w=10, ow=20),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 21 trending
def trending():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    p = []
    for (x, y, h, col, sh) in [(24, 74, 32, b, bs),
                               (54, 58, 48, g, gs),
                               (84, 40, 66, a, a_s)]:
        p.append(rect_fill(x, y, 20, h, 6, col))
        p.append(rect_fill(x, y + h - 12, 20, 12, 6, sh))
        p.append(rect(x, y, 20, h, 6, "none", sw=4))
    p.append(polyline("20,68 46,50 74,56 106,28", OUTLINE, 9))
    p.append(polyline("20,68 46,50 74,56 106,28", WHITE, 5))
    p.append(polygon("106,26 88,28 100,44", WHITE, sw=4))
    p.append(sp(16, 112, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 trending-up
def trending_up():
    g, gs, gl = FAM["verde"]
    p = [line(18, 104, 112, 104, OUTLINE),
         line(18, 104, 18, 22, OUTLINE),
         polyline("26,88 48,68 66,76 88,50 108,32", OUTLINE, 9),
         polyline("26,88 48,68 66,76 88,50 108,32", FAM["verde"][0], 5)]
    for (x, y) in [(26, 88), (48, 68), (66, 76), (88, 50), (108, 32)]:
        p.append(circ_fill(x, y, 5, WHITE))
        p.append(circ(x, y, 5, "none", sw=4))
    p.append(polygon("108,30 90,32 102,46", g))
    p.append(sp(18, 14, 6))
    return "".join(p)

# ---------------------------------------------------------------- 23 viral
def viral():
    cols = [FAM["azul"], FAM["verde"], FAM["rosa"], FAM["amarelo"], FAM["roxo"]]
    pts = [(64, 20), (102, 46), (100, 92), (28, 92), (26, 46)]
    p = []
    for (x, y) in pts:
        p.append(line(64, 64, x, y, OUTLINE))
    p.append(circ_fill(64, 64, 15, FAM["rosa"][0]))
    p.append(shadow_cap_circle(64, 64, 15, 71, FAM["rosa"][1]))
    p.append(circ(64, 64, 15, "none"))
    for (x, y), (c, cs, cl) in zip(pts, cols):
        p.append(circ_fill(x, y, 9, c))
        p.append(circ(x, y, 9, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 fire-trend
def fire_trend():
    o, os_, ol = FAM["laranja"]
    d = ("M 64 14 C 70 30 86 40 86 64 C 86 86 78 102 64 108 "
         "C 50 102 42 86 42 64 C 42 54 46 46 50 40 C 52 50 56 54 60 54 "
         "C 58 40 60 26 64 14 Z")
    inner = ("M 64 60 C 70 68 72 78 70 88 C 68 94 66 98 64 100 "
             "C 62 98 60 94 58 88 C 56 78 58 68 64 60 Z")
    p = [path_fill(d, o),
         path_fill("M 50 78 Q 64 88 78 78 Q 72 100 64 104 Q 56 100 50 78 Z", os_),
         light_line(52, 40, 58, 30, ol, sw=8),
         path(d, "none"),
         path_fill(inner, FAM["amarelo"][0]),
         path(inner, "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 25 story
def story():
    r, rs, rl = FAM["rosa"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = [rect_fill(24, 14, 80, 100, 20, rl),
         shadow_rect(24, 14, 80, 100, 20, rs),
         light_line(36, 28, 50, 20, WHITE, sw=8),
         rect(24, 14, 80, 100, 20, "none"),
         circ_fill(64, 52, 18, b),
         shadow_cap_circle(64, 52, 18, 60, bs),
         circ(64, 52, 18, "none"),
         path_fill("M 42 96 A 22 28 0 0 1 86 96 Z", b),
         path("M 42 96 A 22 28 0 0 1 86 96 Z", "none", sw=4),
         circ_fill(92, 94, 13, g),
         circ(92, 94, 13, "none", sw=4),
         line(92, 87, 92, 101, WHITE, sw=5),
         line(85, 94, 99, 94, WHITE, sw=5),
         sp(14, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 26 story-ring
def story_ring():
    r, rs, rl = FAM["rosa"]
    b, bs, bl = FAM["azul"]
    p = [circ_fill(64, 64, 52, r),
         circ_fill(64, 64, 42, WHITE),
         circ(64, 64, 52, "none"),
         circ(64, 64, 42, "none", sw=4),
         circ_fill(64, 58, 16, b),
         shadow_cap_circle(64, 58, 16, 65, bs),
         circ(64, 58, 16, "none"),
         path_fill("M 46 100 A 18 28 0 0 1 82 100 Z", b),
         path("M 46 100 A 18 28 0 0 1 82 100 Z", "none", sw=4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 27 reel
def reel():
    r, rs, rl = FAM["roxo"]
    p = [rect_fill(34, 14, 60, 100, 14, r),
         shadow_rect(34, 14, 60, 100, 14, rs),
         light_line(44, 26, 56, 18, rl, sw=8),
         rect(34, 14, 60, 100, 14, "none"),
         polygon("56,46 56,80 82,63", WHITE),
         rect_fill(42, 98, 44, 6, 3, FAM["amarelo"][0]),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 28 post
def post():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(16, 16, 96, 92, 14, WHITE),
         shadow_rect(16, 16, 96, 92, 14, NEUTRAL_MID),
         light_line(28, 26, 40, 20, WHITE, sw=8),
         rect(16, 16, 96, 92, 14, "none"),
         rect_fill(26, 26, 76, 38, 8, b),
         rect_fill(26, 54, 76, 10, 5, bs),
         rect(26, 26, 76, 38, 8, "none", sw=4),
         line(26, 76, 102, 76, OUTLINE),
         line(26, 88, 82, 88, OUTLINE),
         line(26, 98, 94, 98, OUTLINE),
         sp(14, 114, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 29 post-add
def post_add():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = [rect_fill(16, 16, 96, 92, 14, WHITE),
         shadow_rect(16, 16, 96, 92, 14, NEUTRAL_MID),
         light_line(28, 26, 40, 20, WHITE, sw=8),
         rect(16, 16, 96, 92, 14, "none"),
         rect_fill(26, 26, 76, 38, 8, b),
         rect_fill(26, 54, 76, 10, 5, bs),
         rect(26, 26, 76, 38, 8, "none", sw=4),
         line(26, 76, 102, 76, OUTLINE),
         line(26, 88, 82, 88, OUTLINE),
         line(26, 98, 76, 98, OUTLINE),
         circ_fill(98, 94, 14, g),
         circ(98, 94, 14, "none", sw=4),
         line(98, 86, 98, 102, WHITE, sw=5),
         line(90, 94, 106, 94, WHITE, sw=5),
         sp(14, 114, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 30 feed
def feed():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(34, 16, 70, 80, 12, bl),
         shadow_rect(34, 16, 70, 80, 12, bs),
         rect(34, 16, 70, 80, 12, "none", sw=4),
         rect_fill(20, 32, 70, 80, 12, WHITE),
         shadow_rect(20, 32, 70, 80, 12, NEUTRAL_MID),
         rect(20, 32, 70, 80, 12, "none"),
         line(32, 52, 78, 52, OUTLINE),
         line(32, 66, 78, 66, OUTLINE),
         line(32, 80, 62, 80, OUTLINE),
         sp(112, 114, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 31 feed-grid
def feed_grid():
    p = []
    for (x, y, (c, cs, cl)) in [(20, 20, FAM["azul"]),
                                (68, 20, FAM["verde"]),
                                (20, 68, FAM["rosa"]),
                                (68, 68, FAM["amarelo"])]:
        p.append(rect_fill(x, y, 40, 40, 10, c))
        p.append(shadow_rect(x, y, 40, 40, 10, cs, frac=0.7))
        p.append(rect(x, y, 40, 40, 10, "none", sw=4))
    p.append(sp(114, 114, 5))
    return "".join(p)

# ---------------------------------------------------------------- 32 dm
def dm():
    b, bs, bl = FAM["azul"]
    p = envelope(14, 34, 100, 60, b, bs, bl)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 dm-open
def dm_open():
    b, bs, bl = FAM["azul"]
    p = [rect_fill(28, 18, 72, 46, 8, WHITE),
         rect(28, 18, 72, 46, 8, "none", sw=4),
         line(38, 30, 90, 30, OUTLINE),
         line(38, 40, 72, 40, OUTLINE),
         rect_fill(14, 44, 100, 56, 12, b),
         shadow_rect(14, 44, 100, 56, 12, bs),
         rect(14, 44, 100, 56, 12, "none"),
         polyline("14,44 64,80 114,44", OUTLINE, 4),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 34 inbox-zero
def inbox_zero():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = tray(20, 48, 88, 56, b, bs, bl)
    p.append(polyline("48,78 60,90 82,64", g, 6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 outbox
def outbox():
    b, bs, bl = FAM["azul"]
    p = [double_line(64, 52, 64, 22, b, w=12, ow=22),
         polygon("64,12 52,32 76,32", b)]
    p += tray(24, 62, 80, 44, b, bs, bl)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 send-plane
def send_plane():
    b, bs, bl = FAM["azul"]
    p = [polygon("14,70 114,34 88,102 72,76", b),
         polygon("72,76 88,102 114,34", bs, stroke=None),
         polygon("14,70 114,34 88,102 72,76", "none"),
         line(72, 76, 114, 34, OUTLINE),
         sp()]
    return "".join(p)

# ---------------------------------------------------------------- 37 send-message
def send_message():
    b, bs, bl = FAM["azul"]
    p = bubble(14, 20, 100, 64, 18, b, bs, bl, tail="br")
    p += [polygon("38,58 92,42 80,74 70,64", WHITE),
          line(70, 64, 92, 42, OUTLINE),
          sp(14, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 38 message-check
def message_check():
    g, gs, gl = FAM["verde"]
    p = bubble(14, 20, 100, 64, 18, g, gs, gl, tail="bl")
    p.append(polyline("42,54 56,68 88,38", WHITE, 6))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 39 message-read
def message_read():
    c, cs, cl = FAM["ciano"]
    dk = FAM["azul"][1]
    p = bubble(14, 20, 100, 64, 18, c, cs, cl, tail="bl")
    p.append(polyline("34,54 44,64 58,48", dk, 5))
    p.append(polyline("52,54 62,64 78,46", dk, 5))
    p.append(sp(112, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 40 message-unread
def message_unread():
    r, rs, rl = FAM["roxo"]
    v, vs, vl = FAM["vermelho"]
    p = bubble(14, 20, 100, 64, 18, r, rs, rl, tail="bl")
    p += [circ_fill(102, 28, 12, v),
          circ(102, 28, 12, "none", sw=4),
          circ_fill(102, 28, 4, WHITE),
          sp(112, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 41 chat-group
def chat_group():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = bubble(14, 18, 76, 56, 16, b, bs, bl, tail="bl")
    for x in (34, 52, 70):
        p.append(circ_fill(x, 46, 5, OUTLINE))
    p += bubble(58, 56, 56, 42, 14, g, gs, gl, tail="br")
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 chat-video
def chat_video():
    b, bs, bl = FAM["azul"]
    p = bubble(14, 20, 100, 64, 18, b, bs, bl, tail="bl")
    p += [rect_fill(34, 42, 42, 26, 8, WHITE),
          rect(34, 42, 42, 26, 8, "none", sw=4),
          polygon("76,46 94,38 94,72 76,64", WHITE),
          circ_fill(55, 55, 6, b),
          sp(112, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 43 chat-voice
def chat_voice():
    r, rs, rl = FAM["roxo"]
    p = bubble(14, 20, 100, 64, 18, r, rs, rl, tail="br")
    p += mic(64, 48, WHITE, NEUTRAL_MID, WHITE)
    p.append(sp(14, 112, 6))
    return "".join(p)

# ---------------------------------------------------------------- 44 voice-message
def voice_message():
    g, gs, gl = FAM["verde"]
    p = mic(64, 56, g, gs, gl)
    for d in ["M 32 48 Q 24 62 32 76", "M 40 42 Q 30 62 40 82",
              "M 96 48 Q 104 62 96 76", "M 88 42 Q 98 62 88 82"]:
        p.append(path(d, "none", sw=8, stroke=OUTLINE))
        p.append(path(d, "none", sw=4, stroke=g))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 voice-note
def voice_note():
    r, rs, rl = FAM["roxo"]
    p = [rect_fill(18, 36, 92, 56, 16, r),
         shadow_rect(18, 36, 92, 56, 16, rs),
         light_line(28, 48, 40, 42, rl, sw=8),
         rect(18, 36, 92, 56, 16, "none")]
    for x, h in [(36, 20), (50, 34), (64, 44), (78, 28), (92, 16)]:
        p.append(line(x, 64 - h // 2, x, 64 + h // 2, WHITE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 call
def call():
    g, gs, gl = FAM["verde"]
    p = handset(28, 22, 100, 104, 14, g, gs, gl)
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 call-incoming
def call_incoming():
    g, gs, gl = FAM["verde"]
    p = handset(26, 46, 86, 106, 12, g, gs, gl)
    p += [double_line(100, 18, 70, 48, g, w=10, ow=20),
          polygon("66,52 64,32 84,50", g),
          sp(16, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 48 call-outgoing
def call_outgoing():
    g, gs, gl = FAM["verde"]
    p = handset(26, 46, 86, 106, 12, g, gs, gl)
    p += [double_line(70, 48, 100, 18, g, w=10, ow=20),
          polygon("104,16 82,16 100,36", g),
          sp(16, 112, 6)]
    return "".join(p)

# ---------------------------------------------------------------- 49 call-missed
def call_missed():
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = handset(28, 22, 100, 104, 14, g, gs, gl)
    p += [double_path("M 96 20 C 110 36 106 58 86 62", v, w=10, ow=20),
          polygon("78,64 100,50 102,72", v),
          sp(114, 14, 5)]
    return "".join(p)

# ---------------------------------------------------------------- 50 call-end
def call_end():
    v, vs, vl = FAM["vermelho"]
    p = handset(28, 22, 100, 104, 14, v, vs, vl)
    p += [double_line(42, 42, 86, 86, WHITE, w=8, ow=18),
          double_line(86, 42, 42, 86, WHITE, w=8, ow=18),
          sp()]
    return "".join(p)

SOCIAL = [
    ("like-heart", like_heart), ("dislike", dislike), ("share", share),
    ("share-arrow", share_arrow), ("share-nodes", share_nodes),
    ("follow", follow), ("follow-plus", follow_plus), ("unfollow", unfollow),
    ("subscribe", subscribe), ("subscribe-bell", subscribe_bell),
    ("comment", comment), ("comment-bubble", comment_bubble),
    ("comment-dots", comment_dots), ("reply", reply), ("reply-all", reply_all),
    ("forward", forward), ("forward-arrow", forward_arrow),
    ("mention", mention), ("mention-at", mention_at), ("tag-social", tag_social),
    ("trending", trending), ("trending-up", trending_up), ("viral", viral),
    ("fire-trend", fire_trend), ("story", story), ("story-ring", story_ring),
    ("reel", reel), ("post", post), ("post-add", post_add), ("feed", feed),
    ("feed-grid", feed_grid), ("dm", dm), ("dm-open", dm_open),
    ("inbox-zero", inbox_zero), ("outbox", outbox),
    ("send-plane", send_plane), ("send-message", send_message),
    ("message-check", message_check), ("message-read", message_read),
    ("message-unread", message_unread), ("chat-group", chat_group),
    ("chat-video", chat_video), ("chat-voice", chat_voice),
    ("voice-message", voice_message), ("voice-note", voice_note),
    ("call", call), ("call-incoming", call_incoming),
    ("call-outgoing", call_outgoing), ("call-missed", call_missed),
    ("call-end", call_end),
]

if __name__ == "__main__":
    assert len(SOCIAL) == 50, len(SOCIAL)
    for name, fn in SOCIAL:
        save(name, fn())
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(MAN, f, indent=1, sort_keys=True)
