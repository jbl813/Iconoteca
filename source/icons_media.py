#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de MÍDIA E STREAMING (Expansão 2, estilo Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")

# ------------------------------------------------------------- auxiliares
def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def btn(r, base, shadow, light):
    """Botão circular centrado: base, sombra, luz, contorno."""
    return [circ_fill(64, 64, r, base),
            shadow_cap_circle(64, 64, r, 64 + r * 0.45, shadow),
            light_line(round(64 - r * 0.55), round(64 - r * 0.45),
                       round(64 - r * 0.2), round(64 - r * 0.7), light, sw=8),
            circ(64, 64, r, "none")]

def sq(x, y, s, rx, base, shadow, light):
    """Botão quadrado arredondado: base, sombra inferior, luz, contorno."""
    return [rect_fill(x, y, s, s, rx, base),
            rect_fill(x, y + s * 0.58, s, s * 0.42, rx, shadow),
            light_line(x + 12, y + 14, x + 30, y + 10, light, sw=8),
            rect(x, y, s, s, rx, "none")]

def tri_r(x1, y1, y2, x2, cy, fill=WHITE, sw=6):
    """Triângulo de play: base vertical x=x1, ápice (x2, cy)."""
    return polygon(f"{x1},{y1} {x1},{y2} {x2},{cy}", fill, sw=sw)

def tri_l(x1, y1, y2, x2, cy, fill=WHITE, sw=6):
    """Triângulo apontando para a esquerda: base vertical x=x1, ápice (x2, cy)."""
    return polygon(f"{x1},{y1} {x1},{y2} {x2},{cy}", fill, sw=sw)

def speaker(x0=26, fill=None):
    """Caixa de som em perfil, apontando para a direita."""
    b = fill or FAM["azul"][0]
    return polygon(f"{x0},52 {x0+20},52 {x0+38},34 {x0+38},94 {x0+20},76 {x0},76", b)

def rows(dots_x=26, x1=40, x2=104, ys=(40, 64, 88)):
    """Três linhas de lista com bolinha à esquerda."""
    p = []
    for y in ys:
        p.append(circ(dots_x, y, 5, WHITE, sw=4))
        p.append(double_line(x1, y, x2, y, WHITE, w=6, ow=14))
    return p

def screen(x=20, y=28, w=88, h=72, fill=None, rx=12):
    """Tela de vídeo: base, sombra inferior, luz, contorno."""
    b = fill or FAM["azul"][0]
    _, bs, bl = FAM["azul"]
    return [rect_fill(x, y, w, h, rx, b),
            rect_fill(x, y + h * 0.6, w, h * 0.4, rx, bs),
            light_line(x + 12, y + 14, x + 30, y + 10, bl, sw=8),
            rect(x, y, w, h, rx, "none")]

