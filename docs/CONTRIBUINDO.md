# Contributing — Como contribuir

## Adding a new icon

1. Draw it **once**, in Lineal Color, as a standalone SVG (`viewBox="0 0 128 128"`):
   - Dark outline `#1B2433`, stroke-width 6, round caps and joins.
   - Flat colors from the closed palette (see `styles/engine.py`: `FAMS_P1`).
   - Light/shadow layers in the same family's tones, 1–3 small details, 1 accent (4-point spark).
   - No text, numbers or letters (only symbols such as `#`, `@`, `!`, `+`, `%` drawn as shapes).
   - Main object 100–112 px, inside x/y 8–120, optically centered at (64, 64). Since revision 2 the sources are tightened to the maximum: real content bbox ~6..122 (see `source/TIGHTEN.md`).
2. Save it in `source/svg/<category>/` with a generic English kebab-case name (e.g. `shopping-cart.svg` in `commerce/`).
3. Add it to `icons.json` and `catalogo.json` (name, category).
4. Run the engine and the validator — both must pass with 0 errors:
   ```bash
   python3 styles/engine.py --icons <your-icon>
   python3 styles/valida10.py lineal-color styles/lineal-color --test
   ```
5. Open a pull request describing the icon and where it is used.

## Drawing rules (summary)

- Original work only. Do not copy, trace or reproduce icons from other libraries, and do not reproduce brand logos.
- One concept per icon; the same icon keeps the same meaning in all 10 styles.
- Keep the icon readable at 24 px: thick shapes, minimum detail 6 units, minimum spacing 6 units between lines.

## PT-BR

Desenhe o ícone uma vez, em Lineal Color, salve em `source/svg/<categoria>/` com nome genérico em inglês (`kebab-case`), rode o motor e o validador (0 erros) e abra um PR.
