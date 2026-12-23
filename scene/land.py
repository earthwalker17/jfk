g("01 Ground / Survey slab")
xmin, xmax = -107, 127
ymin, ymax = -139, 99
box(10, -20, -7, 234, 238, 3.6, "soil")
box(10, -20, -9.1, 235, 239, 0.82, "walnut")
box(10, -20, -8.68, 234.7, 238.7, 0.05, "bronze")


def strip(p, q, h, m):
    a, b = p
    c, d = q
    bar((a, b, h), (c, d, h), 0.055, 0.015, m)


def zone(x):
    h = road(x)
    e = elm(x)
    u = span(x)
    v = comm(x)
    N = e + u
    C = v - u
    ar = [(ymin, green(x, ymin), "lawn")]
    for side, dists in [
        (-1, [22, 16, 12, 9, 6, 3, 2.2, 1.9, 1.2, 0.3, 0]),
        (1, [0, 0.3, 1.2, 1.9, 2.2, 3, 6, 9, 12, 16, 22]),
    ]:
        if side == 1:
            ar += [
                (v - u / 3, h, "lane"),
                (v + u / 3, h, "laneB"),
                (v + u, h, "laneC"),
                (v + u + 0.35, h + 0.14, "concrete"),
                (MID - 6.5, h + 0.14, "plaza"),
                (MID - 6.15, h, "concrete"),
                (MID - 2, h, "laneC"),
                (MID + 2, h, "laneB"),
                (MID + 6.15, h, "lane"),
                (MID + 6.5, h + 0.14, "concrete"),
                (e - u - 0.35, h + 0.14, "lawn"),
                (e - u, h, "concrete"),
                (e - u / 3, h, "lane"),
                (e + u / 3, h, "laneB"),
            ]
        for dist in dists:
            y = (N if side == 1 else C) + side * dist
            z = green(x, y)
            m = (
                "path"
                if (0.3 <= dist <= 1.9 if side == 1 else 0 <= dist <= 1.2)
                else "hill"
                if side == 1
                else "lawn2"
            )
            if side == 1 and dist == 0:
                m = "laneC"
            if dist == 0 and side == -1 or dist == 0.3 and side == 1:
                m = "concrete"
            ar.append((y, z, m))
    ar.append((ymax, green(x, ymax), "lawn"))
    return [(x, y, z, m) for y, z, m in ar]


X = [xmin + 1.5 * i for i in range(157)]
prior = None
for x in X:
    row = zone(x)
    if prior:
        for k in range(1, len(row)):
            w = [prior[k - 1][:3], row[k - 1][:3], row[k][:3], prior[k][:3]]
            m = row[k][3]
            if x > 61:
                m = "worn"
            if x < -61 and m in ("lawn", "hill", "lawn2", "path"):
                m = "mud"
            panel(w, m)
        for side in [0, -1]:
            p = prior[side][:3]
            q = row[side][:3]
            panel([p, q, (*q[:2], -5.25), (*p[:2], -5.25)], "soil")
    else:
        for a, b in zip(row, row[1:]):
            panel([a[:3], b[:3], (*b[:2], -5.25), (*a[:2], -5.25)], "soil")
    prior = row
for a, b in zip(row, row[1:]):
    panel([a[:3], b[:3], (*b[:2], -5.25), (*a[:2], -5.25)], "soil")
g("02 Streets / Elm Main Commerce Houston")
# Lane striping and expansion joints
for i in range(-104, 53, 8):
    for yfun in [elm, comm, lambda x: MID]:
        for s in [-1, 1]:
            pts = [
                (
                    x,
                    yfun(x)
                    + s * (span(x) / 3 if yfun != None and yfun(i) != MID else 2.04),
                    road(x) + 0.012,
                )
                for x in (i, i + 1.45, i + 2.9)
            ]
            for p, q in zip(pts, pts[1:]):
                bar(p, q, 0.103, 0.009, "chalk")
    for yfun in [elm, comm]:
        for k in [-1, 1]:
            p = yfun(i)
            a = span(i)
            # narrow joints
            yy = p + k * a
            if i < 50:
                bar(
                    (i, p, road(i) + 0.013),
                    (i, yy, road(i) + 0.013),
                    0.022,
                    0.012,
                    "walk",
                )
for x, y, l, w in [
    (68.6, -20, 18.2, 238),
    (90, 32.5, 74, 13.8),
    (92, -39.1, 70, 13),
    (93, -110.5, 68, 14),
    (29, 47.5, 62, 6.5),
]:
    box(x, y, GH + (0.15 if l > 30 else 0.132), l, w, 0.19, "lane")