# ---------------------------------------------------------------- 1 play-button
def play_button():
    b, bs, bl = FAM["azul"]
    p = []
    p += btn(50, b, bs, bl)
    p.append(tri_r(50, 42, 86, 90, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 pause-button
def pause_button():
    b, bs, bl = FAM["azul"]
    p = []
    p += btn(50, b, bs, bl)
    p.append(rect_fill(44, 40, 12, 48, 6, WHITE))
    p.append(rect(44, 40, 12, 48, 6, "none", sw=4))
    p.append(rect_fill(72, 40, 12, 48, 6, WHITE))
    p.append(rect(72, 40, 12, 48, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 stop-button
def stop_button():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += btn(50, v, vs, vl)
    p.append(rect_fill(44, 44, 40, 40, 8, WHITE))
    p.append(rect(44, 44, 40, 40, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 record-button
def record_button():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += btn(50, v, vs, vl)
    p.append(circ_fill(64, 64, 20, vs))
    p.append(circ(64, 64, 20, "none", sw=4))
    p.append(circ_fill(58, 58, 5, vl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 5 rewind
def rewind():
    c, cs, cl = FAM["ciano"]
    p = []
    p += btn(50, c, cs, cl)
    p.append(tri_l(80, 44, 84, 52, 64))
    p.append(tri_l(54, 44, 84, 26, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 fast-forward
def fast_forward():
    c, cs, cl = FAM["ciano"]
    p = []
    p += btn(50, c, cs, cl)
    p.append(tri_r(48, 44, 84, 76, 64))
    p.append(tri_r(74, 44, 84, 102, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 7 skip-next
def skip_next():
    r, rs, rl = FAM["roxo"]
    p = []
    p += btn(50, r, rs, rl)
    p.append(tri_r(38, 44, 84, 70, 64))
    p.append(rect_fill(76, 42, 10, 44, 4, WHITE))
    p.append(rect(76, 42, 10, 44, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 skip-previous
def skip_previous():
    r, rs, rl = FAM["roxo"]
    p = []
    p += btn(50, r, rs, rl)
    p.append(rect_fill(42, 42, 10, 44, 4, WHITE))
    p.append(rect(42, 42, 10, 44, 4, "none", sw=4))
    p.append(tri_l(90, 44, 84, 58, 64))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 9 shuffle
def shuffle():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 24 44 C 48 44 80 84 104 84", g, w=12, ow=22))
    p.append(double_path("M 24 84 C 48 84 80 44 104 44", g, w=12, ow=22))
    p.append(polygon("94,74 110,84 94,94", g, sw=4))
    p.append(polygon("94,34 110,44 94,54", g, sw=4))
    p.append(circ_fill(24, 44, 5, OUTLINE))
    p.append(circ_fill(24, 84, 5, OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 10 repeat
def repeat():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 26 52 Q 64 14 102 52", g, w=12, ow=22))
    p.append(polygon("92,40 108,52 92,64", g, sw=4))
    p.append(double_path("M 102 76 Q 64 114 26 76", g, w=12, ow=22))
    p.append(polygon("36,64 10,76 36,88", g, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 repeat-one
def repeat_one():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 32 80 A 34 34 0 1 1 96 80", g, w=12, ow=22))
    p.append(polygon("84,64 104,78 84,94", g, sw=4))
    p.append(circ_fill(64, 60, 9, OUTLINE))
    p.append(circ_fill(64, 60, 3, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 volume-up
def volume_up():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(speaker())
    p.append(double_path("M 74 50 Q 84 64 74 78", g, w=8, ow=16))
    p.append(double_path("M 82 42 Q 98 64 82 86", g, w=8, ow=16))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 volume-down
def volume_down():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(speaker())
    p.append(double_path("M 74 50 Q 84 64 74 78", g, w=8, ow=16))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 volume-mute
def volume_mute():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(speaker())
    p.append(double_line(76, 52, 98, 76, v, w=10, ow=18))
    p.append(double_line(98, 52, 76, 76, v, w=10, ow=18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 volume-max
def volume_max():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(speaker(x0=20))
    p.append(double_path("M 70 52 Q 78 64 70 76", g, w=7, ow=14))
    p.append(double_path("M 78 44 Q 92 64 78 84", g, w=7, ow=14))
    p.append(double_path("M 86 36 Q 106 64 86 92", g, w=7, ow=14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 subtitles
def subtitles():
    p = []
    p.append(rect_fill(20, 30, 88, 68, 10, NEUTRAL_DARK))
    p.append(rect_fill(20, 74, 88, 24, 10, NEUTRAL_MID))
    p.append(light_line(32, 42, 48, 38, NEUTRAL_LIGHT, sw=8))
    p.append(rect(20, 30, 88, 68, 10, "none"))
    p.append(polygon("52,44 52,58 66,51", WHITE, sw=4))
    p.append(line(34, 80, 76, 80, OUTLINE, sw=8))
    p.append(line(34, 92, 94, 92, OUTLINE, sw=8))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 captions
def captions():
    p = []
    p.append(rect_fill(20, 32, 88, 52, 12, WHITE))
    p.append(rect(20, 32, 88, 52, 12, "none"))
    p.append(polygon("40,84 40,104 58,84", WHITE))
    p.append(line(34, 52, 94, 52, OUTLINE, sw=6))
    p.append(line(34, 68, 74, 68, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 fullscreen
def fullscreen():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_path("M 44 20 H 28 Q 20 20 20 28 V 44", b, w=10, ow=18))
    p.append(double_path("M 84 20 H 100 Q 108 20 108 28 V 44", b, w=10, ow=18))
    p.append(double_path("M 44 108 H 28 Q 20 108 20 100 V 84", b, w=10, ow=18))
    p.append(double_path("M 84 108 H 100 Q 108 108 108 100 V 84", b, w=10, ow=18))
    p.append(sp(64, 64, 9))
    return "".join(p)

# ---------------------------------------------------------------- 19 fullscreen-exit
def fullscreen_exit():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(24, 24, 48, 48, b, w=10, ow=18))
    p.append(polygon("48,36 58,48 44,52", b, sw=4))
    p.append(double_line(104, 24, 80, 48, b, w=10, ow=18))
    p.append(polygon("80,36 70,48 84,52", b, sw=4))
    p.append(double_line(24, 104, 48, 80, b, w=10, ow=18))
    p.append(polygon("48,92 58,80 44,76", b, sw=4))
    p.append(double_line(104, 104, 80, 80, b, w=10, ow=18))
    p.append(polygon("80,92 70,80 84,76", b, sw=4))
    p.append(sp(64, 64, 9))
    return "".join(p)

# ---------------------------------------------------------------- 20 picture-in-picture
def picture_in_picture():
    r, rs, rl = FAM["vermelho"]
    p = []
    p.append(rect_fill(18, 28, 92, 72, 10, NEUTRAL_LIGHT))
    p.append(rect_fill(18, 76, 92, 24, 10, NEUTRAL_MID))
    p.append(light_line(30, 40, 46, 36, WHITE, sw=8))
    p.append(rect(18, 28, 92, 72, 10, "none"))
    p.append(rect_fill(66, 64, 36, 28, 6, r))
    p.append(rect(66, 64, 36, 28, 6, "none", sw=4))
    p.append(polygon("78,70 78,86 90,78", WHITE, sw=4))
    p.append(sp(64, 14, 7))
    return "".join(p)

# ---------------------------------------------------------------- 21 cast
def cast():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(22, 22, 84, 54, 8, NEUTRAL_DARK))
    p.append(light_line(32, 32, 46, 28, NEUTRAL_LIGHT, sw=8))
    p.append(rect(22, 22, 84, 54, 8, "none"))
    p.append(double_path("M 52 98 Q 64 86 76 98", g, w=7, ow=14))
    p.append(double_path("M 44 98 Q 64 78 84 98", g, w=7, ow=14))
    p.append(double_path("M 36 98 Q 64 70 92 98", g, w=7, ow=14))
    p.append(sp(112, 110, 7))
    return "".join(p)

# ---------------------------------------------------------------- 22 airplay
def airplay():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(polygon("64,26 94,74 34,74", b))
    p.append(polygon("64,44 78,66 50,66", bl, sw=4))
    p.append(rect_fill(34, 84, 60, 22, 6, NEUTRAL_DARK))
    p.append(rect(34, 84, 60, 22, 6, "none"))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 live
def live():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(18, 44, 92, 40, 12, v))
    p.append(rect_fill(18, 68, 92, 16, 12, vs))
    p.append(light_line(28, 52, 42, 48, vl, sw=8))
    p.append(rect(18, 44, 92, 40, 12, "none"))
    p.append(circ_fill(40, 64, 9, WHITE))
    p.append(circ(40, 64, 9, "none", sw=4))
    p.append(double_path("M 60 54 Q 70 64 60 74", WHITE, w=7, ow=14))
    p.append(double_path("M 70 48 Q 86 64 70 80", WHITE, w=7, ow=14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 live-dot
def live_dot():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(circ_fill(64, 64, 24, v))
    p.append(shadow_cap_circle(64, 64, 24, 64 + 11, vs))
    p.append(circ(64, 64, 24, "none"))
    p.append(circ(64, 64, 36, "none", sw=10, stroke=OUTLINE))
    p.append(circ(64, 64, 36, "none", sw=4, stroke=WHITE))
    p.append(circ(64, 64, 48, "none", sw=10, stroke=OUTLINE))
    p.append(circ(64, 64, 48, "none", sw=4, stroke=WHITE))
    p.append(circ_fill(56, 56, 5, vl))
    p.append(sp(110, 18, 7))
    return "".join(p)

# ---------------------------------------------------------------- 25 stream
def stream():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 14 44 Q 27 30 40 44 T 66 44 T 92 44 T 114 44", c, w=10, ow=18))
    p.append(double_path("M 14 64 Q 27 50 40 64 T 66 64 T 92 64 T 114 64", b, w=10, ow=18))
    p.append(double_path("M 14 84 Q 27 70 40 84 T 66 84 T 92 84 T 114 84", g, w=10, ow=18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 26 stream-key
def stream_key():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(circ_fill(34, 64, 16, a))
    p.append(circ(34, 64, 16, "none"))
    p.append(circ_fill(34, 64, 6, WHITE))
    p.append(circ(34, 64, 6, "none", sw=4))
    p.append(double_line(50, 64, 106, 64, a, w=12, ow=20))
    p.append(double_line(88, 64, 88, 82, a, w=10, ow=18))
    p.append(double_line(102, 64, 102, 78, a, w=10, ow=18))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 27 playlist
def playlist():
    p = []
    p += rows()
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 28 playlist-add
def playlist_add():
    g, gs, gl = FAM["verde"]
    p = []
    for y in (40, 64, 88):
        p.append(circ(24, y, 5, WHITE, sw=4))
        p.append(double_line(38, y, 78, y, WHITE, w=6, ow=14))
    p.append(path(plus_path(98, 64, 16, 5), g, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 playlist-play
def playlist_play():
    b, bs, bl = FAM["azul"]
    p = []
    for y in (40, 64, 88):
        p.append(circ(24, y, 5, WHITE, sw=4))
        p.append(double_line(38, y, 70, y, WHITE, w=6, ow=14))
    p.append(circ_fill(94, 64, 18, b))
    p.append(circ(94, 64, 18, "none", sw=4))
    p.append(polygon("88,54 88,74 102,64", WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 album
def album():
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(20, 20, 88, 88, 12, r))
    p.append(rect_fill(20, 78, 88, 30, 12, rs))
    p.append(light_line(32, 32, 48, 28, rl, sw=8))
    p.append(rect(20, 20, 88, 88, 12, "none"))
    p.append(circ_fill(64, 64, 26, NEUTRAL_DARK))
    p.append(circ(64, 64, 26, "none", sw=4))
    p.append(circ_fill(64, 64, 8, WHITE))
    p.append(circ(64, 64, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 album-cover
def album_cover():
    c, cs, cl = FAM["ciano"]
    g, gs, gl = FAM["verde"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(20, 20, 88, 88, 12, c))
    p.append(rect_fill(20, 78, 88, 30, 12, cs))
    p.append(light_line(32, 32, 48, 28, cl, sw=8))
    p.append(rect(20, 20, 88, 88, 12, "none"))
    p.append(circ_fill(42, 42, 8, FAM["amarelo"][0]))
    p.append(circ(42, 42, 8, "none", sw=4))
    p.append(polygon("26,100 54,64 82,100", g, sw=4))
    p.append(polygon("64,100 86,72 106,100", b, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 podcast
def podcast():
    r, rs, rl = FAM["roxo"]
    p = []
    p += btn(48, r, rs, rl)
    p.append(rect_fill(56, 36, 16, 34, 8, WHITE))
    p.append(rect(56, 36, 16, 34, 8, "none", sw=4))
    p.append(path("M 50 74 A 14 14 0 0 0 78 74", "none", sw=4, stroke=WHITE))
    p.append(line(64, 88, 64, 100, WHITE, sw=4))
    p.append(line(54, 100, 74, 100, WHITE, sw=4))
    p.append(path("M 40 52 Q 32 64 40 76", "none", sw=4, stroke=WHITE))
    p.append(path("M 88 52 Q 96 64 88 76", "none", sw=4, stroke=WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 podcast-mic
def podcast_mic():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(rect_fill(52, 16, 24, 50, 12, b))
    p.append(rect_fill(52, 50, 24, 16, 12, bs))
    p.append(light_line(58, 26, 62, 24, bl, sw=6))
    p.append(rect(52, 16, 24, 50, 12, "none"))
    p.append(double_path("M 42 70 A 22 22 0 0 0 86 70", WHITE, w=6, ow=14))
    p.append(double_line(64, 92, 64, 104, WHITE, w=6, ow=14))
    p.append(double_line(50, 104, 78, 104, WHITE, w=6, ow=14))
    p.append(double_path("M 34 42 Q 26 56 34 70", g, w=6, ow=12))
    p.append(double_path("M 94 42 Q 102 56 94 70", g, w=6, ow=12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 radio-live
def radio_live():
    o, os_, ol = FAM["laranja"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_line(42, 48, 24, 18, o, w=8, ow=16))
    p.append(circ_fill(24, 16, 5, OUTLINE))
    p.append(rect_fill(20, 48, 88, 52, 10, o))
    p.append(rect_fill(20, 78, 88, 22, 10, os_))
    p.append(light_line(30, 58, 44, 54, ol, sw=8))
    p.append(rect(20, 48, 88, 52, 10, "none"))
    p.append(circ_fill(44, 72, 10, WHITE))
    p.append(circ(44, 72, 10, "none", sw=4))
    p.append(line(72, 62, 96, 62, OUTLINE, sw=4))
    p.append(line(72, 74, 96, 74, OUTLINE, sw=4))
    p.append(line(72, 86, 96, 86, OUTLINE, sw=4))
    p.append(double_path("M 86 36 Q 94 28 102 36", g, w=6, ow=12))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 tv-stream
def tv_stream():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(double_line(44, 30, 30, 14, b, w=8, ow=16))
    p.append(double_line(84, 30, 98, 14, b, w=8, ow=16))
    p.append(rect_fill(16, 30, 96, 66, 10, NEUTRAL_DARK))
    p.append(rect(16, 30, 96, 66, 10, "none"))
    p.append(rect_fill(24, 38, 80, 50, 6, bl))
    p.append(rect(24, 38, 80, 50, 6, "none", sw=4))
    p.append(tri_r(52, 50, 76, 76, 63, fill=WHITE, sw=4))
    p.append(line(40, 96, 34, 110, OUTLINE, sw=6))
    p.append(line(88, 96, 94, 110, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 movie-play
def movie_play():
    p = []
    p.append(rect_fill(18, 30, 92, 68, 8, NEUTRAL_DARK))
    p.append(rect(18, 30, 92, 68, 8, "none"))
    for x in (28, 54, 80):
        p.append(rect_fill(x, 34, 10, 8, 2, WHITE))
        p.append(rect_fill(x, 86, 10, 8, 2, WHITE))
    p.append(tri_r(52, 50, 78, 78, 64, fill=WHITE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 video-play
def video_play():
    b, bs, bl = FAM["azul"]
    p = []
    p += screen(fill=b)
    p.append(tri_r(50, 46, 76, 78, 61, fill=WHITE, sw=4))
    p.append(line(32, 88, 88, 88, WHITE, sw=6))
    p.append(circ_fill(88, 88, 5, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 video-pause
def video_pause():
    p = []
    p += screen(fill=NEUTRAL_DARK)
    p.append(rect_fill(46, 46, 12, 34, 6, WHITE))
    p.append(rect(46, 46, 12, 34, 6, "none", sw=4))
    p.append(rect_fill(70, 46, 12, 34, 6, WHITE))
    p.append(rect(70, 46, 12, 34, 6, "none", sw=4))
    p.append(line(32, 88, 88, 88, WHITE, sw=6))
    p.append(circ_fill(88, 88, 5, WHITE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 39 video-record
def video_record():
    v, vs, vl = FAM["vermelho"]
    p = []
    p += screen(fill=NEUTRAL_DARK)
    p.append(circ_fill(64, 62, 15, v))
    p.append(circ(64, 62, 15, WHITE, sw=4))
    p.append(circ_fill(59, 57, 4, vl))
    p.append(line(32, 88, 88, 88, WHITE, sw=6))
    p.append(circ_fill(88, 88, 5, v))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 camera-roll
def camera_roll():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(rect_fill(14, 44, 100, 40, 8, NEUTRAL_DARK))
    p.append(rect(14, 44, 100, 40, 8, "none"))
    for x in (22, 42, 86, 104):
        p.append(rect_fill(x, 49, 8, 8, 2, WHITE))
        p.append(rect_fill(x, 71, 8, 8, 2, WHITE))
    p.append(circ_fill(64, 64, 22, c))
    p.append(circ(64, 64, 22, "none", sw=4))
    p.append(circ_fill(64, 64, 8, WHITE))
    p.append(circ(64, 64, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 film-roll
def film_roll():
    c, cs, cl = FAM["ciano"]
    b, bs, bl = FAM["azul"]
    p = []
    p.append(rect_fill(26, 14, 76, 100, 8, NEUTRAL_DARK))
    p.append(rect(26, 14, 76, 100, 8, "none"))
    for y in (22, 52, 82):
        p.append(rect_fill(34, y, 28, 24, 4, bl))
        p.append(rect(34, y, 28, 24, 4, "none", sw=4))
        p.append(rect_fill(66, y, 28, 24, 4, cl))
        p.append(rect(66, y, 28, 24, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 clapperboard
def clapperboard():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(polygon("20,44 108,28 108,48 20,64", NEUTRAL_DARK))
    p.append(polygon("40,41 48,39 44,57 36,59", WHITE, sw=4))
    p.append(polygon("64,37 72,35 68,53 60,55", WHITE, sw=4))
    p.append(polygon("88,33 96,31 92,49 84,51", WHITE, sw=4))
    p.append(rect_fill(20, 64, 88, 44, 8, NEUTRAL_LIGHT))
    p.append(rect_fill(20, 94, 88, 14, 8, WHITE))
    p.append(rect(20, 64, 88, 44, 8, "none"))
    p.append(line(32, 80, 96, 80, OUTLINE, sw=6))
    p.append(line(32, 94, 72, 94, OUTLINE, sw=6))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 director-chair
def director_chair():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(rect_fill(36, 20, 56, 26, 8, v))
    p.append(rect(36, 20, 56, 26, 8, "none"))
    p.append(rect_fill(30, 56, 68, 16, 6, v))
    p.append(rect(30, 56, 68, 16, 6, "none"))
    p.append(double_line(36, 72, 62, 108, WHITE, w=8, ow=16))
    p.append(double_line(92, 72, 66, 108, WHITE, w=8, ow=16))
    p.append(double_line(34, 96, 94, 96, WHITE, w=6, ow=14))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 spotlight
def spotlight():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(rect_fill(44, 14, 40, 14, 6, NEUTRAL_DARK))
    p.append(rect(44, 14, 40, 14, 6, "none", sw=4))
    p.append(polygon("52,28 76,28 100,102 28,102", a_l, sw=4))
    p.append(circ_fill(64, 36, 8, a))
    p.append(circ(64, 36, 8, "none", sw=4))
    p.append(path("M 46,104 A 18 5 0 0 0 82,104", "none", sw=4, stroke=OUTLINE))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 45 stage
def stage():
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["roxo"]
    p = []
    p.append(rect_fill(16, 14, 96, 12, 6, NEUTRAL_DARK))
    p.append(rect(16, 14, 96, 12, 6, "none", sw=4))
    p.append(polygon("16,26 40,26 34,88 16,88", v))
    p.append(polygon("112,26 88,26 94,88 112,88", v))
    p.append(rect_fill(16, 88, 96, 20, 6, r))
    p.append(rect(16, 88, 96, 20, 6, "none"))
    p.append(spark(64, 56, 14))
    return "".join(p)

# ---------------------------------------------------------------- 46 equalizer
def equalizer():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    v, vs, vl = FAM["vermelho"]
    p = []
    for x in (40, 64, 88):
        p.append(double_line(x, 30, x, 98, WHITE, w=6, ow=14))
    for (x, y, fill) in [(40, 44, b), (64, 70, g), (88, 54, v)]:
        p.append(circ_fill(x, y, 9, fill))
        p.append(circ(x, y, 9, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 equalizer-bars
def equalizer_bars():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    a, a_s, a_l = FAM["amarelo"]
    v, vs, vl = FAM["vermelho"]
    r, rs, rl = FAM["roxo"]
    p = []
    for (x, y, h, fill) in [(22, 60, 48, b), (40, 44, 64, g), (58, 30, 78, a),
                            (76, 52, 56, v), (94, 68, 40, r)]:
        p.append(rect_fill(x, y, 12, h, 6, fill))
        p.append(rect(x, y, 12, h, 6, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 waveform
def waveform():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(double_path("M 14 64 Q 27 40 40 64 T 66 64 T 92 64 T 114 64", c, w=10, ow=18))
    p.append(circ_fill(14, 64, 5, c))
    p.append(circ(14, 64, 5, "none", sw=4))
    p.append(circ_fill(114, 64, 5, c))
    p.append(circ(114, 64, 5, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 audio-wave
def audio_wave():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    c, cs, cl = FAM["ciano"]
    p = []
    for (x, y, h, fill) in [(22, 52, 24, b), (34, 42, 44, g), (46, 32, 64, c),
                            (58, 22, 84, b), (70, 32, 64, g), (82, 42, 44, c),
                            (94, 52, 24, b)]:
        p.append(rect_fill(x, y, 8, h, 4, fill))
        p.append(rect(x, y, 8, h, 4, "none", sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 headphones-wireless
def headphones_wireless():
    b, bs, bl = FAM["azul"]
    g, gs, gl = FAM["verde"]
    p = []
    p.append(double_path("M 48 34 Q 64 18 80 34", g, w=6, ow=12))
    p.append(double_path("M 54 22 Q 64 12 74 22", g, w=6, ow=12))
    p.append(double_path("M 28 84 A 36 36 0 0 1 100 84", b, w=14, ow=24))
    p.append(rect_fill(18, 78, 20, 30, 8, b))
    p.append(rect(18, 78, 20, 30, 8, "none", sw=4))
    p.append(rect_fill(90, 78, 20, 30, 8, b))
    p.append(rect(90, 78, 20, 30, 8, "none", sw=4))
    p.append(sp())
    return "".join(p)

MEDIA = [
    ("play-button", play_button), ("pause-button", pause_button),
    ("stop-button", stop_button), ("record-button", record_button),
    ("rewind", rewind), ("fast-forward", fast_forward),
    ("skip-next", skip_next), ("skip-previous", skip_previous),
    ("shuffle", shuffle), ("repeat", repeat), ("repeat-one", repeat_one),
    ("volume-up", volume_up), ("volume-down", volume_down),
    ("volume-mute", volume_mute), ("volume-max", volume_max),
    ("subtitles", subtitles), ("captions", captions),
    ("fullscreen", fullscreen), ("fullscreen-exit", fullscreen_exit),
    ("picture-in-picture", picture_in_picture), ("cast", cast),
    ("airplay", airplay), ("live", live), ("live-dot", live_dot),
    ("stream", stream), ("stream-key", stream_key),
    ("playlist", playlist), ("playlist-add", playlist_add),
    ("playlist-play", playlist_play), ("album", album),
    ("album-cover", album_cover), ("podcast", podcast),
    ("podcast-mic", podcast_mic), ("radio-live", radio_live),
    ("tv-stream", tv_stream), ("movie-play", movie_play),
    ("video-play", video_play), ("video-pause", video_pause),
    ("video-record", video_record), ("camera-roll", camera_roll),
    ("film-roll", film_roll), ("clapperboard", clapperboard),
    ("director-chair", director_chair), ("spotlight", spotlight),
    ("stage", stage), ("equalizer", equalizer),
    ("equalizer-bars", equalizer_bars), ("waveform", waveform),
    ("audio-wave", audio_wave), ("headphones-wireless", headphones_wireless),
]

if __name__ == "__main__":
    assert len(MEDIA) == 50, len(MEDIA)
    for name, fn in MEDIA:
        save(name, fn())
