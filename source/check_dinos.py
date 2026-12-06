#!/usr/bin/env python3
"""Validador próprio — lote DINOSSAUROS E EXTINTOS (50 ícones).
Confere: XML válido, viewBox, sem width/height, tags permitidas,
atributos proibidos, cores na paleta fechada, fill="none" em <line>,
tamanho ≤ 8 KB, sem texto visível. Uso: python3 check_dinos.py"""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.expanduser("~/workspace/emojis-p1"))
from kit import FAM

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["t-rex", "triceratops", "stegosaurus", "brontosaurus",
         "velociraptor", "pterodactyl", "ankylosaurus", "brachiosaurus",
         "diplodocus", "spinosaurus", "allosaurus", "iguanodon",
         "parasaurolophus", "pachycephalosaurus", "dilophosaurus",
         "gallimimus", "compsognathus", "archaeopteryx", "microraptor",
         "oviraptor", "protoceratops", "corythosaurus", "maiasaura",
         "edmontosaurus", "camarasaurus", "apatosaurus", "argentinosaurus",
         "giganotosaurus", "carnotaurus", "baryonyx", "suchomimus",
         "therizinosaurus", "deinonychus", "troodon", "coelophysis",
         "herrerasaurus", "eoraptor", "plateosaurus", "lesothosaurus",
         "heterodontosaurus", "psittacosaurus", "stegoceras",
         "styracosaurus", "chasmosaurus", "pentaceratops", "centrosaurus",
         "euoplocephalus", "sauropelta", "nodosaurus", "minmi"]
P1 = {"#1B2433", "#FFFFFF", "#F2F5FA", "#C9D2E3", "#8A97B1"} | {
    c for t in FAM.values() for c in t}
OK_TAGS = {"svg", "g", "path", "circle", "ellipse", "rect", "line",
           "polyline", "polygon", "title", "desc"}
BAD_ATTRS = {"filter", "mask", "clip-path", "opacity", "fill-opacity",
             "stroke-opacity"}

def tag(e):
    return e.tag.split("}")[-1]

errs = []
for name in NAMES:
    p = os.path.join(BASE, "svg", name + ".svg")
    if not os.path.exists(p):
        errs.append(f"ERRO {name}: SVG faltando")
        continue
    if os.path.getsize(p) > 8192:
        errs.append(f"ERRO {name}: SVG grande ({os.path.getsize(p)} bytes)")
    try:
        root = ET.parse(p).getroot()
    except Exception as ex:
        errs.append(f"ERRO {name}: XML inválido: {ex}")
        continue
    if tag(root) != "svg":
        errs.append(f"ERRO {name}: raiz não é <svg>")
    if root.attrib.get("viewBox", "").split() != ["0", "0", "128", "128"]:
        errs.append(f"ERRO {name}: viewBox deve ser '0 0 128 128'")
    for dim in ("width", "height"):
        if dim in root.attrib:
            errs.append(f"ERRO {name}: {dim} não deve existir")
    for el in root.iter():
        t = tag(el)
        if t not in OK_TAGS:
            errs.append(f"ERRO {name}: tag proibida <{t}>")
        for a in el.attrib:
            if "href" in a or a in BAD_ATTRS or a == "style":
                errs.append(f"ERRO {name}: atributo proibido {a}")
        if t == "line" and el.attrib.get("fill") != "none":
            errs.append(f"ERRO {name}: <line> sem fill='none'")
        for kind in ("fill", "stroke"):
            c = el.attrib.get(kind)
            if c in (None, "none", "transparent"):
                continue
            if not re.fullmatch(r"#[0-9A-F]{6}", c.strip().upper()):
                errs.append(f"ERRO {name}: cor inválida em {kind}: {c}")
            elif c.strip().upper() not in P1:
                errs.append(f"ERRO {name}: cor fora da paleta ({kind}): {c}")
        if t == "title" and el.text != name:
            errs.append(f"ERRO {name}: <title> deve ser o nome do ícone")

print(f"DINOS: {len(NAMES)} ícones | {len(errs)} erro(s)")
for line in errs:
    print(line)
sys.exit(1 if errs else 0)
