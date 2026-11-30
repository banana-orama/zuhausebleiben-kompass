from playwright.sync_api import sync_playwright
import pathlib

PAGE = pathlib.Path("dist/wohnberatung-anlaufstellen.html").resolve()
PAGE2 = pathlib.Path("dist/hilfsmittel-pflegekasse-uebernahme.html").resolve()
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    for name, path in [("wohnberatung", PAGE), ("hilfsmittel(ref)", PAGE2)]:
        pg.goto(path.as_uri())
        pg.wait_for_load_state("load")
        pg.wait_for_timeout(300)
        r = pg.evaluate("""() => {
          const img = document.querySelector('.editorial-figure img');
          const rect = img.getBoundingClientRect();
          const cs = getComputedStyle(img);
          return {w: round1(rect.width), h: round1(rect.height),
                  maxH: cs.maxHeight, natW: img.naturalWidth, natH: img.naturalHeight};
        }""".replace("round1(", "Math.round("))
        print(name, r)
    b.close()
