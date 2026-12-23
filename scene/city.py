g("07 Depository / Masonry and cornices")
X, Y = D
L = 30.48
bz = GH
H = 27.55
cx = X - L / 2
cy = Y + L / 2
box(cx, cy, bz + H / 2, L - 0.46, L - 0.46, H, "brick")
box(cx, cy, bz + 2.77, L, L, 5.56, "rust")
for z, w, h, m in [
    (0.25, 0.3, 0.55, "limestone"),
    (0.88, 0.1, 0.18, "terra"),
    (5.4, 0.29, 0.3, "buff"),
    (5.7, 0.45, 0.2, "ivory"),
    (5.93, 0.04, 0.19, "buff"),
    (21.72, 0.18, 0.25, "terra"),
    (21.96, 0.29, 0.24, "buff"),
    (22.25, 0.39, 0.21, "ivory"),
    (25.98, 0.44, 0.21, "buff"),
    (26.21, 0.56, 0.25, "limestone"),
    (26.37, 0.74, 0.12, "marble"),
    (27.55, 0.19, 0.22, "ivory"),
]:
    box(cx, cy, bz + z, L + w, L + w, h, m)
box(cx, cy, bz + 27.7, L - 0.47, L - 0.47, 0.18, "roof")
for k in range(4):
    g(
        "07 Depository / "
        + ["South facade", "East facade", "North facade", "West facade"][k]
    )
    th = k * pi / 2
    with at((cx + L * 0.5 * sin(th), cy - L * 0.5 * cos(th), bz), th):
        for j in range(7):
            x = (j - 3) * L / 7
            box(x, -0.022, 2.9, L / 7 - 0.26, 0.18, 4.98, "brickC")
            # running bond on the pilasters
            for u in [-1, 1]:
                xx = x + u * 1.98
                box(xx, -0.19, 2.84, 0.38, 0.39, 5.3, "brick")
                if k < 2:
                    for i in range(14):
                        box(xx, -0.404, 0.51 + i * 0.326, 0.38, 0.06, 0.069, "terra")
            if k == 0 and j == 5:
                for dx, dy, dz in [(3.4, 0.36, 3.9), (3.63, 0.52, 0.31)]:
                    box(x, -0.253, (2.52 if dz > 2 else 4.4), dx, dy, dz, "limestone")
                box(x, -0.464, 2.25, 2.81, 0.1, 3.6, "shadeB")
                for dx in [-0.54, 0.54]:
                    box(x + dx, -0.532, 1.9, 0.97, 0.12, 2.69, "walnut")
                    box(x + dx, -0.609, 2.29, 0.75, 0.046, 1.48, "paneB")
                    box(x + dx * 0.42, -0.662, 1.62, 0.04, 0.048, 0.38, "bronze")
                for i in range(4):
                    box(
                        x,
                        -1.62 + 0.29 * i,
                        0.28 + 0.074 * i,
                        3.1,
                        0.34,
                        0.18 + i * 0.15,
                        "marble",
                    )
                box(x, -0.561, 4.49, 4.18, 0.2, 0.53, "ivory")
                text3(
                    "TEXAS SCHOOL BOOK DEPOSITORY", (x, -0.672, 4.51), 0.184, "shadow"
                )
            else:
                box(x, -0.115, 2.9, 3.35, 0.19, 3.78, "glassbrick")
                for i in range(10):
                    box(
                        x - 1.655 + 0.367 * i,
                        -0.225,
                        2.89,
                        0.052,
                        0.05,
                        3.8,
                        "limestone",
                    )
                for i in range(12):
                    box(x, -0.227, 1.04 + i * 0.338, 3.35, 0.05, 0.043, "limestone")
            box(x, -0.1, 12.74, 2.99, 0.28, 13.77, "brickB")
            for side in [-1, 1]:
                box(x + side * 1.58, -0.119, 13.1, 0.28, 0.28, 14.1, "brick")
                box(x + side * 1.56, -0.193, 19.52, 0.42, 0.38, 0.27, "buff")
                if k <= 1:
                    for i in range(34):
                        box(
                            x + side * 1.61,
                            -0.269,
                            6.12 + i * 0.39,
                            0.235,
                            0.048,
                            0.032,
                            "brickC",
                        )
            for fl, z in enumerate([6.1, 9.22, 12.32, 15.43, F6, 22.48], 2):
                h = 2.17 if fl not in [6, 7] else 2.34 if fl == 6 else 2.7
                if fl == 7:
                    for n in [-1, 0, 1]:
                        box(x + n * 2.02, -0.15, 24.08, 0.3, 0.3, 3.77, "buff")
                        box(x + n * 2.02, -0.23, 25.58, 0.48, 0.36, 0.3, "limestone")
                if fl == 6 and j in range(1, 6):
                    # archivolts
                    for ri, name, w in [
                        (1.51, "buff", 0.11),
                        (1.69, "terra", 0.23),
                        (1.89, "brickC", 0.078),
                    ]:
                        for n in range(24):
                            a = (n + 0.5) * pi / 24
                            with at(
                                (x + ri * cos(a), -0.28, 19.63 + ri * sin(a)), r=ry(-a)
                            ):
                                box(0, 0, 0, w, 0.16, ri * pi / 24 + 0.01, name)
                    box(x, -0.38, 21.34, 0.31, 0.24, 0.61, "limestone")
                else:
                    box(x, -0.276, z + h + 0.116, 2.69, 0.22, 0.19, "terra")
                    box(x, -0.3, z + h + 0.23, 2.47, 0.23, 0.057, "buff")
                box(x, -0.27, z - 0.102, 2.69, 0.43, 0.166, "limestone")
                box(x, -0.271, z - 0.22, 2.55, 0.25, 0.08, "terra")
                for side in [-1, 1]:
                    known = k == 0 and j == 6 and fl == 6 and side == 1
                    px = x + side * 0.585
                    box(px, -0.26, z + h / 2, 1.146, 0.08, h, "walnut")
                    for ss in [0, 1]:
                        zm = z + (0.25 + 0.5 * ss) * h
                        m = rng.choice(["pane", "paneC", "paneB", "paneD", "paneC"])
                        if known and not ss:
                            m = "black"
                        box(px, -0.312, zm, 0.985, 0.049, h * 0.48, m)
                        if not (known and ss == 0):
                            box(px, -0.348, zm, 0.036, 0.056, h * 0.48, "sand")
                            box(px, -0.35, zm, 0.99, 0.057, 0.03, "sand")
                            if ss and rng.random() < 0.25:
                                box(
                                    px,
                                    -0.35,
                                    zm + h * 0.18,
                                    0.983,
                                    0.034,
                                    0.29,
                                    "limestone",
                                )
                    for n in [-1, 1]:
                        box(px + n * 0.536, -0.36, z + h / 2, 0.079, 0.11, h, "ivory")
                    for a in [0, 1] if known else [0, 0.5, 1]:
                        box(px, -0.357, z + a * h, 1.12, 0.107, 0.079, "ivory")
                    if known:
                        box(px, -0.403, z + 0.56, 1.02, 0.139, 0.105, "marble")
            if k < 2:
                for i in range(8):
                    box(x - 1.9 + i * 0.545, -0.28, 21.63, 0.17, 0.19, 0.29, "buff")
        for x in [-15, 15]:
            box(x, -0.08, 13.76, 0.31, 0.41, 27.4, "brickC")
        box(0, 0, 28.02, L, 0.4, 0.81, "brick")
        box(0, 0, 28.46, L + 0.3, 0.48, 0.125, "limestone")
