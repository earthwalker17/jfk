"""Recreate the English plan and figure panels after rendering Top.png."""

import importlib.util
from pathlib import Path
from functools import partial

spec = importlib.util.spec_from_file_location(
    "plates_film", Path(__file__).with_name("film.py")
)
film = importlib.util.module_from_spec(spec)
spec.loader.exec_module(film)
gold, cream, ink, txt, line, render, base, target = (
    getattr(film, name)
    for name in ("gold", "cream", "ink", "txt", "line", "render", "base", "target")
)
from PIL import Image, ImageDraw

im = Image.open(target / "Top.png").convert("RGB")
d = ImageDraw.Draw(im)
film.d = d
txt = partial(film.txt, size=im.size)
scale = 2000 / 244
pts = [
    (41, 70),
    (101, 65),
    (101, 12),
    (102, -20),
    (100, -74),
    (-79, -39),
    (-29, 12),
    (-14.6, 14.9),
    (-0.3, -0.6),
    (25, 21),
    (6, -39),
    (7, -84),
]
for j, (x, y) in enumerate(pts):
    u = 1000 + (x - 10) * scale
    v = 1000 - (y + 20) * scale
    c = gold if j in [0, 8] else cream
    d.ellipse((u - 34, v - 34, u + 34, v + 34), fill=ink, outline=c, width=4)
    txt(u, v + 1, "%02d" % (j + 1), 37, c, 2, "mm")


def badge(x, y, s):
    d.rounded_rectangle((x - 108, y - 32, x + 108, y + 32), 7, fill=ink)
    txt(x, y - 2, s, 30, cream, 1, "mm")


badge(1474, 812, "Houston St.")
d.rounded_rectangle((60, 60, 248, 331), 16, fill=ink)
txt(163, 115, "N", 42, cream, 2, "mm")
d.polygon([(173, 163), (194, 290), (143, 256), (95, 267)], fill=gold)
d.rounded_rectangle((60, 1811, 383, 1940), 16, fill=ink)
txt(220, 1851, "20 m", 31, cream, 1, "mm")
for dx in [0, 10 * scale, 20 * scale]:
    line(138 + dx, 1880, 138 + dx, 1911, cream, 6)
line(138, 1898, 138 + 20 * scale, 1898, cream, 6)
im.save(target / "keymap.png")

f = render(1, 7, base(1))
f.crop((555, 14, 1846, 803)).save(target / "facade.png")
f = render(3, 10.95, base(3))
f.crop((485, 46, 1918, 1024)).save(target / "model.png")

# Full-resolution map with the numbered landmark key included.
poster = Image.new("RGB", (2690, 2000), ink)
poster.paste(im, (0, 0))
film.d = ImageDraw.Draw(poster)
pt = partial(film.txt, size=poster.size)
pt(2055, 94, "DALLAS   /   22 NOV 1963", 31, gold, 2)
pt(2052, 211, "Dealey Plaza", 78, cream, 1)
pt(2055, 310, "Orientation and landmarks", 39, film.shade)
line(2055, 381, 2634, 381, film.shade)
names = [
    "Book Depository", "Dal-Tex Building", "Records Building", "Criminal Courts",
    "Old Red Courthouse", "Triple Underpass", "Grassy knoll and fence",
    "Camera pedestal", "Presidential limousine", "Elm Street",
    "Main Street", "Commerce Street",
]
for n, name in enumerate(names, 1):
    y = 464 + 102 * (n - 1)
    pt(2055, y, f"{n:02d}", 39, gold if n in (1, 9) else film.mint, 2)
    pt(2140, y, name, 39, cream)
line(2055, 1675, 2634, 1675, film.shade)
pt(2055, 1750, "Approximate metric model near Z312.", 32, cream)
pt(2055, 1824, "North is 15° clockwise from vertical.", 32, film.shade)
pt(2055, 1934, "EARTHWALKER17   /   CC BY 4.0", 28, gold, 2)
poster.save(target / "plaza-map.png")
