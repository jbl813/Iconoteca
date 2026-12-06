#!/usr/bin/env python3
"""REVISÃO 2 — Parte 1: aperto dos ícones-fonte da Iconoteca.

Reescala NUMERICAMENTE (sem atributo transform) todas as coordenadas de cada
SVG em source/svg/ para que a bounding box real do desenho — incluindo metade
da largura do traço — vire ~6..122, centrada em (64,64), com escala uniforme
e teto de 1.6x.

  fator = min(116 / largura_bbox, 116 / altura_bbox, 1.6)
  x' = (x - cx) * fator + 64 ;  y' = (y - cy) * fator + 64

Também escala: stroke-width, r de circle, rx/ry de ellipse e rect, raios dos
arcos A e stroke-dasharray (comprimentos em unidades de usuário).

Exceções (não apertar): divider-left, divider-middle, divider-right
(réguas finas de largura total) e eclipse (halo que depende da margem).

Uso:
  python3 tighten.py [--dry-run] [--only NOME,NOME2]
  --dry-run: só calcula e mostra as bboxes/fatores, sem escrever nada.
"""
import math
import os
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(HERE, "svg")
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)

TARGET_MIN, TARGET_MAX = 6.0, 122.0   # bbox alvo ~6..122 (margem ~3 px + traço)
TARGET_SPAN = TARGET_MAX - TARGET_MIN  # 116
TARGET_C = 64.0
MAX_FACTOR = 1.6

EXCEPTIONS = {
    "divider-left": "régua fina de largura total (0..128): o desenho É a margem; apertar destruiria a régua",
    "divider-middle": "régua fina de largura total (0..128): o desenho É a margem; apertar destruiria a régua",
    "divider-right": "régua fina de largura total (0..128): o desenho É a margem; apertar destruiria a régua",
    "eclipse": "halo de raios que chega a 4..124 por desenho: o eclipse depende da margem/halo quase na borda; reescalar encolheria o halo e mudaria o conceito",
    "milky-way": "faixa diagonal full-bleed (traço 38) de canto a canto, cortada pelo viewport (0..128): o desenho É a faixa atravessando o quadro; apertar soltaria as pontas das bordas",
}

SHAPES = {"path", "circle", "ellipse", "rect", "line", "polyline", "polygon"}


def local(tag):
    return tag.split("}")[-1]


def fmt(v):
    """Número curto: 2 casas decimais, sem zeros à toa, sem '-0'."""
    s = f"{v:.2f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s


def fnum(el, name, default=0.0):
    try:
        return float(el.attrib.get(name, default))
    except ValueError:
        return default


def half_stroke(el):
    sw = el.attrib.get("stroke-width")
    if sw is None:
        return 0.0
    try:
        return float(sw) / 2.0
    except ValueError:
        return 0.0


# ---------------------------------------------------------------- path parsing
_NUM = r"[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?"
_TOKEN_RE = re.compile(r"[AaCcHhLlMmQqSsTtVvZz]|" + _NUM)


def tokenize_path(d):
    return _TOKEN_RE.findall(d or "")


