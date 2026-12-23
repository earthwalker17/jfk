import bpy, math, random, sys, os, json, time
from math import sin, cos, tan, pi, radians, sqrt, hypot, atan2, atan, exp
from mathutils import Vector as V, Matrix as M, Euler
from collections import defaultdict
from pathlib import Path
from contextlib import contextmanager

t0 = time.time()
ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "build" / "scene"
OUT.mkdir(exist_ok=True, parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1.0
scene.render.use_stamp_filename = False
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.render.threads_mode = "FIXED"
scene.render.threads = 6
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 2
scene.cycles.transparent_max_bounces = 12
scene.cycles.sample_clamp_indirect = 3.0
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.image_settings.color_depth = "8"
scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.render.fps = 24
scene.render.use_persistent_data = True
rng = random.Random(19631122)
rhs = rng.uniform
B = defaultdict(lambda: [[], [], [], []])
matinfo = {}
special = {}


def mat(k, hex, metal=0.0, rough=0.75, alpha=1.0, glow=0.0):
    matinfo[k] = (hex, metal, rough, alpha, glow)


for line in """
board 917456
soil 776146
ivory e7dcc1
marble f4ecd5
limestone ccc09f
concrete b3ac97
cement 97978b
pavement c2b594
path dccba8
worn ad9b7f
lane 655f58
laneB 69655d
laneC 615e58
walk 908b81
black 191e22
chalk f1dfa9
yellow e7ab4b
plaza 868943
lawn 79853c
lawn2 869048
hill 899448
deep 4c642d
olive 66712e
oak 546424
leaf 738032
lime 8d9136
amber b39446
brown 775238
bark 58402d
wood 84644a
walnut 453426
copper 4a6559
brick 9e4e32
brickB a1553e
brickC 88412d
terra b06143
tile a66348
buff c8976b
red 9a3b27
tan c4ab84
rust 6a3d2a
sand d2b798
mud 8e7e69
roof 7f7665
rails 424a43
sleepers 6b5345
steel 555c58
shadow 332d29
shade 433830
tint 39535b
glassbrick 617876
blue 477287
emerald 196851
navy 253145
suit 202731
smoke 424341
charcoal 323336
pearl f2ebd7
tie 39526c
hair 563829
pink e98593
pink2 b43f58
gold e9b870
skin cf8c67
skin2 ad684d
skin3 e2ae89
skin4 945636
lip a75e4e
cream e3c68e
violet 80606c
radio 252629
rubber 1e2123
fabric 294562
fabricB 456182
seat 243343
""".splitlines():
    if line:
        mat(*line.split())
for k, h in [
    ("metal", "afb6b7"),
    ("trim", "e9eef0"),
    ("hub", "98a7ac"),
    ("bronze", "bfa266"),
    ("brass", "a17751"),
    ("post", "3c4f46"),
]:
    mat(k, h, 0.68, 0.25)
for k, h in [
    ("car", "10243c"),
    ("car2", "131d29"),
    ("car3", "eee6d4"),
    ("car4", "a8b2ad"),
    ("car5", "82564a"),
    ("car6", "385257"),
    ("car7", "697575"),
    ("car8", "bdb295"),
    ("car9", "4c677d"),
    ("car10", "392e31"),
]:
    mat(k, h, 0.38, 0.22)
for k, h in [
    ("pane", "334549"),
    ("paneB", "425455"),
    ("paneC", "253939"),
    ("paneD", "495c60"),
    ("shadeB", "19262c"),
]:
    mat(k, h, 0.28, 0.32)
mat("windows", "95cad0", 0.18, 0.17, 0.155)
mat("wine", "c52716", 0.1, 0.26, 1, 0.1)
mat("beam", "fdf1da", 0.11, 0.23, 1, 0.3)
mat("pool", "49948c", 0.22, 0.22)
mat("teal", "08bfb8", 0.12, 0.25, 1, 0.72)
mat("orange", "ff9328", 0, 0.3, 1, 0.62)
mat("lemon", "ffe067", 0, 0.3, 1, 0.62)
mat("aqua", "52cdcf", 0, 0.35, 0.21, 0.25)
group = "01 Ground / Base"
T = M.Identity(4)
I = M.Identity(4)


def g(name):
    global group
    group = name


def rz(a):
    return M.Rotation(a, 4, "Z")


def ry(a):
    return M.Rotation(a, 4, "Y")


def rx(a):
    return M.Rotation(a, 4, "X")


@contextmanager
def at(p=(0, 0, 0), a=0, r=None):
    global T
    old = T
    T = T @ M.Translation(V(p)) @ (r if r is not None else rz(a))
    try:
        yield
    finally:
        T = old


def add(v, f, m, s=False):
    a, b, c, d = B[group]
    n = len(a)
    a.extend([tuple(T @ V(w)) for w in v])
    b.extend([tuple(n + i for i in z) for z in f])
    c.extend([m] * len(f))
    d.extend([s] * len(f))


def panel(v, m):
    add(v, [list(range(len(v)))], m)


faces6 = [
    (0, 3, 2, 1),
    (4, 5, 6, 7),
    (0, 1, 5, 4),
    (1, 2, 6, 5),
    (2, 3, 7, 6),
    (3, 0, 4, 7),
]


def box(x, y, z, l, w, h, m):
    dx, dy, dz = l * 0.5, w * 0.5, h * 0.5
    add(
        [
            (x + i * dx, y + j * dy, z + k * dz)
            for k in (-1, 1)
            for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))
        ],
        faces6,
        m,
    )