for x in [65.6, 71.4]:
    for y in range(-135, 93, 8):
        if all(abs(y - u) > 9 for u in [33, MID, -110]):
            box(x, y, GH + 0.26, 0.108, 3, 0.02, "chalk")
for x in range(85, 127, 8):
    for y in [32.5, MID, -110.5]:
        for k in [-2, 2]:
            box(x, y + k, GH + 0.257, 3, 0.112, 0.02, "chalk")
for y0 in [32.5, MID, -110.5]:
    for x in [57, 79]:
        for a in [-1.5, 1.5]:
            box(x + a, y0, GH + 0.264, 0.12, 12, 0.014, "chalk")
for y0, y1 in [(-139, -118), (-102, -46), (-32, 25), (41, 99)]:
    box(102, (y0 + y1) / 2, GH + 0.23, 49, y1 - y0, 0.21, "path")
    for y in range(y0 + 2, y1, 3):
        box(80, y, GH + 0.344, 5, 0.028, 0.016, "worn")
box(31, 74.75, GH + 0.16, 57, 48.5, 0.24, "path")
for x in range(4, 58, 3):
    box(x, 52, GH + 0.29, 0.025, 3, 0.015, "worn")
# Plaza near reflecting pools
g("03 Monuments / Twin reflecting pools")
for sy in (1, -1):
    yc = MID + sy * 33
    rounded(50, yc, GH - 0.84, 18.4, 54, 2.39, 7, "path", 14)
    rounded(52, yc, GH + 0.39, 6.5, 39.8, 0.48, 3.24, "marble", 18)
    rounded(52, yc, GH + 0.637, 5.84, 39.13, 0.075, 2.9, "copper", 14)
    rounded(52, yc, GH + 0.685, 5.52, 38.86, 0.04, 2.75, "pool", 14)
    for y in [-12, -6, 0, 6, 12]:
        disk(52, yc + y, GH + 0.74, 0.17, 0.14, "bronze", 12)
        for r in [0.4, 0.68, 1.04]:
            torus((52, yc + y, GH + 0.714), r, 0.013, "marble", 30, 5, "Z")
    for i in range(-8, 9):
        a = i * 0.141
        with at(
            (42.5 - 4.2 * cos(a), MID + sy * (14.95 + 9 * sin(a)), GH + 0.39),
            a * -sy * 0.46,
        ):
            box(0.5, 0, 0.01, 3.15, 1.4, 0.18, "marble")
            box(-0.88, 0, 0.41, 0.56, 1.45, 0.94, "ivory")
            box(-0.88, 0, 0.94, 0.7, 1.48, 0.13, "marble")
    for j in (0, 1):
        x = 40.45
        y = MID + sy * (6.6 + 16.7 * j)
        for z, l, h in [
            (0.52, 2.5, 0.34),
            (0.84, 2.2, 0.35),
            (1.22, 1.7, 0.45),
            (4.6, 1.31, 6.35),
            (7.84, 1.8, 0.23),
            (8.17, 1.38, 0.51),
        ]:
            box(x, y, GH + z, l, l, h, "ivory" if l < 1.7 else "marble")
        disk(x, y, GH + 8.52, 0.48, 0.35, "bronze")
        ell(x, y, GH + 8.89, 0.38, 0.38, 0.43, "beam")
    for y in range(27, 52, 4):
        box(40.3, MID + sy * y, GH + 0.46, 0.7, 4, 0.65, "limestone")
    for y in [29, 36, 43]:
        rounded(44.5, MID + sy * y, GH + 0.39, 3.9, 6.5, 0.16, 0.55, "olive")


# Colonnade is a curved walk and a low wall, not a second hill
def ped(x, y, z, w=2.1):
    base = green(x, y) - 0.35
    disk(x, y, (base + z) / 2, w * 0.52, z - base, "limestone", 8)
    disk(x, y, z - 0.075, w * 0.57, 0.15, "marble", 8)


def screen(a, b, z, h=1.35):
    x, y = a
    u, v = b
    floor = min(green(x, y), green(u, v)) - 0.8
    bar(
        (x, y, (floor + z + h) / 2),
        (u, v, (floor + z + h) / 2),
        0.39,
        z + h - floor,
        "ivory",
    )
    bar((x, y, z + h), (u, v, z + h), 0.53, 0.15, "marble")
    bar((x, y, z + 0.33), (u, v, z + 0.33), 0.53, 0.18, "marble")


