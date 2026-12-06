#!/usr/bin/env python3
"""Check pós-aperto (REVISÃO 2 — Parte 1) dos SVGs-fonte em source/svg/.

Verifica em TODOS os 2436: XML válido, viewBox "0 0 128 128", sem
width/height, só tags permitidas, cores na paleta fechada do kit.py
(emojis-p1), todo <line> com fill="none", ≤8 KB e conteúdo dentro de
2..126 (exceto as exceções de tighten.EXCEPTIONS).

Uso: python3 check_tighten.py
"""
import os
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
sys.path.insert(0, HERE)
import tighten  # noqa: E402
import kit  # noqa: E402

SVG_DIR = os.path.join(HERE, "svg")
PALETTE = {kit.OUTLINE, kit.WHITE, kit.NEUTRAL_LIGHT, kit.NEUTRAL_MID,
           kit.NEUTRAL_DARK} | {c for t in kit.FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}

errs, warns = [], []


def local(tag):
    return tag.split("}")[-1]


def main():
    files = sorted(f for f in os.listdir(SVG_DIR) if f.endswith(".svg"))
    for fn in files:
        key = fn[:-4]
        p = os.path.join(SVG_DIR, fn)
        if os.path.getsize(p) > 8192:
            errs.append(f"{key}: SVG grande ({os.path.getsize(p)} bytes, máx 8192)")
        try:
            root = ET.parse(p).getroot()
        except Exception as ex:
            errs.append(f"{key}: XML inválido: {ex}")
            continue
        if local(root.tag) != "svg":
            errs.append(f"{key}: raiz não é <svg>")
            continue
        if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
            errs.append(f"{key}: viewBox deve ser '0 0 128 128'")
        for dim in ("width", "height"):
            if dim in root.attrib:
                errs.append(f"{key}: atributo {dim} proibido na fonte")
        for el in root.iter():
            t = local(el.tag)
            if t not in OK_TAGS:
                errs.append(f"{key}: tag proibida <{t}>")
            if "transform" in el.attrib:
                errs.append(f"{key}: atributo transform proibido")
            for kind in ("fill", "stroke"):
                c = el.attrib.get(kind)
                if c and c not in ("none", "transparent") and c.upper() not in PALETTE:
                    errs.append(f"{key}: cor fora da paleta ({kind}): {c}")
            if t == "line" and el.attrib.get("fill") != "none":
                errs.append(f"{key}: <line> sem fill=\"none\"")
        if key not in tighten.EXCEPTIONS:
            box = tighten.icon_bbox(root)
            if box is None:
                errs.append(f"{key}: sem geometria")
            elif box[0] < 2 or box[1] < 2 or box[2] > 126 or box[3] > 126:
                errs.append(f"{key}: conteúdo fora de 2..126 "
                            f"(bbox {tuple(round(v, 1) for v in box)})")
    print(f"{len(files)} SVGs | {len(errs)} erro(s) | {len(warns)} aviso(s)")
    for line in errs[:80] + warns[:40]:
        print("ERRO " if line in errs else "AVISO ", line)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
