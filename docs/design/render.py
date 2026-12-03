import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

src = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
ids = ["banner", "como", "ficha", "rodape", "social"]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=2)
    pg.goto(src.as_uri())
    pg.add_style_tag(content="body{background:transparent!important}")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    for i in ids:
        el = pg.locator(f"#{i}")
        # social preview: 1280x640 exato (exigência do GitHub), sem cantos transparentes
        if i == "social":
            pg2 = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=1)
            pg2.goto(src.as_uri()); pg2.evaluate("document.fonts.ready"); pg2.wait_for_timeout(400)
            pg2.locator("#social").screenshot(path=str(out / "social-preview.png"))
            pg2.close()
        else:
            el.screenshot(path=str(out / f"{i}.png"), omit_background=True)
    b.close()
print("ok")
