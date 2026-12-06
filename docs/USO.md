# Usage Guide — Guia de Uso

## Using an icon

Every icon is a standalone SVG (`viewBox="0 0 128 128"`, transparent background) and a 128×128 transparent PNG. Pick a style folder and use the file with the icon's name:

```html
<img src="styles/lineal-color/svg/status/star.svg" width="24" height="24" alt="Star">
<img src="styles/neon/png/status/star.png" width="24" height="24" alt="Star">
```

### Which style should I use?

- **Light background:** `lineal-color`, `flat-black`, `outline-black`, `flat-color`, `pastel`, `duotone`, `gradient`.
- **Dark background:** `flat-white`, `outline-white`, `neon` (also `lineal-color` and `gradient` work, since their colors are vivid).
- **Single-color contexts (print, stamps, favicons):** `flat-black` / `flat-white` / `outline-black` / `outline-white`.
- **Soft interfaces:** `pastel`, `duotone`.

## Finding an icon

- `icons.json` lists every icon with its name, category and source path.
- `catalogo.json` groups icons by category (interface, people, communication, documents, commerce, time, security, status).
- `docs/CATALOGO.md` is the human-readable catalog.

```python
import json
icons = json.load(open("icons.json"))["icons"]
print([i["name"] for i in icons if i["category"] == "commerce"][:5])
```

## Building styles from source

Source icons live in `source/svg/<category>/` (Lineal Color, one folder per category). The engine derives the other styles:

```bash
# Test the engine (5 icons x 10 styles)
python3 styles/engine.py --test

# Full build: all 10 styles, all seed icons
python3 styles/engine.py

# Only some styles or icons
python3 styles/engine.py --styles neon pastel --icons star lock hammer
```

Requirements: Python 3.10+, `shapely`, `cairosvg` (for PNG rendering).

## Validating

```bash
python3 styles/valida10.py <style> <folder> [--sem-png] [--test]
# example:
python3 styles/valida10.py neon styles/neon
python3 styles/valida10.py gradient styles/gradient --test
```

`--test` validates only the icons present in the folder (no "SVG missing" errors). A clean run reports `0 erro(s) | 0 aviso(s)`.

---

## Guia de uso (PT-BR)

Cada ícone é um SVG autônomo (`viewBox="0 0 128 128"`, fundo transparente) e um PNG 128×128 transparente. Escolha a pasta do estilo e use o arquivo com o nome do ícone.

Para gerar todos os estilos a partir da fonte, rode `python3 styles/engine.py`. Para validar um estilo, rode `python3 styles/valida10.py <estilo> <pasta>`.