def arc_bbox_points(x0, y0, rx, ry, phi_deg, large, sweep, x1, y1):
    """Pontos extremos do arco elíptico (parametrização do SVG 1.1, F.6.5).

    Retorna a lista de pontos (x, y) que delimitam o arco: início, fim e os
    extremos dos eixos da elipse que caem dentro do arco varrido.
    """
    if rx == 0 or ry == 0:
        return [(x0, y0), (x1, y1)]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(phi_deg % 360.0)
    cos_p, sin_p = math.cos(phi), math.sin(phi)
    dx, dy = (x0 - x1) / 2.0, (y0 - y1) / 2.0
    x1p = cos_p * dx + sin_p * dy
    y1p = -sin_p * dx + cos_p * dy
    lam = (x1p * x1p) / (rx * rx) + (y1p * y1p) / (ry * ry)
    if lam > 1.0:
        s = math.sqrt(lam)
        rx, ry = rx * s, ry * s
    num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p
    den = rx * rx * y1p * y1p + ry * ry * x1p * x1p
    co = math.sqrt(max(0.0, num / den)) if den else 0.0
    if large == sweep:
        co = -co
    cxp = co * rx * y1p / ry
    cyp = -co * ry * x1p / rx
    cx = cos_p * cxp - sin_p * cyp + (x0 + x1) / 2.0
    cy = sin_p * cxp + cos_p * cyp + (y0 + y1) / 2.0

    def angle(ux, uy, vx, vy):
        dot = ux * vx + uy * vy
        det = ux * vy - uy * vx
        return math.atan2(det, dot)

    ux, uy = (x1p - cxp) / rx, (y1p - cyp) / ry
    vx, vy = (-x1p - cxp) / rx, (-y1p - cyp) / ry
    t1 = angle(1.0, 0.0, ux, uy)
    dt = angle(ux, uy, vx, vy)
    if not sweep and dt > 0:
        dt -= 2 * math.pi
    elif sweep and dt < 0:
        dt += 2 * math.pi
    pts = [(x0, y0), (x1, y1)]
    for ang in (0.0, math.pi / 2, math.pi, 3 * math.pi / 2):
        if dt >= 0:
            rel = (ang - t1) % (2 * math.pi)
            inside = rel <= dt + 1e-9
        else:
            rel = (t1 - ang) % (2 * math.pi)
            inside = rel <= -dt + 1e-9
        if inside:
            ex = cx + rx * math.cos(ang) * cos_p - ry * math.sin(ang) * sin_p
            ey = cy + rx * math.cos(ang) * sin_p + ry * math.sin(ang) * cos_p
            pts.append((ex, ey))
    return pts


def _quad_extrema(p0, p1, p2):
    """Pontos extremos de uma quadrática de Bézier (inclui extremos)."""
    pts = [p0, p2]
    for axis in (0, 1):
        d = p0[axis] - 2 * p1[axis] + p2[axis]
        if d != 0:
            t = (p0[axis] - p1[axis]) / d
            if 0.0 < t < 1.0:
                u = 1 - t
                pts.append((u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
                            u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]))
    return pts