for sy in (1, -1):
    g(
        "03 Monuments / "
        + ("North colonnade and camera plinth" if sy == 1 else "Commerce colonnade")
    )

    def loc(i, j):
        x, y = XY(i, j)
        return (x, y if sy == 1 else 2 * MID - y)

    A = loc(568, 551)
    E = loc(710, 413)
    level = 3.9
    for i in range(23):
        a = i * pi / 44
        x = A[0] + 16.75 * (1 - cos(a))
        y = A[1] + sy * 16.35 * sin(a)
        with at((x, y, level), -a * sy):
            box(0, 0, -0.7, 3.3, 1.45, 1.33, "limestone")
            box(0, 0, -0.05, 3.55, 1.43, 0.18, "ivory")
            for k in [-1.42, 1.42]:
                box(k, 0, 0.64, 0.26, 0.41, 1.34, "marble")
                box(k, 0, 1.39, 0.34, 0.56, 0.22, "ivory")
                box(k, 0, 1.57, 0.29, 1.37, 0.27, "ivory")
            box(0, 0, 1.81, 3.87, 0.2, 0.24, "marble")
    for x, y in [A, E]:
        ped(x, y, level + 0.12, 5.1)
        for j in range(8):
            u = x + 2.31 * cos(j * pi / 4)
            v = y + 2.31 * sin(j * pi / 4)
            disk(u, v, level + 1.54, 0.185, 3.05, "marble", 8)
            disk(u, v, level + 2.84, 0.31, 0.27, "limestone", 8)
        disk(x, y, level + 3.06, 2.89, 0.32, "marble", 8)
        disk(x, y, level + 3.33, 2.66, 0.29, "ivory", 8)
        disk(x, y, level + 3.62, 2.54, 0.38, "limestone", 8, 1.12)
        disk(x, y, level + 3.84, 0.74, 0.17, "marble", 8)
    for p, q in [
        ((604, 593), (746, 451)),
        ((604, 593), (604, 639)),
        ((746, 451), (956, 451)),
    ]:
        screen(loc(*p), loc(*q), 3.54, 0.82)
    x, y = loc(611, 592)
    ped(x, y, 12 * ft, 1.02)
    x, y = loc(746, 451)
    ped(x, y, 4.6, 1.45)
    for k in range(21):
        x, y = loc(573, 735 - 4.25 * k)
        z = road(x) + 0.14 + 0.185 * k
        with at((x, y, z), 0.18 * sy):
            box(0, 0, -0.47, 2.6, 0.55, 0.94, "limestone")
            box(0, 0, -0.05, 2.63, 0.56, 0.1, "marble")
    for p, q in [
        ((186, 734), (515, 653)),
        ((515, 653), (515, 350)),
        ((515, 350), (1070, 350)),
    ]:
        x, y = loc(*p)
        u, v = loc(*q)
        L = hypot(u - x, v - y)
        # southern fence not documented as mirrored
        if sy < 0:
            continue
        g("04 Knoll / Picket fence")
        n = int(L / 0.178)
        for j in range(n):
            t = (j + 0.5) / n
            X = lerp(t, x, u)
            Y = lerp(t, y, v)
            z = green(X, Y)
            with at((X, Y, z), atan2(v - y, u - x)):
                box(
                    0,
                    0,
                    0.895,
                    L / n - 0.016,
                    0.062,
                    1.86,
                    "board" if j % 3 else "wood",
                )
                if j % 14 == 0:
                    box(0, 0.07, 0.9, 0.14, 0.15, 1.95, "walnut")
                for h in [0.48, 1.47]:
                    box(0, -0.055, h, 0.19, 0.064, 0.11, "brown")
g("05 Rail / Triple underpass")


# railway runs diagonally across the streets
def bx(y):
    return -68 - (y + 25) * 0.18


for n in range(5):
    a = [-132, -117.4, -46.75, -32.35, -17.7, 4][n]
    b = [-132, -117.4, -46.75, -32.35, -17.7, 4][n + 1]
    if n == 1 or n == 3:
        continue
    if n == 2:
        continue
    if n == 4:
        b = 18
    for j in [0, 9, 17]:
        bar((bx(a) - j, a, -1.35), (bx(b) - j, b, -1.35), 1.05, 7.51, "limestone")
for x in [0, 9, 17]:
    for y in [-60.5, -46.7, -31.8]:
        box(bx(y) - x, y, -1.45, 0.93, 1.02, 7.5, "concrete")
        box(bx(y) - x, y, 0.94, 1.57, 1.69, 1.08, "ivory")
        box(bx(y) - x - 7.8, y, 1.33, 16.8, 1.21, 1.2, "limestone")
# abutment behind the Commerce portal
for y in [-114, -104, -92, -79, -68]:
    box(bx(y) - 8.2, y, -1.34, 18.2, 12.5, 7.24, "limestone")
