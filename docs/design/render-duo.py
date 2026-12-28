"""Gera as artes da dupla UTON.IA + Harv.IA.

Uso (dentro de docs/design): python3 render-duo.py ../img
Precisa das fontes em docs/fonts/ (veja LEIA-ME.md) e do Playwright.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

src = Path(__file__).resolve().parent / "art-duo.html"
out = Path(sys.argv[1]).resolve()
out.mkdir(parents=True, exist_ok=True)

# id do elemento -> escala (a prévia social precisa ter 1280x640 exatos)
ARTES = {"banner-uton": 2, "banner-harv": 2, "como-funciona-harv": 2, "ficha-harv": 2, "rodape-duo": 2, "social-duo": 1}

with sync_playwright() as p:
    b = p.chromium.launch()
    for nome, escala in ARTES.items():
        pg = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=escala)
        pg.goto(src.as_uri())
        pg.add_style_tag(content="body{background:transparent!important}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        pg.locator(f"#{nome}").screenshot(path=str(out / f"{nome}.png"), omit_background=True)
        pg.close()
    b.close()
print("ok")