g("07 Depository / Rooftop sign and equipment")
box(cx - 7, cy + 7, bz + 29.5, 10.7, 12.6, 3.6, "brickC")
box(cx - 7, cy + 7, bz + 31.33, 11.25, 13.03, 0.18, "ivory")
for x in [cx - 0.5, cx + 3, cx + 6.5]:
    box(x, cy + 8, bz + 28.5, 2.9, 2.5, 1.86, "metal")
    for i in range(6):
        box(x, cy + 6.72, bz + 27.98 + i * 0.17, 2.51, 0.06, 0.092, "steel")
for j in range(9):
    x = cx - 10 + j * 2.5
    bar((x, Y + 2, bz + 27.6), (x, Y + 2, bz + 32), 0.125, 0.155, "steel")
    bar((x, Y + 6, bz + 27.6), (x, Y + 2, bz + 32), 0.13, 0.16, "steel")
box(cx, Y + 2, bz + 30.71, 19.7, 0.17, 2.96, "gold")
box(cx + 1.8, Y + 1.87, bz + 30.71, 15.8, 0.15, 2.74, "yellow")
text3(
    "HERTZ   Rent a Car", (cx + 1.75, Y + 1.754, bz + 30.78), 1.79, "black", deep=0.055
)
for m, y, r in [("black", 1.78, 1.52), ("marble", 1.64, 1.28)]:
    tube((cx - 8.11, Y + y, bz + 30.7), (cx - 8.11, Y + y - 0.156, bz + 30.7), r, m, 48)