def _cubic_extrema(p0, p1, p2, p3):
    """Pontos extremos de uma cúbica de Bézier (inclui extremos)."""
    pts = [p0, p3]
    for axis in (0, 1):
        a = -p0[axis] + 3 * p1[axis] - 3 * p2[axis] + p3[axis]
        b = 2 * (p0[axis] - 2 * p1[axis] + p2[axis])
        c = -p0[axis] + p1[axis]
        roots = []
        if abs(a) < 1e-12:
            if abs(b) > 1e-12:
                roots.append(-c / b)
        else:
            disc = b * b - 4 * a * c
            if disc >= 0:
                sq = math.sqrt(disc)
                roots += [(-b + sq) / (2 * a), (-b - sq) / (2 * a)]
        for t in roots:
            if 0.0 < t < 1.0:
                u = 1 - t
                pts.append((
                    u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return pts


def path_points(d):
    """Todos os pontos que delimitam um path (extremos exatos das curvas).

    Curvas C/S/Q/T entram pelos extremos geométricos exatos (raízes da
    derivada); S/T refletem o ponto de controle anterior, como no SVG.
    Arcos entram pela bbox geométrica real (centro + raios + extremos).
    """
    toks = tokenize_path(d)
    pts = []
    i, n = 0, len(toks)
    cx = cy = 0.0
    sx = sy = 0.0  # início do subpath (para Z)
    cmd = None
    prev_c2 = None  # 2º controle da última C/S (p/ refletir no S)
    prev_q = None   # controle da última Q/T (p/ refletir no T)
    while i < n:
        t = toks[i]
        if t.isalpha():
            cmd = t
            i += 1
            if cmd in "Zz":
                cx, cy = sx, sy
                prev_c2 = prev_q = None
                continue
        elif cmd is None:
            i += 1
            continue
        is_rel = cmd.islower()
        c = cmd.upper()

        def num():
            nonlocal i
            v = float(toks[i])
            i += 1
            return v

        def rel_xy(x, y):
            return (cx + x, cy + y) if is_rel else (x, y)

        if c == "M":
            x, y = rel_xy(num(), num())
            cx, cy = sx, sy = x, y
            pts.append((x, y))
            prev_c2 = prev_q = None
            cmd = "l" if is_rel else "L"  # pares seguintes são L implícito
        elif c == "L":
            x, y = rel_xy(num(), num())
            cx, cy = x, y
            pts.append((x, y))
            prev_c2 = prev_q = None
        elif c == "H":
            x = num()
            cx = cx + x if is_rel else x
            pts.append((cx, cy))
            prev_c2 = prev_q = None
        elif c == "V":
            y = num()
            cy = cy + y if is_rel else y
            pts.append((cx, cy))
            prev_c2 = prev_q = None
        elif c == "C":
            x1, y1 = rel_xy(num(), num())
            x2, y2 = rel_xy(num(), num())
            x, y = rel_xy(num(), num())
            pts += _cubic_extrema((cx, cy), (x1, y1), (x2, y2), (x, y))
            prev_c2 = (x2, y2)
            prev_q = None
            cx, cy = x, y
        elif c == "S":
            x2, y2 = rel_xy(num(), num())
            x, y = rel_xy(num(), num())
            x1, y1 = (2 * cx - prev_c2[0], 2 * cy - prev_c2[1]) if prev_c2 else (cx, cy)
            pts += _cubic_extrema((cx, cy), (x1, y1), (x2, y2), (x, y))
            prev_c2 = (x2, y2)
            prev_q = None
            cx, cy = x, y
        elif c == "Q":
            x1, y1 = rel_xy(num(), num())
            x, y = rel_xy(num(), num())
            pts += _quad_extrema((cx, cy), (x1, y1), (x, y))
            prev_q = (x1, y1)
            prev_c2 = None
            cx, cy = x, y
        elif c == "T":
            x, y = rel_xy(num(), num())
            x1, y1 = (2 * cx - prev_q[0], 2 * cy - prev_q[1]) if prev_q else (cx, cy)
            pts += _quad_extrema((cx, cy), (x1, y1), (x, y))
            prev_q = (x1, y1)
            prev_c2 = None
            cx, cy = x, y
        elif c == "A":
            rx, ry, rot, large, sweep, x, y = (num() for _ in range(7))
            ex, ey = (cx + x, cy + y) if is_rel else (x, y)
            pts += arc_bbox_points(cx, cy, rx, ry, rot, int(large), int(sweep), ex, ey)
            prev_c2 = prev_q = None
            cx, cy = ex, ey
        else:  # comando desconhecido: consome o token para não travar
            i += 1
    return pts


def parse_points_attr(s):
    out = []
    nums = [float(v) for v in re.findall(_NUM, s or "")]
    for k in range(0, len(nums) - 1, 2):
        out.append((nums[k], nums[k + 1]))
    return out


# ---------------------------------------------------------------- bbox
def element_bbox(el):
    """BBox (x0, y0, x1, y1) de um elemento, incluindo meia-largura do traço."""
    t = local(el.tag)
    hs = half_stroke(el)
    pts = []
    if t == "path":
        pts = path_points(el.attrib.get("d", ""))
    elif t == "circle":
        cx, cy, r = fnum(el, "cx"), fnum(el, "cy"), fnum(el, "r")
        return (cx - r - hs, cy - r - hs, cx + r + hs, cy + r + hs)
    elif t == "ellipse":
        cx, cy = fnum(el, "cx"), fnum(el, "cy")
        rx, ry = fnum(el, "rx"), fnum(el, "ry")
        return (cx - rx - hs, cy - ry - hs, cx + rx + hs, cy + ry + hs)
    elif t == "rect":
        x, y = fnum(el, "x"), fnum(el, "y")
        w, h = fnum(el, "width"), fnum(el, "height")
        return (x - hs, y - hs, x + w + hs, y + h + hs)
    elif t == "line":
        pts = [(fnum(el, "x1"), fnum(el, "y1")), (fnum(el, "x2"), fnum(el, "y2"))]
    elif t in ("polyline", "polygon"):
        pts = parse_points_attr(el.attrib.get("points", ""))
    else:
        return None
    if not pts:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (min(xs) - hs, min(ys) - hs, max(xs) + hs, max(ys) + hs)


def icon_bbox(root):
    box = None
    for el in root.iter():
        b = element_bbox(el)
        if b is None:
            continue
        box = b if box is None else (
            min(box[0], b[0]), min(box[1], b[1]),
            max(box[2], b[2]), max(box[3], b[3]))
    # NÃO cortar no viewport: a bbox é a REAL de tudo que é desenhado, mesmo
    # a parte que hoje fica cortada pela borda do viewBox (ex.: o arco do
    # topo da nuvem de fog passa de y=0; a ponta da cauda de chasmosaurus
    # passa de x=128). O aperto traz essa geometria para dentro de 6..122,
    # então ela passa a aparecer inteira — é o comportamento que a validação
    # 2..126 exige. (Cortar aqui deixava 5 ícones — fog, rain-cloud,
    # thunderstorm, joystick, puffin — com conteúdo visível colado na borda
    # 0/128 mesmo depois do aperto.)
    return box


# ---------------------------------------------------------------- transform
def make_mapper(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    f = min(TARGET_SPAN / w, TARGET_SPAN / h, MAX_FACTOR)
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    tx = TARGET_C - f * cx
    ty = TARGET_C - f * cy
    return f, (lambda v: v * f + tx), (lambda v: v * f + ty)


def scale_path(d, fx, fy, f):
    """Reescreve o path com as coordenadas transformadas.

    Comandos absolutos: ponto transformado (x*f+tx). Relativos: delta * f.
    Raios de arco: * f. Flags de arco não mudam. Z não muda.
    """
    toks = tokenize_path(d)
    out = []
    i, n = 0, len(toks)
    cmd = None
    while i < n:
        t = toks[i]
        if t.isalpha():
            cmd = t
            out.append(cmd)
            i += 1
            if cmd in "Zz":
                continue
        elif cmd is None:
            i += 1
            continue
        is_rel = cmd.islower()
        c = cmd.upper()

        def num():
            nonlocal i
            v = float(toks[i])
            i += 1
            return v

        def xy():
            x, y = num(), num()
            if is_rel:
                return fmt(x * f), fmt(y * f)
            return fmt(fx(x)), fmt(fy(y))

        if c == "M":
            out += xy()
            cmd = "l" if is_rel else "L"
        elif c in ("L", "T"):
            out += xy()
        elif c == "H":
            x = num()
            out.append(fmt(x * f if is_rel else fx(x)))
        elif c == "V":
            y = num()
            out.append(fmt(y * f if is_rel else fy(y)))
        elif c == "C":
            out += xy() + xy() + xy()
        elif c == "S":
            out += xy() + xy()
        elif c == "Q":
            out += xy() + xy()
        elif c == "A":
            rx, ry, rot = num(), num(), num()
            large, sweep = toks[i], toks[i + 1]
            i += 2
            out += [fmt(rx * f), fmt(ry * f), fmt(rot), large, sweep]
            out += xy()
        else:
            i += 1
    return " ".join(out)


def transform_element(el, fx, fy, f):
    t = local(el.tag)
    if t == "path":
        el.attrib["d"] = scale_path(el.attrib.get("d", ""), fx, fy, f)
    elif t == "circle":
        el.attrib["cx"] = fmt(fx(fnum(el, "cx")))
        el.attrib["cy"] = fmt(fy(fnum(el, "cy")))
        el.attrib["r"] = fmt(fnum(el, "r") * f)
    elif t == "ellipse":
        el.attrib["cx"] = fmt(fx(fnum(el, "cx")))
        el.attrib["cy"] = fmt(fy(fnum(el, "cy")))
        el.attrib["rx"] = fmt(fnum(el, "rx") * f)
        el.attrib["ry"] = fmt(fnum(el, "ry") * f)
    elif t == "rect":
        el.attrib["x"] = fmt(fx(fnum(el, "x")))
        el.attrib["y"] = fmt(fy(fnum(el, "y")))
        el.attrib["width"] = fmt(fnum(el, "width") * f)
        el.attrib["height"] = fmt(fnum(el, "height") * f)
        if "rx" in el.attrib:
            el.attrib["rx"] = fmt(fnum(el, "rx") * f)
        if "ry" in el.attrib:
            el.attrib["ry"] = fmt(fnum(el, "ry") * f)
    elif t == "line":
        el.attrib["x1"] = fmt(fx(fnum(el, "x1")))
        el.attrib["y1"] = fmt(fy(fnum(el, "y1")))
        el.attrib["x2"] = fmt(fx(fnum(el, "x2")))
        el.attrib["y2"] = fmt(fy(fnum(el, "y2")))
    elif t in ("polyline", "polygon"):
        pts = parse_points_attr(el.attrib.get("points", ""))
        el.attrib["points"] = " ".join(f"{fmt(fx(x))},{fmt(fy(y))}" for x, y in pts)
    if "stroke-width" in el.attrib:
        try:
            el.attrib["stroke-width"] = fmt(float(el.attrib["stroke-width"]) * f)
        except ValueError:
            pass
    if "stroke-dasharray" in el.attrib:
        vals = [float(v) for v in re.findall(_NUM, el.attrib["stroke-dasharray"])]
        el.attrib["stroke-dasharray"] = " ".join(fmt(v * f) for v in vals)


def check_transforms(root, key):
    """Não há transforms nos fontes; se algum aparecer, reportar."""
    bad = []
    for el in root.iter():
        if "transform" in el.attrib:
            bad.append((key, local(el.tag), el.attrib["transform"]))
    return bad


# ---------------------------------------------------------------- main
def main():
    dry = "--dry-run" in sys.argv
    only = None
    for a in sys.argv[1:]:
        if a.startswith("--only="):
            only = set(a.split("=", 1)[1].split(","))
    files = sorted(f for f in os.listdir(SVG_DIR) if f.endswith(".svg"))
    if only:
        files = [f for f in files if f[:-4] in only]
    stats, problems, transform_hits = [], [], []
    for fn in files:
        key = fn[:-4]
        path = os.path.join(SVG_DIR, fn)
        try:
            root = ET.parse(path).getroot()
        except Exception as ex:
            problems.append((key, f"XML inválido: {ex}"))
            continue
        transform_hits += check_transforms(root, key)
        box = icon_bbox(root)
        if box is None:
            problems.append((key, "sem geometria (bbox vazia)"))
            continue
        x0, y0, x1, y1 = box
        f, fx, fy = make_mapper(box)
        stats.append((key, box, f))
        if dry or key in EXCEPTIONS:
            continue
        for el in root.iter():
            if local(el.tag) in SHAPES:
                transform_element(el, fx, fy, f)
        ET.ElementTree(root).write(path, encoding="unicode", xml_declaration=False)
    if dry:
        print(f"{len(stats)} ícones analisados (dry-run)")
        xs = [s[2] for s in stats]
        print(f"fator: média {sum(xs)/len(xs):.3f} | máx {max(xs):.3f} | "
              f"mín {min(xs):.3f} | =1.6 (teto): {sum(1 for v in xs if v >= 1.599)}")
        print(f"fator <1 (encolhe): {sum(1 for v in xs if v < 0.999)} | "
              f"fator ~1 (0.999-1.001): {sum(1 for v in xs if 0.999 <= v <= 1.001)}")
        # ícones que já tocam a borda (candidatos a exceção por margem)
        edge = [(k, b) for k, b, _ in stats
                if b[0] <= 2 or b[1] <= 2 or b[2] >= 126 or b[3] >= 126]
        print(f"\nícones com bbox tocando <=2 ou >=126: {len(edge)}")
        for k, b in edge:
            print(f"  {k}: {b[0]:.1f},{b[1]:.1f}..{b[2]:.1f},{b[3]:.1f}")
        # menores bboxes (mais 'soltos')
        small = sorted(stats, key=lambda s: (s[1][2]-s[1][0]) * (s[1][3]-s[1][1]))[:10]
        print("\n10 menores bboxes (área):")
        for k, b, f in small:
            print(f"  {k}: {b[0]:.1f},{b[1]:.1f}..{b[2]:.1f},{b[3]:.1f} fator {f:.3f}")
    else:
        xs = [s[2] for s in stats if s[0] not in EXCEPTIONS]
        exc = [s for s in stats if s[0] in EXCEPTIONS]
        print(f"apertados: {len(xs)} | exceções: {len(exc)} | problemas: {len(problems)}")
        if xs:
            print(f"fator: média {sum(xs)/len(xs):.3f} | máx {max(xs):.3f} | "
                  f"mín {min(xs):.3f}")
        for k in sorted(EXCEPTIONS):
            print(f"  exceção: {k}")
    for p in problems:
        print("PROBLEMA:", p)
    for t in transform_hits:
        print("TRANSFORM ENCONTRADO:", t)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