bar((bx(-139) - 8.3, -139, 2), (bx(99) - 8.3, 99, 2), 18.65, 1.6, "concrete")
for k in [1.06, -17.83]:
    for z, w, h, m in [
        (1.4, 0.43, 0.25, "ivory"),
        (2.96, 0.6, 0.53, "limestone"),
        (3.6, 0.25, 0.135, "metal"),
    ]:
        bar((bx(-139) + k, -139, z), (bx(99) + k, 99, z), w, h, m)
    for y in range(-135, 100, 3):
        box(bx(y) + k, y, 3.39, 0.15, 0.15, 0.62, "steel")
for r in [2.4, 7.7, 13.4]:
    for y in range(-138, 99):
        with at((bx(y) - r, y, 2.9), 0.178):
            box(0, 0, 0, 2.72, 0.26, 0.18, "sleepers")
    for k in [-0.716, 0.716]:
        bar(
            (bx(-139) - r + k, -139, 3.07),
            (bx(99) - r + k, 99, 3.07),
            0.103,
            0.18,
            "steel",
        )
# railway siding, lots
for s in [-0.7, 0.7]:
    bar((-92 + s, -37, 3.07), (-6 + s, 98, 4.03), 0.12, 0.2, "steel")
for i in range(100):
    t = i / 99
    with at((-92 + 86 * t, -37 + 135 * t, 2.95 + 0.96 * t), -0.565):
        box(0, 0, 0, 2.5, 0.24, 0.18, "sleepers")
g("05 Rail / Railyard parking")
box(-29, 65.75, 0.425, 58, 66.5, 6.46, "walk")
for x in range(-53, 0, 3):
    for y in [38, 53, 68, 84]:
        if x > -48 + (y - 38) * 0.62:
            box(x, y, 3.674, 0.075, 5.6, 0.014, "ivory")
# Old streetlights
g("06 Lighting / Lamps and signals")


def lamp(x, y, ang=0, h=7, z=None):
    if z == None:
        z = green(x, y) - 0.04
    with at((x, y, z), ang):
        disk(0, 0, 0.28, 0.2, 0.6, "post", 12, 0.14)
        disk(0, 0, 0.81, 0.145, 0.55, "post", 12, 0.093)
        disk(0, 0, h * 0.5, 0.091, h, "post", 10, 0.054)
        pipe(
            [
                (0, 0, h - 0.55),
                (0.18, 0, h - 0.24),
                (0.52, 0, h),
                (1.1, 0, h + 0.1),
                (2.3, 0, h + 0.1),
            ],
            0.058,
            "post",
        )
        ell(2.4, 0, h + 0.04, 0.41, 0.19, 0.135, "post")
        ell(2.4, 0, h - 0.018, 0.38, 0.17, 0.128, "beam")


for x in [-54, -25.27, 0.962, 22.62, 42]:
    lamp(
        x,
        {-25.27: -10.09, 0.962: 9.61, 22.62: 26.53}.get(x, edgeN(x) + 0.65),
        atan(slope(x)) - pi / 2,
    )
    lamp(x, edgeS(x) - 0.7, pi / 2 - atan(slope(x)))
for x in [-50, -25, 0, 25, 48]:
    lamp(x, MID + 7.4, -pi / 2, 7.2, road(x) + 0.1)
for y in [-120, -83, -55, -22, 9, 45, 81]:
    lamp(78, y, pi, 7.6, GH + 0.3)
for y in [-118, -46, 25, 41]:
    x = 59
    disk(x, y, GH + 2.47, 0.09, 4.7, "post", 12)
    box(x, y, GH + 4.12, 0.44, 0.38, 1.05, "post")
    for i, m in enumerate(["wine", "orange", "emerald"]):
        tube(
            (x, y - 0.14, GH + 4.44 - 0.32 * i),
            (x, y - 0.24, GH + 4.44 - 0.32 * i),
            0.119,
            m,
        )
# green highway sign
x = 12.4
y = edgeN(x) + 1.32
with at((x, y, green(x, y)), atan(slope(x))):
    for dy in [-1.31, 1.31]:
        disk(0, dy, 1.43, 0.042, 2.88, "metal", 8)
    box(0, 0, 2.7, 0.081, 3.42, 1.22, "marble")
    box(0.052, 0, 2.7, 0.034, 3.32, 1.12, "emerald")
    text3("STEMMONS", (0.077, 0, 2.91), 0.305, "marble", (pi / 2, 0, pi / 2), 0.008)
    text3("FREEWAY", (0.077, 0, 2.53), 0.27, "marble", (pi / 2, 0, pi / 2), 0.008)
