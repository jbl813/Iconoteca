#!/usr/bin/env python3
"""ICONOTECA — 50 ícones-fonte de DINOSSAUROS E EXTINTOS (source, Lineal Color).
Derivado do kit do Pacote 1 (emojis-p1/kit.py): contorno #1B2433 sw=6,
detalhes sw=4, paleta fechada, objeto apertado 100-112.
Cada função retorna o inner SVG; save() grava source/svg/<nome>.svg
(sem sobrescrever arquivos existentes).
Arquétipos: terópode bípede, ceratopsiano quadrúpede, saurópode de
pescoço longo, blindado (estego/anquilossauro), hadrossauro de bico
de pato e voador — cada um com um traço distintivo próprio.
"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import *

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "svg")
os.makedirs(OUT, exist_ok=True)

def save(name, inner):
    p = os.path.join(OUT, name + ".svg")
    if os.path.exists(p):
        print("EXISTE — não sobrescrevo:", name)
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(svg_wrap(inner, name))
    print(name, os.path.getsize(p), "bytes")
    return True

# ------------------------------------------------------------- auxiliares
def eye(x, y, r=5):
    return circ_fill(x, y, r, OUTLINE) + circ_fill(x - 2, y - 2, 2, WHITE)

def sp(cx=110, cy=18, s=8):
    return spark(cx, cy, s)

def _el_d(cx, cy, rx, ry):
    return (f"M {cx-rx} {cy} A {rx} {ry} 0 1 0 {cx+rx} {cy} "
            f"A {rx} {ry} 0 1 0 {cx-rx} {cy} Z")

def _body_el(cx, cy, rx, ry, fam):
    """Corpo elíptico: base, sombra (metade inferior), luz, contorno."""
    base, sh, li = fam
    return [path_fill(_el_d(cx, cy, rx, ry), base),
            path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 0 0 {cx+rx} {cy} Z", sh),
            light_line(round(cx - rx * 0.62), round(cy - ry * 0.42),
                       round(cx - rx * 0.25), round(cy - ry * 0.72), li, sw=7),
            path(_el_d(cx, cy, rx, ry), "none")]

def _head_circ(cx, cy, r, fam):
    base, sh, li = fam
    return [circ_fill(cx, cy, r, base),
            shadow_cap_circle(cx, cy, r, cy + r * 0.45, sh),
            light_line(round(cx - r * 0.55), round(cy - r * 0.45),
                       round(cx - r * 0.2), round(cy - r * 0.7), li, sw=7),
            circ(cx, cy, r, "none")]

def _head_el(cx, cy, rx, ry, fam):
    base, sh, li = fam
    return [path_fill(_el_d(cx, cy, rx, ry), base),
            path_fill(f"M {cx-rx} {cy} A {rx} {ry} 0 0 0 {cx+rx} {cy} Z", sh),
            light_line(round(cx - rx * 0.6), round(cy - ry * 0.4),
                       round(cx - rx * 0.2), round(cy - ry * 0.7), li, sw=6),
            path(_el_d(cx, cy, rx, ry), "none")]

def _tail(bx, by, tx, ty, w, fill):
    """Cauda afilada do ponto (bx,by) até a ponta (tx,ty), largura w na base."""
    mx, my = (bx + tx) / 2, (by + ty) / 2
    d = (f"M {bx} {by - w / 2} Q {mx} {my - 7} {tx} {ty} "
         f"Q {mx} {my + 7} {bx} {by + w / 2} Z")
    return path(d, fill)

def _leg(x, y, w, h, fill):
    return rect(x, y, w, h, 5, fill)

def _foot(x, y, w, fill):
    return rect(x, y, w, 8, 4, fill)

def _spike(x, y, w, h, fill, sw=SW_MAIN):
    """Triângulo apontando para cima, base em (x,y)."""
    return polygon(f"{x},{y} {x + w},{y} {x + w / 2},{y - h}", fill, sw=sw)

def _horn_up(x, y, w, h, fill, sw=SW_MAIN):
    return _spike(x, y, w, h, fill, sw=sw)

def _frill(hx, hy, r, fill, accent):
    """Babado (frill) em meio-disco atrás da cabeça, à esquerda dela."""
    d = f"M {hx - 4} {hy - r} A {r} {r} 0 0 0 {hx - 4} {hy + r} Z"
    return [path_fill(d, fill),
            path_fill(f"M {hx - 4} {hy + r * 0.35} A {r} {r} 0 0 0 {hx - 4} {hy + r} Z", accent),
            path(d, "none")]

def _snout(hx, hy, hr, snout, fill):
    """Focinho em cunha para a direita, desenhado ANTES da cabeça."""
    return polygon(f"{hx},{hy - hr * 0.5} {hx + snout},{hy + 1} {hx},{hy + hr * 0.5}", fill)

# ------------------------------------------------------------- arquétipos
def _biped(fam, hx=92, hy=44, hr=13, snout=16, tx=12, ty=56):
    """Terópode bípede voltado para a direita: cauda, pernas, corpo,
    cabeça redonda + focinho em cunha. Retorna lista de partes."""
    g, gs, gl = fam
    p = []
    p.append(_tail(40, 76, tx, ty, 16, g))
    p.append(_leg(48, 88, 11, 22, g))
    p.append(_leg(64, 88, 11, 22, g))
    p.append(_foot(46, 106, 22, g))
    p.append(_foot(62, 106, 22, g))
    p += _body_el(62, 74, 27, 19, fam)
    p.append(_snout(hx, hy, hr, snout, g))
    p += _head_circ(hx, hy, hr, fam)
    # linha da mandíbula + olho
    p.append(line(hx + 2, hy + 6, hx + snout - 3, hy + 2, OUTLINE))
    p.append(eye(hx + 2, hy - 4))
    # bracinhos de 2 dedos
    p.append(line(80, 76, 88, 82, OUTLINE, sw=5))
    p.append(line(80, 82, 88, 88, OUTLINE, sw=5))
    return p

def _quad(fam, hx=98, hy=58, hr=13, tx=12, ty=66, legs=(36, 52, 74, 90)):
    """Quadrúpede voltado para a direita: cauda, 4 pernas, corpo, cabeça."""
    g, gs, gl = fam
    p = []
    p.append(_tail(34, 80, tx, ty, 14, g))
    for x in legs:
        p.append(_leg(x, 90, 10, 22, g))
    p += _body_el(64, 78, 34, 20, fam)
    p += _head_circ(hx, hy, hr, fam)
    p.append(eye(hx + 2, hy - 4))
    return p

def _sauropod(fam, neck_top=(104, 26), tail_tip=(10, 52), rx=36, ry=20,
              neck_w=14, head_r=11):
    """Saurópode: cauda longa, 4 pernas, corpo grande, pescoço curvo
    (double_path) e cabeça pequena no alto."""
    g, gs, gl = fam
    p = []
    p.append(_tail(28, 80, tail_tip[0], tail_tip[1], 15, g))
    for x in (32, 46, 70, 84):
        p.append(_leg(x, 90, 11, 22, g))
    p += _body_el(62, 80, rx, ry, fam)
    p.append(double_path(f"M 90 70 Q 102 48 {neck_top[0]} {neck_top[1] + 6}",
                         g, w=neck_w, ow=neck_w + 10))
    p += _head_circ(neck_top[0], neck_top[1], head_r, fam)
    p.append(eye(neck_top[0] + 2, neck_top[1] - 3, r=4))
    p.append(line(neck_top[0] + 2, neck_top[1] + 4, neck_top[0] + head_r - 1,
                  neck_top[1] + 2, OUTLINE))
    return p

# ---------------------------------------------------------------- 1 t-rex
def t_rex():
    g, gs, gl = FAM["verde"]
    p = _biped(FAM["verde"], hx=90, hy=42, hr=15, snout=20, tx=10, ty=54)
    # mandíbula inferior + dentes
    p.append(polygon("92,52 110,50 96,60", gs))
    p.append(polygon("96,51 100,51 98,55", WHITE, sw=4))
    p.append(polygon("104,50 108,50 106,54", WHITE, sw=4))
    # sobrancelha pesada + listras no dorso
    p.append(line(84, 32, 96, 30, OUTLINE, sw=5))
    p.append(line(40, 62, 52, 60, gs, sw=5))
    p.append(line(44, 70, 56, 68, gs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 2 triceratops
def triceratops():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(_tail(34, 80, 12, 66, 14, o))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, o))
    # babado grande com espinhos na borda
    p += _frill(100, 60, 24, o, os_)
    for sx, sy in ((78, 42), (74, 58), (78, 76)):
        p.append(_spike(sx - 4, sy, 9, 10, FAM["amarelo"][0], sw=4))
    p += _body_el(64, 78, 34, 20, FAM["laranja"])
    # cabeça + bico
    p += _head_circ(100, 60, 13, FAM["laranja"])
    p.append(polygon("100,56 118,60 100,66", FAM["amarelo"][0]))
    p.append(eye(100, 54))
    # 3 chifres: nariz + 2 sobre os olhos
    p.append(_horn_up(108, 58, 7, 12, NEUTRAL_LIGHT))
    p.append(_horn_up(94, 46, 8, 16, NEUTRAL_LIGHT))
    p.append(_horn_up(104, 44, 8, 16, NEUTRAL_LIGHT))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 3 stegosaurus
def stegosaurus():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(_tail(34, 80, 10, 62, 13, g))
    # espinhos na cauda (thagomizer)
    for sx, sy in ((16, 66), (22, 60)):
        p.append(_spike(sx, sy, 7, 12, NEUTRAL_LIGHT, sw=4))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, g))
    # placas dorsais (antes do corpo, bases escondidas por ele)
    for px, ph in ((38, 20), (52, 26), (66, 26), (80, 20)):
        p.append(_spike(px, 66, 14, ph, FAM["laranja"][0]))
    p += _body_el(64, 78, 34, 20, FAM["verde"])
    # cabeça pequena e baixa
    p += _head_circ(100, 66, 10, FAM["verde"])
    p.append(polygon("100,63 114,66 100,70", FAM["amarelo"][0]))
    p.append(eye(100, 62, r=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 4 brontosaurus
def brontosaurus():
    b, bs, bl = FAM["azul"]
    p = _sauropod(FAM["azul"], neck_top=(106, 28), tail_tip=(10, 56), rx=36, ry=20)
    # manchas no dorso
    p.append(circ_fill(52, 66, 5, bl))
    p.append(circ_fill(68, 64, 5, bl))
    p.append(circ_fill(80, 68, 4, bl))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 5 velociraptor
def velociraptor():
    b, bs, bl = FAM["azul"]
    p = _biped(FAM["azul"], hx=92, hy=44, hr=12, snout=18, tx=10, ty=52)
    # crista de penas na cabeça + penas na cauda
    p.append(polygon("84,34 88,20 94,32", FAM["ciano"][0]))
    p.append(polygon("90,32 96,18 100,32", FAM["ciano"][0]))
    p.append(polygon("24,58 14,50 20,62", FAM["ciano"][0]))
    # garra em foice no pé dianteiro
    p.append(polygon("84,106 96,106 84,98", NEUTRAL_LIGHT, sw=4))
    # listras
    p.append(line(44, 64, 56, 62, bs, sw=5))
    p.append(line(46, 72, 58, 70, bs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 6 pterodactyl
def pterodactyl():
    r, rs, rl = FAM["roxo"]
    p = []
    # asas-membrana horizontais, estendidas para os lados (antes do corpo)
    d_esq = "M 60 62 L 14 38 Q 28 58 42 74 Z"
    d_dir = "M 68 62 L 114 38 Q 100 58 86 74 Z"
    p.append(path_fill(d_esq, rl))
    p.append(path(d_esq, "none"))
    p.append(path_fill(d_dir, rl))
    p.append(path(d_dir, "none"))
    p.append(line(60, 62, 14, 38, OUTLINE, sw=4))
    p.append(line(68, 62, 114, 38, OUTLINE, sw=4))
    # cauda curta + perninhas
    p.append(_tail(58, 78, 46, 94, 8, r))
    p.append(line(58, 82, 54, 100, OUTLINE, sw=5))
    p.append(line(68, 82, 72, 100, OUTLINE, sw=5))
    p += _body_el(64, 72, 18, 12, FAM["roxo"])
    # cabeça com crista alta + bico longo e fino
    p.append(polygon("82,58 72,28 98,48", FAM["amarelo"][0]))
    p += _head_circ(86, 56, 11, FAM["roxo"])
    p.append(polygon("86,52 118,56 86,61", FAM["laranja"][0]))
    p.append(line(88, 58, 110, 58, OUTLINE, sw=4))
    p.append(eye(86, 52, r=4))
    p.append(sp(16, 16))
    return "".join(p)

# ---------------------------------------------------------------- 7 ankylosaurus
def ankylosaurus():
    o, os_, ol = FAM["laranja"]
    p = []
    # clava na cauda
    p.append(_tail(34, 80, 14, 74, 12, o))
    p.append(circ(16, 74, 9, os_))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, o))
    # placas de armadura no dorso
    for px in (40, 54, 68, 82):
        p.append(polygon(f"{px},64 {px+10},64 {px+5},56", NEUTRAL_MID))
    p += _body_el(64, 78, 34, 20, FAM["laranja"])
    # espinhos laterais
    for sx in (40, 58, 76):
        p.append(_spike(sx, 90, 8, 9, NEUTRAL_LIGHT, sw=4))
    # cabeça baixa e blindada
    p += _head_circ(100, 68, 11, FAM["laranja"])
    p.append(polygon("100,65 114,68 100,72", FAM["amarelo"][0]))
    p.append(eye(100, 64, r=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 8 brachiosaurus
def brachiosaurus():
    g, gs, gl = FAM["verde"]
    p = _sauropod(FAM["verde"], neck_top=(108, 20), tail_tip=(12, 58), rx=36, ry=20,
                  neck_w=15, head_r=11)
    # pescoço quase vertical + narina alta
    p.append(circ_fill(112, 16, 2, OUTLINE))
    p.append(line(48, 68, 60, 66, gl, sw=5))
    p.append(sp(16, 16))
    return "".join(p)

# ---------------------------------------------------------------- 9 diplodocus
def diplodocus():
    c, cs, cl = FAM["ciano"]
    p = _sauropod(FAM["ciano"], neck_top=(106, 30), tail_tip=(8, 44), rx=34, ry=19,
                  neck_w=11, head_r=10)
    # cauda-chicote extra longa + listras
    p.append(line(48, 66, 62, 64, cl, sw=5))
    p.append(line(52, 74, 66, 72, cl, sw=5))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 10 spinosaurus
def spinosaurus():
    v, vs, vl = FAM["vermelho"]
    p = []
    # vela dorsal alta (antes do corpo: bases escondidas por ele)
    p.append(polygon("44,60 52,22 60,60", FAM["laranja"][0]))
    p.append(polygon("56,60 64,18 72,60", FAM["laranja"][0]))
    p.append(polygon("68,60 76,24 84,60", FAM["laranja"][0]))
    p += _biped(FAM["vermelho"], hx=92, hy=44, hr=13, snout=20, tx=10, ty=54)
    # crista nasal
    p.append(polygon("88,32 94,24 98,32", FAM["amarelo"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 11 allosaurus
def allosaurus():
    o, os_, ol = FAM["laranja"]
    p = _biped(FAM["laranja"], hx=90, hy=42, hr=14, snout=20, tx=10, ty=54)
    # chifres nas sobrancelhas + dentes
    p.append(_horn_up(86, 34, 8, 10, FAM["amarelo"][0], sw=4))
    p.append(_horn_up(96, 32, 8, 10, FAM["amarelo"][0], sw=4))
    p.append(polygon("96,51 100,51 98,55", WHITE, sw=4))
    p.append(polygon("104,50 108,50 106,54", WHITE, sw=4))
    p.append(line(42, 64, 54, 62, os_, sw=5))
    p.append(line(46, 72, 58, 70, os_, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 12 iguanodon
def iguanodon():
    g, gs, gl = FAM["verde"]
    p = _quad(FAM["verde"], hx=100, hy=56, hr=13, tx=12, ty=64)
    # bico + esporão no polegar
    p.append(polygon("100,52 118,56 100,62", FAM["amarelo"][0]))
    p.append(_horn_up(88, 84, 6, 12, NEUTRAL_LIGHT, sw=4))
    # crista nasal pequena + listras
    p.append(polygon("94,44 100,36 106,44", gl))
    p.append(line(44, 70, 58, 68, gs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 13 parasaurolophus
def parasaurolophus():
    b, bs, bl = FAM["azul"]
    p = _quad(FAM["azul"], hx=98, hy=60, hr=12, tx=12, ty=64)
    # crista tubular longa para trás
    p.append(path("M 92 50 Q 66 28 52 34", "none", sw=6, stroke=FAM["laranja"][0]))
    p.append(path("M 92 50 Q 66 28 52 34", "none", sw=14, stroke=OUTLINE))
    # redesenha a crista laranja por cima do contorno grosso
    p.append(path("M 92 50 Q 66 28 52 34", "none", sw=8, stroke=FAM["laranja"][0]))
    p.append(polygon("98,56 116,60 98,65", FAM["amarelo"][0]))
    p.append(line(44, 70, 58, 68, bs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 14 pachycephalosaurus
def pachycephalosaurus():
    r, rs, rl = FAM["roxo"]
    p = _biped(FAM["roxo"], hx=92, hy=44, hr=12, snout=12, tx=10, ty=56)
    # cúpula óssea grande na cabeça
    p.append(path_fill("M 80 40 A 13 13 0 0 1 106 40 Z", FAM["amarelo"][0]))
    p.append(path("M 80 40 A 13 13 0 0 1 106 40", "none", sw=4))
    # espinhos ao redor da cúpula
    for sx in (82, 92, 102):
        p.append(_spike(sx, 40, 6, 8, NEUTRAL_LIGHT, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 15 dilophosaurus
def dilophosaurus():
    a, a_s, a_l = FAM["amarelo"]
    p = _biped(FAM["amarelo"], hx=92, hy=44, hr=12, snout=16, tx=10, ty=54)
    # crista dupla na cabeça
    p.append(polygon("84,34 88,18 94,32", FAM["laranja"][0]))
    p.append(polygon("94,32 100,18 104,34", FAM["laranja"][0]))
    p.append(line(44, 64, 56, 62, a_s, sw=5))
    p.append(line(46, 72, 58, 70, a_s, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 16 gallimimus
def gallimimus():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(_tail(44, 76, 12, 58, 12, c))
    # pernas longas de avestruz
    p.append(_leg(52, 86, 8, 26, c))
    p.append(_leg(66, 86, 8, 26, c))
    p.append(_foot(48, 108, 18, c))
    p.append(_foot(62, 108, 18, c))
    p += _body_el(62, 74, 25, 16, FAM["ciano"])
    # pescoço longo e fino + cabeça pequena
    p.append(double_path("M 84 66 Q 94 50 96 36", c, w=9, ow=19))
    p += _head_circ(97, 30, 9, FAM["ciano"])
    p.append(polygon("97,27 112,30 97,34", FAM["laranja"][0]))
    p.append(eye(97, 27, r=4))
    # bracinhos com 3 dedos
    p.append(line(78, 76, 86, 82, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 17 compsognathus
def compsognathus():
    g, gs, gl = FAM["verde"]
    p = _biped(FAM["verde"], hx=88, hy=48, hr=10, snout=12, tx=8, ty=60)
    # corpo menor: cobre com elipse menor por cima? mantém — listras finas
    p.append(line(46, 66, 56, 64, gs, sw=4))
    p.append(line(48, 73, 58, 71, gs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 18 archaeopteryx
def archaeopteryx():
    b, bs, bl = FAM["azul"]
    p = []
    # cauda em leque de penas
    p.append(_tail(46, 74, 10, 88, 14, bs))
    p.append(line(34, 78, 18, 84, OUTLINE, sw=4))
    p.append(line(34, 82, 20, 90, OUTLINE, sw=4))
    # asas largas e curvas, em leque sobre o corpo
    d_asa1 = "M 56 58 Q 28 44 18 62 Q 34 74 58 70 Z"
    d_asa2 = "M 60 56 Q 46 32 34 42 Q 46 58 62 62 Z"
    p.append(path_fill(d_asa1, bl))
    p.append(path(d_asa1, "none"))
    p.append(path_fill(d_asa2, bl))
    p.append(path(d_asa2, "none"))
    p.append(line(52, 60, 28, 56, OUTLINE, sw=4))
    # perninhas
    p.append(line(56, 86, 52, 104, OUTLINE, sw=5))
    p.append(line(68, 86, 72, 104, OUTLINE, sw=5))
    p += _body_el(62, 74, 24, 16, FAM["azul"])
    # cabeça com bico + crista de penas
    p.append(polygon("84,58 78,44 90,56", FAM["ciano"][0]))
    p += _head_circ(86, 60, 11, FAM["azul"])
    p.append(polygon("86,57 104,60 86,64", FAM["laranja"][0]))
    p.append(eye(86, 56, r=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 19 microraptor
def microraptor():
    r, rs, rl = FAM["roxo"]
    p = []
    # 4 asas largas e curvas: 2 superiores + 2 inferiores
    d_sup_e = "M 58 64 Q 30 44 24 60 Q 40 70 58 70 Z"
    d_sup_d = "M 68 64 Q 96 44 102 60 Q 86 70 68 70 Z"
    d_inf_e = "M 56 78 Q 34 82 30 94 Q 46 92 58 84 Z"
    d_inf_d = "M 70 78 Q 92 82 96 94 Q 80 92 68 84 Z"
    for d in (d_sup_e, d_sup_d, d_inf_e, d_inf_d):
        p.append(path_fill(d, rl))
        p.append(path(d, "none"))
    # cauda longa em leque
    p.append(_tail(52, 76, 12, 92, 9, rs))
    p.append(polygon("14,90 8,98 18,94", rl))
    p += _body_el(63, 72, 16, 11, FAM["roxo"])
    p += _head_circ(84, 60, 10, FAM["roxo"])
    p.append(polygon("84,57 100,60 84,64", FAM["laranja"][0]))
    p.append(eye(84, 56, r=4))
    # crista
    p.append(polygon("78,52 82,40 88,50", FAM["ciano"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 20 oviraptor
def oviraptor():
    o, os_, ol = FAM["laranja"]
    p = _biped(FAM["laranja"], hx=90, hy=44, hr=12, snout=10, tx=10, ty=56)
    # crista em capacete + bico sem dentes
    p.append(path_fill("M 80 38 A 12 12 0 0 1 104 38 Z", FAM["vermelho"][0]))
    p.append(path("M 80 38 A 12 12 0 0 1 104 38", "none", sw=4))
    p.append(polygon("90,40 104,44 90,48", FAM["amarelo"][0]))
    # penas na cauda
    p.append(polygon("22,58 12,50 18,62", FAM["amarelo"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 21 protoceratops
def protoceratops():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(_tail(34, 80, 12, 66, 13, a))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, a))
    # babado pequeno e redondo
    p += _frill(100, 60, 18, a, a_s)
    p += _body_el(64, 78, 34, 20, FAM["amarelo"])
    p += _head_circ(100, 60, 12, FAM["amarelo"])
    # bico de papagaio, sem chifres grandes
    p.append(polygon("100,56 116,60 100,65", FAM["laranja"][0]))
    p.append(eye(100, 54))
    p.append(_horn_up(104, 56, 5, 7, NEUTRAL_LIGHT, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 22 corythosaurus
def corythosaurus():
    g, gs, gl = FAM["verde"]
    p = _quad(FAM["verde"], hx=98, hy=62, hr=12, tx=12, ty=64)
    # crista em capacete (meia-lua) sobre a cabeça
    p.append(path_fill("M 86 56 A 13 13 0 0 1 112 56 Z", FAM["amarelo"][0]))
    p.append(path("M 86 56 A 13 13 0 0 1 112 56", "none", sw=4))
    # bico de pato
    p.append(polygon("98,58 118,62 98,67", FAM["amarelo"][0]))
    p.append(line(46, 70, 60, 68, gs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 23 maiasaura
def maiasaura():
    r, rs, rl = FAM["rosa"]
    p = _quad(FAM["rosa"], hx=98, hy=60, hr=12, tx=12, ty=64)
    # bico de pato largo + pequena saliência no focinho
    p.append(polygon("98,56 120,60 98,66", FAM["amarelo"][0]))
    p.append(circ_fill(108, 56, 4, rs))
    p.append(line(46, 70, 60, 68, rs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 24 edmontosaurus
def edmontosaurus():
    b, bs, bl = FAM["azul"]
    p = _quad(FAM["azul"], hx=98, hy=60, hr=12, tx=12, ty=64)
    # bico de pato + crista carnuda pequena
    p.append(polygon("98,56 120,60 98,66", FAM["amarelo"][0]))
    p.append(polygon("92,50 98,42 102,50", FAM["ciano"][0]))
    p.append(line(46, 70, 60, 68, bs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 25 camarasaurus
def camarasaurus():
    o, os_, ol = FAM["laranja"]
    p = _sauropod(FAM["laranja"], neck_top=(104, 34), tail_tip=(12, 58), rx=36, ry=20,
                  neck_w=15, head_r=12)
    # cabeça quadrada e alta + manchas
    p.append(circ_fill(52, 66, 5, ol))
    p.append(circ_fill(68, 64, 5, ol))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 26 apatosaurus
def apatosaurus():
    g, gs, gl = FAM["verde"]
    p = _sauropod(FAM["verde"], neck_top=(106, 28), tail_tip=(8, 48), rx=37, ry=21)
    p.append(line(46, 68, 60, 66, gl, sw=5))
    p.append(line(50, 76, 64, 74, gl, sw=5))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 27 argentinosaurus
def argentinosaurus():
    c, cs, cl = FAM["ciano"]
    p = _sauropod(FAM["ciano"], neck_top=(106, 24), tail_tip=(8, 54), rx=40, ry=22,
                  neck_w=16, head_r=11)
    # corpo gigante: listras de sombra extra
    p.append(line(44, 66, 58, 64, cl, sw=5))
    p.append(line(48, 74, 62, 72, cl, sw=5))
    p.append(sp(16, 16))
    return "".join(p)

# ---------------------------------------------------------------- 28 giganotosaurus
def giganotosaurus():
    v, vs, vl = FAM["vermelho"]
    p = _biped(FAM["vermelho"], hx=88, hy=40, hr=16, snout=22, tx=10, ty=54)
    # cabeça enorme + cristas nas sobrancelhas + dentes
    p.append(polygon("84,30 90,20 96,30", FAM["amarelo"][0]))
    p.append(polygon("96,28 102,18 106,28", FAM["amarelo"][0]))
    p.append(polygon("96,51 100,51 98,56", WHITE, sw=4))
    p.append(polygon("104,50 108,50 106,55", WHITE, sw=4))
    p.append(line(42, 64, 54, 62, vs, sw=5))
    p.append(line(46, 72, 58, 70, vs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 29 carnotaurus
def carnotaurus():
    r, rs, rl = FAM["roxo"]
    p = _biped(FAM["roxo"], hx=92, hy=44, hr=13, snout=18, tx=10, ty=54)
    # 2 chifres sobre os olhos + bracinhos minúsculos
    p.append(_horn_up(86, 34, 8, 12, FAM["amarelo"][0], sw=4))
    p.append(_horn_up(97, 33, 8, 12, FAM["amarelo"][0], sw=4))
    p.append(line(44, 64, 56, 62, rs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 30 baryonyx
def baryonyx():
    b, bs, bl = FAM["azul"]
    p = _biped(FAM["azul"], hx=92, hy=44, hr=12, snout=20, tx=10, ty=56)
    # focinho de crocodilo + garra gigante no polegar
    p.append(polygon("92,40 112,44 92,48", bs))
    p.append(polygon("82,80 92,92 84,94", NEUTRAL_LIGHT, sw=4))
    p.append(line(82, 78, 90, 90, OUTLINE, sw=5))
    # crista nasal baixa
    p.append(polygon("86,34 92,26 98,34", FAM["ciano"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 31 suchomimus
def suchomimus():
    c, cs, cl = FAM["ciano"]
    p = []
    # vela baixa nas costas (antes do corpo)
    p.append(polygon("46,62 54,40 62,62", FAM["azul"][0]))
    p.append(polygon("60,62 68,38 76,62", FAM["azul"][0]))
    p.append(polygon("74,62 80,44 86,62", FAM["azul"][0]))
    p += _biped(FAM["ciano"], hx=92, hy=44, hr=12, snout=20, tx=10, ty=56)
    # focinho longo + garra grande
    p.append(polygon("82,80 92,92 84,94", NEUTRAL_LIGHT, sw=4))
    p.append(line(82, 78, 90, 90, OUTLINE, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 32 therizinosaurus
def therizinosaurus():
    g, gs, gl = FAM["verde"]
    p = _biped(FAM["verde"], hx=90, hy=44, hr=12, snout=12, tx=10, ty=56)
    # braços curtos com garras grandes, colados à frente do corpo
    p.append(line(80, 74, 92, 86, OUTLINE, sw=6))
    p.append(polygon("92,86 103,94 94,97", NEUTRAL_LIGHT, sw=4))
    p.append(line(78, 80, 88, 90, OUTLINE, sw=6))
    p.append(polygon("88,90 97,98 89,100", NEUTRAL_LIGHT, sw=4))
    # penas no dorso
    p.append(polygon("44,60 40,48 50,58", gl))
    p.append(polygon("56,58 54,46 62,56", gl))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 33 deinonychus
def deinonychus():
    v, vs, vl = FAM["vermelho"]
    p = _biped(FAM["vermelho"], hx=92, hy=44, hr=12, snout=16, tx=10, ty=52)
    # garra em foice grande + penas na cabeça e cauda
    p.append(polygon("84,106 98,106 84,96", NEUTRAL_LIGHT, sw=4))
    p.append(polygon("84,34 88,20 94,32", FAM["laranja"][0]))
    p.append(polygon("24,58 14,50 20,62", FAM["laranja"][0]))
    p.append(line(44, 64, 56, 62, vs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 34 troodon
def troodon():
    a, a_s, a_l = FAM["amarelo"]
    p = _biped(FAM["amarelo"], hx=92, hy=44, hr=12, snout=14, tx=10, ty=54)
    # olho grande (inteligente) + corpo esguio
    p.append(circ_fill(94, 40, 7, OUTLINE))
    p.append(circ_fill(92, 38, 3, WHITE))
    p.append(line(44, 64, 56, 62, a_s, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 35 coelophysis
def coelophysis():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(_tail(42, 76, 8, 62, 10, o))
    p.append(_leg(50, 88, 8, 24, o))
    p.append(_leg(64, 88, 8, 24, o))
    p.append(_foot(46, 108, 18, o))
    p.append(_foot(60, 108, 18, o))
    p += _body_el(62, 74, 24, 14, FAM["laranja"])
    # pescoço em S + cabeça pequena
    p.append(double_path("M 84 68 Q 92 54 94 40", o, w=8, ow=18))
    p += _head_circ(95, 34, 9, FAM["laranja"])
    p.append(polygon("95,31 110,34 95,38", FAM["amarelo"][0]))
    p.append(eye(95, 31, r=4))
    p.append(line(46, 66, 56, 64, os_, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 36 herrerasaurus
def herrerasaurus():
    r, rs, rl = FAM["rosa"]
    p = _biped(FAM["rosa"], hx=90, hy=44, hr=13, snout=18, tx=8, ty=58)
    # cabeça grande primitiva + dentes + cauda extra longa
    p.append(polygon("96,51 100,51 98,55", WHITE, sw=4))
    p.append(polygon("104,50 108,50 106,54", WHITE, sw=4))
    p.append(line(44, 64, 56, 62, rs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 37 eoraptor
def eoraptor():
    g, gs, gl = FAM["verde"]
    p = _biped(FAM["verde"], hx=88, hy=48, hr=10, snout=12, tx=8, ty=60)
    # pequeno e primitivo: mão com 5 dedos (tracinhos)
    p.append(line(80, 78, 88, 82, OUTLINE, sw=4))
    p.append(line(80, 82, 88, 86, OUTLINE, sw=4))
    p.append(line(46, 66, 56, 64, gs, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 38 plateosaurus
def plateosaurus():
    a, a_s, a_l = FAM["amarelo"]
    p = []
    p.append(_tail(36, 80, 10, 64, 13, a))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, a))
    p += _body_el(64, 78, 34, 19, FAM["amarelo"])
    # pescoço longo + cabeça pequena + garra no polegar
    p.append(double_path("M 92 68 Q 102 52 104 38", a, w=11, ow=21))
    p += _head_circ(105, 32, 10, FAM["amarelo"])
    p.append(polygon("105,29 118,32 105,36", FAM["laranja"][0]))
    p.append(eye(105, 29, r=4))
    p.append(_horn_up(88, 84, 6, 12, NEUTRAL_LIGHT, sw=4))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 39 lesothosaurus
def lesothosaurus():
    c, cs, cl = FAM["ciano"]
    p = _biped(FAM["ciano"], hx=88, hy=48, hr=10, snout=10, tx=8, ty=60)
    # olho grande + bico pequeno
    p.append(circ_fill(90, 44, 6, OUTLINE))
    p.append(circ_fill(88, 42, 2, WHITE))
    p.append(polygon("88,45 100,48 88,51", FAM["amarelo"][0]))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 40 heterodontosaurus
def heterodontosaurus():
    r, rs, rl = FAM["rosa"]
    p = _biped(FAM["rosa"], hx=90, hy=46, hr=11, snout=10, tx=10, ty=58)
    # presas (caninos) + crista de cerdas
    p.append(polygon("96,52 99,52 97,58", WHITE, sw=4))
    p.append(polygon("102,52 105,52 103,58", WHITE, sw=4))
    p.append(line(82, 36, 86, 28, OUTLINE, sw=4))
    p.append(line(88, 34, 92, 26, OUTLINE, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 41 psittacosaurus
def psittacosaurus():
    r, rs, rl = FAM["roxo"]
    p = _quad(FAM["roxo"], hx=98, hy=60, hr=12, tx=12, ty=64)
    # bico de papagaio grande e adunco + espinhos nas bochechas
    p.append(polygon("98,54 122,60 100,68", FAM["amarelo"][0]))
    p.append(line(100, 62, 114, 62, OUTLINE, sw=4))
    p.append(_horn_up(88, 66, 5, 9, NEUTRAL_LIGHT, sw=4))
    p.append(line(46, 70, 60, 68, rs, sw=5))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 42 stegoceras
def stegoceras():
    a, a_s, a_l = FAM["amarelo"]
    p = _biped(FAM["amarelo"], hx=92, hy=44, hr=12, snout=10, tx=10, ty=56)
    # cúpula espessa + espinhos na nuca
    p.append(path_fill("M 80 40 A 13 13 0 0 1 106 40 Z", FAM["laranja"][0]))
    p.append(path("M 80 40 A 13 13 0 0 1 106 40", "none", sw=4))
    for sx in (82, 92, 102):
        p.append(_spike(sx, 40, 6, 8, NEUTRAL_LIGHT, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 43 styracosaurus
def styracosaurus():
    v, vs, vl = FAM["vermelho"]
    p = []
    p.append(_tail(34, 80, 12, 66, 14, v))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, v))
    # babado com espinhos longos na borda
    p += _frill(100, 60, 24, v, vs)
    for sx, sy, sh in ((80, 40, 16), (74, 56, 18), (76, 74, 14)):
        p.append(_spike(sx - 4, sy, 8, sh, FAM["amarelo"][0], sw=4))
    p += _body_el(64, 78, 34, 20, FAM["vermelho"])
    p += _head_circ(100, 60, 13, FAM["vermelho"])
    p.append(polygon("100,56 118,60 100,66", FAM["amarelo"][0]))
    p.append(eye(100, 54))
    # chifre nasal longo
    p.append(_horn_up(106, 58, 8, 18, NEUTRAL_LIGHT))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 44 chasmosaurus
def chasmosaurus():
    o, os_, ol = FAM["laranja"]
    p = []
    p.append(_tail(34, 80, 12, 66, 14, o))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, o))
    # babado ENORME e aberto
    p += _frill(102, 60, 30, o, os_)
    p += _body_el(64, 78, 34, 20, FAM["laranja"])
    p += _head_circ(102, 60, 12, FAM["laranja"])
    p.append(polygon("102,56 118,60 102,66", FAM["amarelo"][0]))
    p.append(eye(102, 54))
    p.append(_horn_up(108, 58, 6, 10, NEUTRAL_LIGHT, sw=4))
    p.append(_horn_up(96, 48, 7, 12, NEUTRAL_LIGHT, sw=4))
    p.append(sp(16, 18))
    return "".join(p)

# ---------------------------------------------------------------- 45 pentaceratops
def pentaceratops():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(_tail(34, 80, 12, 66, 14, g))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, g))
    # babado com 2 espinhos nas bochechas + 3 chifres no rosto
    p += _frill(100, 60, 24, g, gs)
    p.append(_horn_up(80, 70, 6, 10, NEUTRAL_LIGHT, sw=4))
    p.append(_horn_up(80, 52, 6, 10, NEUTRAL_LIGHT, sw=4))
    p += _body_el(64, 78, 34, 20, FAM["verde"])
    p += _head_circ(100, 60, 13, FAM["verde"])
    p.append(polygon("100,56 118,60 100,66", FAM["amarelo"][0]))
    p.append(eye(100, 54))
    p.append(_horn_up(108, 58, 7, 12, NEUTRAL_LIGHT))
    p.append(_horn_up(94, 46, 8, 16, NEUTRAL_LIGHT))
    p.append(_horn_up(104, 44, 8, 16, NEUTRAL_LIGHT))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 46 centrosaurus
def centrosaurus():
    b, bs, bl = FAM["azul"]
    p = []
    p.append(_tail(34, 80, 12, 66, 14, b))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, b))
    # babado com ganchos na borda
    p += _frill(100, 60, 22, b, bs)
    for sx, sy in ((80, 44), (78, 62), (82, 76)):
        p.append(_spike(sx - 4, sy, 7, 9, NEUTRAL_LIGHT, sw=4))
    p += _body_el(64, 78, 34, 20, FAM["azul"])
    p += _head_circ(100, 60, 13, FAM["azul"])
    p.append(polygon("100,56 118,60 100,66", FAM["amarelo"][0]))
    p.append(eye(100, 54))
    # chifre nasal GRANDE e curvo
    p.append(_horn_up(106, 58, 9, 20, NEUTRAL_LIGHT))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 47 euoplocephalus
def euoplocephalus():
    o, os_, ol = FAM["laranja"]
    p = []
    # clava na cauda + espinhos na cauda
    p.append(_tail(34, 80, 16, 76, 12, o))
    p.append(circ(18, 76, 9, os_))
    p.append(_spike(24, 74, 7, 9, NEUTRAL_LIGHT, sw=4))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, o))
    # armadura: fileiras de placas
    for px in (40, 54, 68, 82):
        p.append(polygon(f"{px},64 {px+10},64 {px+5},56", NEUTRAL_MID))
    p += _body_el(64, 78, 34, 20, FAM["laranja"])
    for sx in (40, 58, 76):
        p.append(_spike(sx, 90, 8, 9, NEUTRAL_LIGHT, sw=4))
    # cabeça com chifres nas bochechas
    p += _head_circ(100, 68, 11, FAM["laranja"])
    p.append(polygon("100,65 114,68 100,72", FAM["amarelo"][0]))
    p.append(eye(100, 64, r=4))
    p.append(_horn_up(90, 66, 6, 9, NEUTRAL_LIGHT, sw=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 48 sauropelta
def sauropelta():
    g, gs, gl = FAM["verde"]
    p = []
    p.append(_tail(34, 80, 12, 70, 13, g))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, g))
    # fileiras de espinhos nas costas (antes do corpo)
    for px, ph in ((38, 14), (50, 18), (62, 18), (74, 16), (84, 12)):
        p.append(_spike(px, 64, 9, ph, NEUTRAL_LIGHT))
    p += _body_el(64, 78, 34, 20, FAM["verde"])
    # espinhos laterais longos
    for sx in (42, 60, 78):
        p.append(_spike(sx, 90, 7, 12, NEUTRAL_LIGHT, sw=4))
    p += _head_circ(100, 66, 10, FAM["verde"])
    p.append(polygon("100,63 114,66 100,70", FAM["amarelo"][0]))
    p.append(eye(100, 62, r=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 49 nodosaurus
def nodosaurus():
    c, cs, cl = FAM["ciano"]
    p = []
    p.append(_tail(34, 80, 12, 70, 13, c))
    for x in (36, 52, 74, 90):
        p.append(_leg(x, 90, 10, 22, c))
    # espinhos nas costas, SEM clava (difere do anquilossauro)
    for px, ph in ((40, 13), (54, 17), (68, 17), (80, 13)):
        p.append(_spike(px, 64, 9, ph, NEUTRAL_LIGHT))
    p += _body_el(64, 78, 34, 20, FAM["ciano"])
    for sx in (42, 60, 78):
        p.append(_spike(sx, 90, 7, 11, NEUTRAL_LIGHT, sw=4))
    p += _head_circ(100, 66, 10, FAM["ciano"])
    p.append(polygon("100,63 114,66 100,70", FAM["amarelo"][0]))
    p.append(eye(100, 62, r=4))
    p.append(sp())
    return "".join(p)

# ---------------------------------------------------------------- 50 minmi
def minmi():
    r, rs, rl = FAM["rosa"]
    p = []
    p.append(_tail(40, 80, 16, 72, 10, r))
    for x in (44, 58, 76, 88):
        p.append(_leg(x, 92, 8, 20, r))
    # placas pequenas no dorso
    for px in (48, 60, 72, 82):
        p.append(polygon(f"{px},70 {px+8},70 {px+4},63", NEUTRAL_MID))
    p += _body_el(64, 80, 28, 16, FAM["rosa"])
    p += _head_circ(96, 70, 9, FAM["rosa"])
    p.append(polygon("96,67 108,70 96,74", FAM["amarelo"][0]))
    p.append(eye(96, 67, r=4))
    p.append(sp())
    return "".join(p)

DINOS = [
    ("t-rex", t_rex), ("triceratops", triceratops),
    ("stegosaurus", stegosaurus), ("brontosaurus", brontosaurus),
    ("velociraptor", velociraptor), ("pterodactyl", pterodactyl),
    ("ankylosaurus", ankylosaurus), ("brachiosaurus", brachiosaurus),
    ("diplodocus", diplodocus), ("spinosaurus", spinosaurus),
    ("allosaurus", allosaurus), ("iguanodon", iguanodon),
    ("parasaurolophus", parasaurolophus),
    ("pachycephalosaurus", pachycephalosaurus),
    ("dilophosaurus", dilophosaurus), ("gallimimus", gallimimus),
    ("compsognathus", compsognathus), ("archaeopteryx", archaeopteryx),
    ("microraptor", microraptor), ("oviraptor", oviraptor),
    ("protoceratops", protoceratops), ("corythosaurus", corythosaurus),
    ("maiasaura", maiasaura), ("edmontosaurus", edmontosaurus),
    ("camarasaurus", camarasaurus), ("apatosaurus", apatosaurus),
    ("argentinosaurus", argentinosaurus), ("giganotosaurus", giganotosaurus),
    ("carnotaurus", carnotaurus), ("baryonyx", baryonyx),
    ("suchomimus", suchomimus), ("therizinosaurus", therizinosaurus),
    ("deinonychus", deinonychus), ("troodon", troodon),
    ("coelophysis", coelophysis), ("herrerasaurus", herrerasaurus),
    ("eoraptor", eoraptor), ("plateosaurus", plateosaurus),
    ("lesothosaurus", lesothosaurus),
    ("heterodontosaurus", heterodontosaurus),
    ("psittacosaurus", psittacosaurus), ("stegoceras", stegoceras),
    ("styracosaurus", styracosaurus), ("chasmosaurus", chasmosaurus),
    ("pentaceratops", pentaceratops), ("centrosaurus", centrosaurus),
    ("euoplocephalus", euoplocephalus), ("sauropelta", sauropelta),
    ("nodosaurus", nodosaurus), ("minmi", minmi),
]

if __name__ == "__main__":
    ok, skipped = 0, 0
    for name, fn in DINOS:
        if save(name, fn()):
            ok += 1
        else:
            skipped += 1
    print(f"DINOS: {len(DINOS)} ícones | {ok} gravados | {skipped} já existiam")