def bar(P, Q, w, h, m):
    d = V(Q) - V(P)
    if d.length < 0.0001:
        return
    with at((V(P) + V(Q)) * 0.5, r=d.to_track_quat("X", "Z").to_matrix().to_4x4()):
        box(0, 0, 0, d.length, w, h, m)


def tubes(rings, m, cap=True, s=False, rev=False, cycle=False):
    n = len(rings[0])
    L = len(rings)
    f = []
    if cap and not cycle:
        f = [tuple(reversed(range(n))), tuple(range((L - 1) * n, L * n))]
    for k in range(L if cycle else L - 1):
        i = k * n
        j = ((k + 1) % L) * n
        for a in range(n):
            b = (a + 1) % n
            f.append((i + a, i + b, j + b, j + a))
    if rev:
        f = [tuple(reversed(face)) for face in f]
    add([p for row in rings for p in row], f, m, s)


def tube(a, b, r, m, n=10, r2=None, s=True):
    d = V(b) - V(a)
    if d.length < 1e-6:
        return
    q = d.normalized()
    u = q.orthogonal().normalized()
    v = q.cross(u)
    ring = [cos(j * 2 * pi / n) * u + sin(j * 2 * pi / n) * v for j in range(n)]
    tubes(
        [
            [V(a) + r * t for t in ring],
            [V(b) + (r if r2 == None else r2) * t for t in ring],
        ],
        m,
        True,
        s,
    )


def pipe(pts, r, m, n=8):
    for a, b in zip(pts, pts[1:]):
        tube(a, b, r, m, n)


def disk(x, y, z, r, h, m, n=16, top=None):
    tube((x, y, z - h * 0.5), (x, y, z + h * 0.5), r, m, n, top)


def ell(x, y, z, a, b, c, m, n=12, k=8, rough=0, s=True):
    rings = []
    for j in range(k + 1):
        v = (j / k - 0.5) * (pi - 0.015)
        row = []
        for i in range(n):
            u = 2 * pi * i / n
            t = 1 + rhs(-rough, rough) if rough else 1.0
            row.append(
                (
                    x + a * cos(u) * cos(v) * t,
                    y + b * sin(u) * cos(v) * t,
                    z + c * sin(v) * t,
                )
            )
        rings.append(row)
    tubes(rings, m, True, s)


def torus(p, R, r, m, n=24, k=8, axis="Y"):
    with at(p, r=rx(pi / 2) if axis == "Y" else ry(pi / 2) if axis == "X" else I):
        rings = []
        for j in range(n):
            a = j * pi * 2 / n
            rings.append(
                [
                    ((R + r * cos(b)) * cos(a), (R + r * cos(b)) * sin(a), r * sin(b))
                    for b in [i * 2 * pi / k for i in range(k)]
                ]
            )
        tubes(rings, m, False, True, True, True)


def profile(zlist, m, n=16, flat=1):
    rings = []
    for z, x, y, w, d in zlist:
        rings.append(
            [
                (
                    x + w * math.copysign(abs(cos(t)) ** flat, cos(t)),
                    y + d * math.copysign(abs(sin(t)) ** flat, sin(t)),
                    z,
                )
                for t in [2 * pi * i / n for i in range(n)]
            ]
        )
    tubes(rings, m, True, True)