for i in range(12):
    a = pi * i / 6
    with at(
        (cx - 8.11 + 1.071 * cos(a), Y + 1.47, bz + 30.7 + 1.071 * sin(a)), r=ry(-a)
    ):
        box(0, 0, 0, 0.237, 0.065, 0.056, "black")
for dx, dz in [(-0.18, 0.66), (0, -0.94)]:
    bar(
        (cx - 8.11, Y + 1.417, bz + 30.7),
        (cx - 8.11 + dx, Y + 1.417, bz + 30.7 + dz),
        0.074,
        0.083,
        "black",
    )


# Principal bordering buildings
def block(x, y, l, d, h, n, m, label):
    g("08 City / " + label)
    z0 = GH + 0.3
    box(x, y, z0 + h / 2, l, d, h, m)
    wf = h / n
    for z, delta, b, col in [
        (0.65, 0.32, 1.35, "mud"),
        (wf - 0.2, 0.63, 0.52, "limestone"),
        (h - 1.4, 0.17, 0.3, "sand"),
        (h - 0.32, 0.57, 0.6, "limestone"),
        (h, 0.86, 0.22, "ivory"),
    ]:
        box(x, y, z + z0, l + delta, d + delta, b, col)
    box(x, y, z0 + h + 0.15, l - 1, d - 1, 0.135, "roof")
    for alpha, length, offset in [
        (0, l, d / 2),
        (pi / 2, d, l / 2),
        (pi, l, d / 2),
        (pi * 1.5, d, l / 2),
    ]:
        if not (x < 101 or alpha in [0, pi, pi * 1.5]):
            continue
        with at((x + sin(alpha) * offset, y - cos(alpha) * offset, z0), alpha):
            nx = max(3, round(length / 3.48))
            pitch = length / nx
            for j in range(nx):
                u = (j + 0.5) * pitch - length / 2
                box(
                    u - pitch * 0.486,
                    -0.12,
                    h * 0.48,
                    0.25,
                    0.27,
                    h * 0.936,
                    "tan" if m != "red" else "brickC",
                )
                for fl in range(n):
                    if j == nx // 2 and fl == 0:
                        continue
                    box(
                        u,
                        -0.06,
                        (fl + 0.502) * wf,
                        pitch * 0.56,
                        0.156,
                        wf * 0.66,
                        rng.choice(["pane", "paneC", "paneB", "shadeB"]),
                    )
                    box(u, -0.18, (fl + 0.17) * wf, pitch * 0.68, 0.345, 0.151, "sand")
                    box(
                        u,
                        -0.158,
                        (fl + 0.547) * wf,
                        pitch * 0.58,
                        0.105,
                        0.074,
                        "limestone",
                    )
                    box(u, -0.161, (fl + 0.502) * wf, 0.092, 0.112, wf * 0.66, "sand")
            box(0, -0.11, 1.81, 3.48, 0.28, 3.45, "walnut")
            box(0, -0.51, 3.62, 4.51, 1.62, 0.28, "sand")
            for q in [-1, 1]:
                disk(q * 1.75, -0.84, 1.75, 0.21, 3.4, "ivory", 10)
    box(x - l * 0.16, y + d * 0.16, z0 + h + 1.2, l * 0.42, d * 0.37, 2.15, "mud")
    for j in [-1, 0, 1]:
        disk(x + j * 4.1, y - 0.18 * d, z0 + h + 0.73, 1.12, 1.4, "steel")


block(102, 65.2, 40, 42, 27.4, 7, "buff", "Dal-Tex")
block(103, 11.8, 40, 23.4, 27.1, 7, "sand", "Records Building")
block(103, -18.98, 40, 26.7, 33.3, 8, "tan", "County Criminal Courts")
block(103, -73.8, 35, 48, 22, 4, "red", "Old Red Courthouse")
g("08 City / Old Red towers")
for x in [85.5, 120.5]:
    for y in [-97.8, -49.8]:
        disk(x, y, GH + 12, 3.96, 24, "brickC", 14)
        for z in [3.8, 10, 16.3, 22.65, 24]:
            disk(x, y, GH + z, 4.21, 0.34, "buff", 14)
        disk(x, y, GH + 28.2, 4.53, 8.86, "copper", 20, 0.18)
        disk(x, y, GH + 33.11, 0.1, 1.3, "bronze")
        for i in range(10):
            a = i * pi / 5
            for h in [7, 13, 19.6]:
                with at((x + 3.89 * cos(a), y + 3.89 * sin(a), GH + h), a):
                    box(0, 0, 0, 0.11, 1.17, 2.9, "paneC")
