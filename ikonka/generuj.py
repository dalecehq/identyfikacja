"""Ikonka Dalece: litera D wycięta z logo, w każdym rozmiarze na pełnych pikselach.

Bierze D z ../logo/dalece-logo-przezroczyste.svg, więc najpierw uruchom logo/generuj.py.
Uruchomienie z tego folderu:  python generuj.py   (potrzebny Pillow: pip install pillow)
"""
import os, re
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "logo", "dalece-logo-przezroczyste.svg")
INK, PAPER = "#0d0c0a", "#ece6d6"

# komórki logo (siatka 10,5 px); litery są z bloków 2x2, więc D to 7x10 pełnych pikseli
cells = set()
for x, y, w in re.findall(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="1"/>', open(LOGO, encoding="utf-8").read()):
    for i in range(int(w)):
        cells.add((int(x) + i, int(y)))
D = {(x // 2, y // 2) for (x, y) in cells if x < 14 and x % 2 == 0 and y % 2 == 0}
DW, DH = 7, 10
assert len(D) > 30, "nie znaleziono litery D w logo"


def layout(size):
    u = max(1, round(size * 0.6 / DH))
    return u, -(-(size - DW * u) // 2), (size - DH * u) // 2  # ceil w poziomie: D jest cięższe z lewej


def png(size, fg, bg):
    u, ox, oy = layout(size)
    img = Image.new("RGBA", (size, size), bg)
    d = ImageDraw.Draw(img)
    for x, y in D:
        d.rectangle([ox + x * u, oy + y * u, ox + (x + 1) * u - 1, oy + (y + 1) * u - 1], fill=fg)
    return img


def svg(fg, bg, name):
    n, ox, oy = 12, 3, 1  # siatka 12x12 (pół piksela marginesu z prawej przez ciężar D)
    path = ""
    for y in range(DH):
        x = 0
        while x < DW:
            if (x, y) in D:
                s = x
                while (x, y) in D:
                    x += 1
                path += f"M{s + ox} {y + oy}h{x - s}v1h-{x - s}z"
            else:
                x += 1
    body = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" role="img" aria-label="Dalece">'
            f'<rect width="{n}" height="{n}" fill="{bg}"/><path d="{path}" fill="{fg}"/></svg>\n')
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(body)


for tag, fg, bg in [("", INK, PAPER), ("-negatyw", PAPER, INK)]:
    svg(fg, bg, f"dalece-ikonka{tag}.svg")
    for s in (16, 32, 48, 180, 192, 512):
        png(s, fg, bg).save(os.path.join(HERE, f"dalece-ikonka{tag}-{s}.png"))
    png(48, fg, bg).save(os.path.join(HERE, f"favicon{tag}.ico"), sizes=[(16, 16), (32, 32), (48, 48)],
                         append_images=[png(16, fg, bg), png(32, fg, bg)])
print("D:", len(D), "pikseli")
