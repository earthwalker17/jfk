"""Recreate the Chinese plan and figure panels after rendering Top.png."""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "plates_film", Path(__file__).with_name("film.zh.py")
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
    d.rounded_rectangle((x - 94, y - 32, x + 94, y + 32), 7, fill=ink)
    txt(x, y - 2, s, 30, cream, 1, "mm")


badge(1474, 812, "休斯敦街")
d.rounded_rectangle((60, 60, 248, 331), 16, fill=ink)
txt(163, 115, "N", 42, cream, 2, "mm")
d.polygon([(173, 163), (194, 290), (143, 256), (95, 267)], fill=gold)
d.rounded_rectangle((60, 1811, 383, 1940), 16, fill=ink)
txt(220, 1851, "20 米", 31, cream, 1, "mm")
for dx in [0, 10 * scale, 20 * scale]:
    line(138 + dx, 1880, 138 + dx, 1911, cream, 6)
line(138, 1898, 138 + 20 * scale, 1898, cream, 6)
im.save(target / "keymap.png")

f = render(1, 7, base(1))
f.crop((555, 14, 1846, 803)).save(target / "facade.png")
f = render(3, 10.95, base(3))
f.crop((485, 46, 1918, 1024)).save(target / "model.png")
