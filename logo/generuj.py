"""Logo Dalece: wierne SVG z grafiki źródłowej (zrodlo/gemini-wariant-1.png).

Grafika ma równą siatkę 10,5 px (litery z bloków 21 px, rozpad z pikseli 10,5 px).
Skrypt odczytuje każde pole siatki i zapisuje logo jako prostokąty SVG oraz PNG.
Uruchomienie z tego folderu:  python generuj.py   (potrzebny Pillow: pip install pillow)
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
src, out = os.path.join(HERE, "zrodlo", "gemini-wariant-1.png"), HERE
INK, PAPER = "#0d0c0a", "#ece6d6"
im = Image.open(src).convert("L"); px = im.load(); W, H = im.size
U, OX, OY = 10.5, 168, 273
cols, rows = 98, 20
cells = set()
for j in range(rows):
    for i in range(cols):
        x0, y0 = OX + i * U, OY + j * U
        n = k = 0
        for yy in range(int(y0 + 2), int(y0 + U - 2)):
            for xx in range(int(x0 + 2), int(x0 + U - 2)):
                if 0 <= xx < W and 0 <= yy < H:
                    n += 1; k += px[xx, yy] < 110
        if n and k / n > 0.5:
            cells.add((i, j))
maxx = max(c[0] for c in cells) + 1
# kontrola: odtworzenie i różnica z oryginałem
rec = Image.new("L", (W, H), 255); d = ImageDraw.Draw(rec)
for i, j in cells:
    d.rectangle([round(OX + i * U), round(OY + j * U), round(OX + (i + 1) * U) - 1, round(OY + (j + 1) * U) - 1], fill=0)
r = rec.load(); diff = sum((px[x, y] < 110) != (r[x, y] < 110) for x in range(W) for y in range(H))
print("komórek", len(cells), "szerokość", maxx, "różnych pikseli", diff, f"({diff / (W * H) * 100:.3f}%)")

def runs():
    for y in range(rows):
        x = 0
        while x < maxx:
            if (x, y) in cells:
                s = x
                while (x, y) in cells: x += 1
                yield s, y, x - s
            else:
                x += 1

def svg(fg, bg, pad, name):
    rects = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="1"/>' for x, y, w in runs())
    vw, vh = maxx + 2 * pad, rows + 2 * pad
    bgr = f'<rect x="{-pad}" y="{-pad}" width="{vw}" height="{vh}" fill="{bg}"/>' if bg else ""
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {vw} {vh}" shape-rendering="crispEdges" role="img" aria-label="Dalece">{bgr}<g fill="{fg}">{rects}</g></svg>\n')

def png(fg, bg, unit, pad, name):
    img = Image.new("RGBA", ((maxx + 2 * pad) * unit, (rows + 2 * pad) * unit), bg or (0, 0, 0, 0)); dd = ImageDraw.Draw(img)
    for x, y in cells:
        dd.rectangle([(x + pad) * unit, (y + pad) * unit, (x + pad + 1) * unit - 1, (y + pad + 1) * unit - 1], fill=fg)
    img.save(os.path.join(out, name))

svg(INK, PAPER, 8, "dalece-logo.svg")
svg(INK, None, 0, "dalece-logo-przezroczyste.svg")
svg(PAPER, INK, 8, "dalece-logo-negatyw.svg")
svg(PAPER, None, 0, "dalece-logo-jasne-przezroczyste.svg")
png(INK, PAPER, 12, 8, "dalece-logo.png")
png(INK, None, 12, 0, "dalece-logo-przezroczyste.png")
png(PAPER, INK, 12, 8, "dalece-logo-negatyw.png")
png(PAPER, None, 12, 0, "dalece-logo-jasne-przezroczyste.png")