def rounded(x, y, z, L, W, H, R, m, n=4):
    R = min(R, W * 0.49, L * 0.49)
    rings = []
    for dz, f in [(-0.5, 0.94), (-0.38, 1), (0.38, 1), (0.5, 0.95)]:
        row = []
        for j, (a, b) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
            for i in range(n + 1):
                ang = (j + i / n) * pi / 2
                row.append(
                    (
                        x + ((L / 2 - R) * a + R * cos(ang)) * f,
                        y + ((W / 2 - R) * b + R * sin(ang)) * f,
                        z + dz * H,
                    )
                )
        rings.append(row)
    tubes(rings, m, True, False)


def text3(word, p, size, m, rot=(pi / 2, 0, 0), deep=0.01):
    special.setdefault(group, []).append(
        (word, T @ M.Translation(V(p)) @ Euler(rot).to_matrix().to_4x4(), size, m, deep)
    )


def clamp(x, l=0, h=1):
    return max(l, min(h, x))


def smooth(a):
    v = clamp(a)
    return v * v * (3 - 2 * v)


def lerp(x, a, b):
    return a + (b - a) * x


# Map in metres. Screen north in BBN is 15.07 degrees clockwise from +Y.
ft = 0.3048
R0 = 265.3 * ft * cos(radians(15.35))
off = 30.48 / 14 - 0.585
U = 477**2 + 459**2
S = (477 * off + sqrt((477 * off) ** 2 + U * (R0**2 - off**2))) / U
D = (477 * S, 459 * S)
N = atan2(28, 104)
F6 = 60.7 * ft
HH = 4 * ft
GH = (430.2 - 421.75) * ft + HH
SILL = GH + F6
W = (D[0] - off, D[1], HH + 265.3 * ft * sin(radians(15.35)))
Z = (-122 * S, 125 * S, 17 * ft)
TT = (0, 0, HH)
print("GEOM", S, D, W, TT, GH, SILL, flush=True)


def XY(i, j):
    return (i - 733) * S, (717 - j) * S


# A cubic Hermite interpolation of the plan traces. One metre of x is not one metre of arc.
curve = [
    (-121, -25.3),
    (-76, -25.3),
    (-62, -25.0),
    (-51, -23.7),
    (-40, -21.6),
    (-30, -18.4),
    (-20, -14.0),
    (-10, -7.8),
    (0, 0),
    (12, 10.9),
    (25, 20.9),
    (38, 27.9),
    (47, 31.3),
    (53, 32.35),
    (61, 32.4),
    (98, 32.4),
]


def elm(x):
    for i in range(len(curve) - 1):
        a, y0 = curve[i]
        b, y1 = curve[i + 1]
        if x <= b:
            break
    P = curve[max(i - 1, 0)]
    Q = curve[min(i + 2, len(curve) - 1)]
    k1 = (y1 - P[1]) / (b - P[0])
    k2 = (Q[1] - y0) / (Q[0] - a)
    t = clamp((x - a) / (b - a))
    return y0 + smooth(t) * (y1 - y0) + (b - a) * t * (1 - t) * ((1 - t) * k1 - t * k2)


def slope(x):
    return (elm(x + 0.1) - elm(x - 0.1)) * 5


def span(x):
    return 6.1 * hypot(1, slope(x))


def road(x):
    return min(GH, max(-4.4, x * 0.0554 + 0.018 * max(-35, min(36, x))))


MID = -39.1


def comm(x):
    return 2 * MID - elm(x)


def edgeN(x):
    return elm(x) + span(x)


def edgeS(x):
    return comm(x) - span(x)


def green(x, y):
    d = max(y - edgeN(x), edgeS(x) - y, 0)
    ground = road(x) + (
        0.20
        + (0.82 * smooth(d / 3) + 2.69 * smooth((d - 2) / 14)) * smooth((56 - x) / 24)
    ) * smooth(d / 0.6)
    if y > edgeN(x) and x < 54:
        cap = min(3.56, ground)
        ramp = smooth((y - 16) / 17) * smooth((x + 65) / 10)
        return lerp(ramp, cap, 3.55)
    return min(3.72, ground)