g("09 Trees / Plaza live oaks")


def tree(x, y, h=7, rad=3.7, base=None):
    z = green(x, y) - 0.12 if base == None else base
    p = (x, y, z)
    d = rhs(-0.3, 0.3)
    t = (x + d, y + 0.25, z + h * 0.4)
    tube(p, t, 0.043 * h, "bark", 9, 0.024 * h)
    disk(x, y, z + 0.25, 0.05 * h, 0.7, "bark", 8, 0.03 * h)
    color = rng.choice(
        [
            ("deep", "oak", "leaf"),
            ("olive", "leaf", "lime"),
            ("oak", "leaf", "olive"),
            ("deep", "olive", "leaf"),
            ("olive", "lime", "amber"),
        ]
    )
    for j in range(11):
        a = j * 2.399
        r = rad * rhs(0.36, 0.78)
        u = x + cos(a) * r
        v = y + sin(a) * r
        w = z + h * rhs(0.57, 0.88)
        tt = (lerp(0.48, t[0], u), lerp(0.64, t[1], v), lerp(0.56, t[2], w))
        tube(t, tt, 0.018 * h, "brown", 6, 0.011 * h)
        tube(tt, (u, v, w), 0.011 * h, "brown", 6, 0.026)
        ell(u, v, w, rad * 0.56, rad * 0.55, h * 0.2, color[j % 2], 9, 6, 0.245, False)
        for it in range(4):
            f = it * 1.57 + a
            ell(
                u + 0.4 * rad * cos(f),
                v + 0.4 * rad * sin(f),
                w + h * rhs(-0.065, 0.104),
                0.272 * rad,
                0.263 * rad,
                0.132 * h,
                color[(it + j) % 3],
                7,
                4,
                0.24,
                False,
            )
        if j % 2 == 0:
            ell(
                u,
                v,
                w + 0.097 * h,
                rad * 0.472,
                rad * 0.41,
                h * 0.147,
                color[2],
                8,
                5,
                0.21,
                False,
            )
    ell(
        x,
        y,
        z + 0.88 * h,
        rad * 0.62,
        rad * 0.68,
        0.189 * h,
        color[2],
        9,
        5,
        0.21,
        False,
    )


for i, j, h, r in [
    (210, 791, 7, 4.3),
    (298, 758, 6.8, 4.5),
    (454, 713, 7, 4),
    (529, 676, 6.1, 3.65),
    (535, 596, 7.6, 4.3),
    (530, 375, 7.3, 4.2),
    (770, 371, 6, 3.4),
    (862, 370, 7, 4.02),
    (942, 370, 6.5, 4.05),
    (1065, 376, 8.1, 4.7),
    (852, 485, 6.3, 3.39),
    (1004, 598, 6, 3.6),
    (274, 1290, 6, 4),
    (353, 1314, 7, 4),
    (444, 1330, 6, 3.6),
    (535, 1387, 7, 4),
    (535, 1485, 7, 4),
    (1000, 1423, 6, 3.24),
]:
    x, y = XY(i, j)
    tree(x, y, h, r)
for sy in [-1, 1]:
    for j in [27, 35, 43]:
        tree(43.38, MID + j * sy, rhs(5.6, 6.4), 2.6, GH + 0.27)
for x, y in [
    (-8, 61),
    (-18, 65),
    (11, 89),
    (-2, 90),
    (-53, 26),
    (-49, 35),
    (-52, 43),
    (-56, 59),
    (-39, 85),
    (-20, -129),
    (8, -126),
    (20, -129),
    (35, -124),
    (57, -129),
]:
    tree(x, y, rhs(6, 8), rhs(3, 4.5), 3.57 if y > 36 else None)
for j in range(33):
    x = -47 + j * 1.15
    y = 21.9 + 0.245 * (x + 47)
    ell(
        x,
        y,
        green(x, y) + 0.34,
        0.98,
        0.71,
        rhs(0.49, 0.88),
        rng.choice(["oak", "deep", "olive"]),
        7,
        5,
        0.27,
        False,
    )
