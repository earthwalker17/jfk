# The 1961 Lincoln is parameterized by museum overall dimensions and wheelbase.
def wheels(x, y=0, r=0.345, bike=False, hero=False):
    n = 28 if hero else 16
    a = 0.095 if not bike else 0.056
    torus((x, y, r), r - a, a, "rubber", n, 10)
    tube((x, y - a * 0.77, r), (x, y + a * 0.77, r), r - a * 0.77, "rubber", n)
    for s in [-1, 1]:
        yf = y + s * (a * 0.97)
        torus((x, yf, r), r - a, 0.021 if not bike else 0.011, "pearl", n, 6)
        tube(
            (x, yf, r),
            (x, yf + s * 0.015, r),
            r - 0.115 if not bike else 0.17,
            "hub",
            n,
        )
        torus(
            (x, yf + 0.013 * s, r), r - 0.13 if not bike else 0.15, 0.014, "trim", n, 6
        )
        ell(x, yf + s * 0.01, r, 0.139, 0.03, 0.139, "metal", n, 8)
        ell(x, yf + s * 0.038, r, 0.072, 0.012, 0.072, "trim", n, 7)
        if hero:
            for j in range(24):
                t = pi * j / 12
                tube(
                    (x + 0.151 * cos(t), yf + s * 0.019, r + 0.151 * sin(t)),
                    (x + 0.193 * cos(t), yf + s * 0.019, r + 0.193 * sin(t)),
                    0.007,
                    "trim",
                    6,
                )
            diskmat = "black"
            bar(
                (x - 0.034, yf + 0.052 * s, r),
                (x + 0.034, yf + 0.052 * s, r),
                0.011,
                0.016,
                diskmat,
            )
            bar(
                (x, yf + 0.052 * s, r - 0.044),
                (x, yf + 0.052 * s, r + 0.044),
                0.013,
                0.014,
                diskmat,
            )


def bench(x, y, w, high=0, c="fabricB", detailed=False):
    rounded(x, y, 0.456 + high, 0.53, w, 0.174, 0.08, c)
    with at((x - 0.245, y, 0.698 + high), r=ry(-0.133)):
        rounded(0, 0, 0, 0.176, w, 0.539, 0.073, c)
        if detailed:
            for i in range(round(w / 0.064) - 1):
                z = -w * 0.5 + 0.067 + i * 0.064
                tube((0.088, z, -0.189), (0.088, z, 0.194), 0.009, "fabric", 7)
                tube((0.012, z, -0.216), (0.472, z, -0.168), 0.006, "fabric", 7)
            tube((0.057, -w * 0.47, 0.255), (0.057, w * 0.47, 0.255), 0.014, "seat", 9)


def flag(x, y, s, m):
    tube((x, y, 0.927), (x, y, 1.63), 0.012, "trim")
    ell(x, y, 1.647, 0.027, 0.027, 0.035, "gold", 8, 5)
    for a in range(13 if m == "wine" else 1):
        color = "car" if m != "wine" else ("wine" if a % 2 == 0 else "pearl")
        for k in range(5):

            def f(i, n):
                return (
                    x - i * 0.087,
                    y + s * 0.058 * sin(i * 1.34),
                    1.599
                    - 0.008 * i
                    - 0.0035 * i * i
                    - (n * 0.022 if m == "wine" else n * 0.289),
                )

            panel([f(k, a), f(k + 1, a), f(k + 1, a + 1), f(k, a + 1)], color)
    if m == "wine":
        box(x - 0.104, y + s * 0.079, 1.511, 0.207, 0.009, 0.157, "navy")
        for j in range(6):
            for k in range(4):
                box(
                    x - 0.021 - 0.033 * j,
                    y + s * 0.086,
                    1.455 + 0.036 * k,
                    0.009,
                    0.008,
                    0.009,
                    "pearl",
                )
    else:
        ell(x - 0.211, y + s * 0.038, 1.415, 0.077, 0.027, 0.071, "bronze", 12, 6)


def sedan(style=0, m="car", roof=False, detailed=False):
    # front is +x. 0 Lincoln, 1 security car, 2 general convertible or sedan
    hero = style == 0
    L = 6.4008 if hero else 5.94 if style == 1 else 5.49
    w = 1.016 if hero else 0.988
    a = L / 2
    ax = 1.9812 if hero else 0.301 * L
    top = 0.948
    fw = ax - 0.474
    rw = -ax + 0.39
    rounded(0, 0, 0.352, L - 0.18, w * 1.76, 0.215, 0.25, "black")
    rounded(
        0,
        0,
        0.619 if roof else 0.375,
        L - 0.25,
        w * 1.72,
        0.492 if roof else 0.092,
        0.195,
        m,
    )
    for s in [-1, 1]:
        wheels(-ax, s * (w - 0.111), hero=hero)
        wheels(ax, s * (w - 0.111), hero=hero)
        # wheel arches. space is left open below the arc
        box(0, s * (w - 0.066), 0.84, L - 0.165, 0.135, 0.232, m)
        for x0, x1 in [
            (-a + 0.099, -ax - 0.385),
            (-ax + 0.385, ax - 0.385),
            (ax + 0.385, a - 0.098),
        ]:
            box((x0 + x1) * 0.5, s * (w - 0.066), 0.521, x1 - x0, 0.133, 0.41, m)
            box((x0 + x1) * 0.5, s * (w + 0.005), 0.351, x1 - x0, 0.031, 0.041, "trim")
        for j in [-1, 1]:
            for k in range(22 if detailed else 10):
                n = 22 if detailed else 10
                t = pi * (k + 0.5) / n
                dx = 0.383 * cos(t)
                h = 0.345 + 0.375 * sin(t)
                with at((ax * j + dx, s * (w - 0.068), (h + 0.739) / 2)):
                    box(
                        0,
                        0,
                        0,
                        0.385 * (cos(t - pi / 2 / n) - cos(t + pi / 2 / n)) + 0.004,
                        0.126,
                        0.741 - h,
                        m,
                    )
                if detailed:
                    a1 = [
                        (
                            ax * j + 0.387 * cos(t1),
                            s * (w + 0.003),
                            0.345 + 0.38 * sin(t1),
                        )
                        for t1 in (t - pi / 44, t + pi / 44)
                    ]
                    pipe(a1, 0.012, "trim")
        if detailed:
            for z in [0.789, 0.945]:
                box(0, s * (w + 0.003), z, L - 0.19, 0.025, 0.025, "trim")
            box(-0.041, s * (w - 0.013), 0.962, L - 0.22, 0.063, 0.025, "trim")
            for x in [rw - 0.064, -0.13, fw - 0.02]:
                box(x, s * (w + 0.009), 0.639, 0.012, 0.011, 0.578, "shadeB")
            for x in [-0.327, 0.032]:
                rounded(x, s * (w + 0.042), 0.813, 0.192, 0.046, 0.033, 0.021, "trim")
            box(-0.314, s * (w + 0.104), 0.297, 2.482, 0.216, 0.059, "trim")
            box(-0.314, s * (w + 0.104), 0.334, 2.381, 0.185, 0.025, "rubber")
            if style == 1:
                tube(
                    (0.77, s * (w + 0.051), 0.958),
                    (-0.858, s * (w + 0.051), 0.958),
                    0.031,
                    "trim",
                )
            ell(fw - 0.18, s * (w + 0.082), 1.052, 0.095, 0.051, 0.055, "metal")
            tube(
                (fw - 0.16, s * w, 0.912),
                (fw - 0.161, s * (w + 0.086), 1.04),
                0.017,
                "trim",
            )
        box(0, s * (w - 0.124), 0.945, fw - rw, 0.107, 0.044, "seat")
    # hood, lid and well
    rounded((a - 0.09 + fw) * 0.5, 0, 0.88, a - 0.09 - fw, w * 1.938, 0.156, 0.099, m)
    rounded(
        (-a + 0.093 + rw) * 0.5, 0, 0.865, rw + a - 0.093, w * 1.938, 0.166, 0.101, m
    )
    box((fw + rw) * 0.5, 0, 0.804, fw - rw, 1.737, 0.095, "seat") if roof else None
    if not roof:
        # restore floor for open cars without cutting a fake solid passenger compartment
        box((fw + rw) * 0.5, 0, 0.443, fw - rw, 1.735, 0.061, "seat")
    if detailed:
        for s in [-1, 1]:
            bar(
                (a - 0.098, s * 0.79, 0.961),
                (fw + 0.024, s * 0.812, 0.96),
                0.012,
                0.014,
                "hub",
            )
            box(-a + 0.667, s * 0.657, 0.948, (a + rw) * 0.84, 0.029, 0.025, "trim")
        bar((fw + 0.031, 0, 0.961), (a - 0.09, 0, 0.961), 0.025, 0.024, "trim")
        box(a - 0.212, 0, 1.023, 0.018, 0.044, 0.147, "trim")
        box(a - 0.212, 0, 1.046, 0.018, 0.091, 0.018, "trim")
        # grille ribs, lamps, plate
        for j in range(44):
            y = -0.677 + j * 0.0314
            box(a - 0.058, y, 0.65, 0.063, 0.014, 0.329, "metal")
        for i in range(8):
            box(a - 0.038, 0, 0.491 + 0.046 * i, 0.04, 1.382, 0.015, "trim")
    for s in [-1, 1]:
        box(s * (a - 0.077), 0, 0.405, 0.151, 2 * w + 0.024, 0.17, "trim")
        box(s * (a - 0.088), 0, 0.859, 0.094, 2 * w - 0.061, 0.044, "trim")
        box(s * (a - 0.077), 0, 0.373, 0.171, 0.39, 0.18, "black")
        for ss in [-1, 1]:
            box(s * (a - 0.056), ss * 0.588, 0.379, 0.108, 0.049, 0.172, "rubber")
        if detailed:
            box(s * (a + 0.012), 0, 0.375, 0.012, 0.364, 0.128, "navy")
            text3(
                "GG 300" if hero else "US  55",
                (s * (a + 0.024), 0, 0.375),
                0.084,
                "pearl",
                (pi / 2, 0, s * pi / 2),
                0.002,
            )
    for s in [-1, 1]:
        for y in [0.695, 0.894]:
            tube((a - 0.14, s * y, 0.668), (a - 0.016, s * y, 0.668), 0.099, "trim", 18)
            tube(
                (a - 0.015, s * y, 0.668), (a - 0.004, s * y, 0.668), 0.079, "beam", 18
            )
        box(-a + 0.061, s * (w - 0.069), 0.668, 0.15, 0.132, 0.407, "trim")
        box(-a - 0.019, s * (w - 0.069), 0.676, 0.047, 0.099, 0.282, "wine")
        bar((fw, s * 0.946, 0.92), (fw - 0.36, s * 0.846, 1.471), 0.072, 0.051, "trim")
        if hero:
            flag(a - 0.408, w * 0.94 * s, s, "wine" if s < 0 else "car")
    # raked laminated windshield
    panel(
        [
            (fw, -0.936, 0.922),
            (fw, 0.936, 0.922),
            (fw - 0.36, 0.845, 1.458),
            (fw - 0.36, -0.845, 1.458),
        ],
        "windows" if not roof else "paneB",
    )
    tube((fw - 0.36, -0.865, 1.461), (fw - 0.36, 0.865, 1.461), 0.03, "trim", 12)
    if roof:
        rounded((fw + rw) * 0.5, 0, 1.497, fw - rw - 0.54, 1.784, 0.078, 0.158, m)
        for s in [-1, 1]:
            panel(
                [
                    (rw, s * 0.935, 0.952),
                    (fw, s * 0.935, 0.952),
                    (fw - 0.35, s * 0.846, 1.467),
                    (rw + 0.328, s * 0.846, 1.467),
                ],
                "pane",
            )
            for x in [rw, 0, fw]:
                bar(
                    (x, s * 0.95, 0.942),
                    (x * 0.735, s * 0.851, 1.462),
                    0.067,
                    0.064,
                    "trim",
                )
        panel(
            [
                (rw, -0.94, 0.92),
                (rw, 0.94, 0.92),
                (rw + 0.313, 0.847, 1.469),
                (rw + 0.313, -0.847, 1.469),
            ],
            "paneC",
        )
    else:
        box(fw - 0.08, 0, 0.898, 0.229, 1.827, 0.157, "seat")
        for x in [
            0.648 if hero else 0.568,
            -1.188 if hero else -0.984 if style == 1 else -0.793,
        ]:
            bench(x, 0, 1.734, 0, "fabricB" if hero else "seat", hero)
        torus((fw - 0.433, 0.44, 0.919), 0.191, 0.017, "black", 24, 8, "X")
        tube((fw - 0.433, 0.44, 0.919), (fw - 0.038, 0.438, 0.78), 0.025, "hub")
        if style <= 1:
            for s in [-1, 1]:
                bench(
                    -0.305 if hero else -0.214,
                    s * 0.406,
                    0.634,
                    -0.1,
                    "fabric" if hero else "seat",
                    detailed,
                )
        if hero:
            for s in [-1, 1]:
                x = 0.356
                y = 0.895 * s
                bar((x, y, 0.932), (x, y, 1.432), 0.074, 0.049, "trim")
                bar((x + 0.025, y, 0.98), (x + 0.025, y, 1.391), 0.077, 0.051, "fabric")
                # fold handles and running boards
                box(-2.655, s * 0.502, 0.949, 0.34, 0.058, 0.036, "trim")
                bar(
                    (-a - 0.05, s * 0.58, 0.421),
                    (-a - 0.05, s * 0.58, 0.782),
                    0.034,
                    0.034,
                    "trim",
                )
                box(-a + 0.055, s * 0.649, 0.293, 0.176, 0.38, 0.04, "metal")
            tube((0.36, -0.91, 1.434), (0.36, 0.91, 1.434), 0.04, "metal", 14)
            tube((0.357, -0.829, 1.397), (0.357, 0.829, 1.397), 0.022, "fabric")
            for j in range(6):
                ell(
                    -0.204,
                    0.474 + 0.129 * cos(j * 1.7),
                    0.953 + 0.065 * sin(2.72 * j),
                    0.069,
                    0.07,
                    0.062,
                    "gold" if j % 2 else "cream",
                    9,
                    5,
                )


# Seat position fixed to a 4-ft nominal cranial reference, with no animated anatomy.
yaw = atan(slope(0)) + pi
pitch = atan(0.0554)
spin = rz(yaw) @ ry(atan(0.0734 * cos(yaw - pi))) @ rx(atan(0.0734 * sin(yaw - pi)))
hx = -1.188 + (0.549 + 0.025) * sin(0.27) + 0.025 * cos(0.27) + 0.094 * sin(0.54)
hy = -0.521
o = -(spin @ V((hx, hy, 0)))
C0 = (o.x, o.y, road(o.x) - 0.005)
print("Vehicle", C0, hx, hy, flush=True)
with at(C0, r=spin):
    g("10 Lincoln / X100 body • 6.40 m")
    sedan(0, "car", False, True)
    g("11 Occupants / Right rear • static scale proxy")
    seated(
        (-1.188, hy, 0.569),
        "formal",
        "suit",
        0.03,
        0.27,
        "fold",
        True,
        0,
        "skin3",
        "hair",
    )
    g("11 Occupants / Other five seats")
    seated(
        (-1.188, 0.426, 0.534),
        "rose",
        "pink",
        -0.93,
        0.223,
        "reach",
        True,
        -0.31,
        "skin3",
        "walnut",
    )
    seated(
        (-0.281, -0.423, 0.437),
        "formal",
        "charcoal",
        0.46,
        0.28,
        "lap",
        True,
        0.11,
        "skin2",
        "brown",
    )
    seated(
        (-0.293, 0.406, 0.436),
        "gold",
        "gold",
        -0.39,
        0.165,
        "lap",
        True,
        -0.18,
        "skin3",
        "cream",
    )
    seated(
        (0.688, 0.444, 0.532),
        "formal",
        "charcoal",
        -1.06,
        0.097,
        "steer",
        True,
        0,
        "skin",
        "mud",
    )
    seated(
        (0.683, -0.436, 0.532),
        "formal",
        "smoke",
        0.15,
        0.042,
        "lap",
        True,
        0,
        "skin3",
        "hair",
    )


def locate(dist, side=0):
    if dist >= 64:
        f = min(pi / 2, (dist - 64) / 11.74)
        return (
            56.2 + 11.74 * sin(f),
            20.65 + 11.74 * cos(f) - max(0, dist - 64 - 11.74 * pi / 2),
            GH + 0.246,
        ), rz(pi - f)
    x = C0[0]
    q = int(abs(dist) * 4) + 1
    for j in range(q):
        x += dist / q / hypot(1, slope(x))
    u = atan(slope(x))
    y = elm(x) + C0[1] - elm(C0[0])
    xx = x - sin(u) * side
    dz = road(xx + 0.5) - road(xx - 0.5)
    return (xx, y + cos(u) * side, road(xx) - 0.005), rz(u + pi) @ ry(
        atan(dz * cos(u))
    ) @ rx(atan(dz * sin(u)))


g("12 Motorcade / Security follow-up Cadillac")
pt, ro = locate(8.8)
with at(pt, r=ro):
    sedan(1, "car2", False, True)
    for i, x in enumerate([0.56, -0.19, -0.972]):
        for s in [-1, 1]:
            seated(
                (x, s * 0.427, 0.52 - 0.08 * (i == 1)),
                coat=rng.choice(["suit", "smoke", "charcoal"]),
                turn=s * 0.25,
                pose="steer" if i == 0 and s > 0 else "lap",
                detail=False,
            )
    for s in [-1, 1]:
        for x in [-0.88, 0.39]:
            standing((x, s * 1.12, 0.315), -0.17 * s, "formal", "suit", "down")
g("12 Motorcade / Lead car, VP party and support")
for i, (dist, roof, m) in enumerate(
    [
        (-28, 1, "car4"),
        (19, 0, "car3"),
        (28, 1, "car2"),
        (37, 1, "car4"),
        (46, 0, "car7"),
        (55, 1, "car3"),
        (64, 1, "car2"),
        (73, 1, "car9"),
    ]
):
    pt, ro = locate(dist)
    with at(pt, r=ro):
        sedan(2, m, roof)
        if not roof:
            for x in [0.556, -0.79]:
                for s in [-1, 1]:
                    seated(
                        (x, s * 0.45, 0.535),
                        coat=rng.choice(["smoke", "suit", "violet"]),
                        detail=False,
                    )


# period motorcycle escorts, paired to each side
def bike():
    for x in [-0.758, 0.758]:
        wheels(x, 0, 0.315, True)
        for s in [-1, 1]:
            tube(
                (x, s * 0.116, 0.321),
                (0.385 if x > 0 else -0.332, s * 0.12, 0.792),
                0.037,
                "metal",
            )
        pipe(
            [
                (x + 0.334 * cos(t), 0, 0.315 + 0.334 * sin(t))
                for t in [i * 0.178 for i in range(1, 18)]
            ],
            0.074,
            "car2",
            8,
        )
    bar((-0.758, 0, 0.32), (0.235, 0, 0.33), 0.209, 0.088, "metal")
    rounded(-0.21, 0, 0.779, 0.68, 0.366, 0.106, 0.135, "rubber")
    ell(0.222, 0, 0.67, 0.284, 0.169, 0.19, "car2")
    for i in [-1, 1]:
        for j in [-1, 1]:
            tube(
                (-0.05, i * 0.064, 0.339),
                (j * 0.129, i * 0.064, 0.592),
                0.093,
                "metal",
                9,
            )
        rounded(-0.707, i * 0.242, 0.477, 0.51, 0.237, 0.4, 0.069, "car3")
        box(-0.714, i * 0.244, 0.54, 0.51, 0.246, 0.056, "black")
        tube((-0.79, i * 0.221, 0.18), (0.28, i * 0.221, 0.186), 0.055, "metal")
        tube((0.536, i * 0.206, 0.819), (0.672, i * 0.206, 0.819), 0.087, "wine")
        bar((0.48, 0, 0.976), (0.181, i * 0.393, 1.063), 0.049, 0.052, "metal")
    panel(
        [
            (0.664, -0.32, 0.788),
            (0.664, 0.32, 0.788),
            (0.489, 0.295, 1.463),
            (0.489, -0.295, 1.463),
        ],
        "windows",
    )
    tube((0.468, 0, 0.859), (0.707, 0, 0.859), 0.137, "trim")
    tube((0.707, 0, 0.859), (0.725, 0, 0.859), 0.115, "beam")
    for s in [-1, 1]:
        limb(
            (-0.225, s * 0.128, 0.884), (0.078, s * 0.239, 0.607), 0.098, 0.078, "navy"
        )
        limb((0.078, s * 0.239, 0.607), (0.01, s * 0.272, 0.266), 0.071, 0.053, "black")
        ell(0.055, s * 0.278, 0.243, 0.143, 0.056, 0.047, "black")
    with at((-0.224, 0, 0.806)):
        bust("officer", "navy", "skin", "brown", 0.12, 0, "steer", False)


g("12 Motorcade / Four rear escorts")
for d, r in [(3.35, 2.55), (5.49, 3.91), (3.93, -2.5), (6.18, -3.85)]:
    p, m = locate(d, r)
    with at(p, r=m):
        bike()
g("12 Motorcade / Advance escort")
for d, r in [(-37, -2.7), (-36.8, 0.12), (-38.4, 3.1), (-45, 1.8)]:
    p, m = locate(d, r)
    with at(p, r=m):
        bike()
g("13 Crowd / Approximate spectator distribution")
for a, b, n, side in [
    (-22, -17, 4, 1),
    (-4, 2, 2, -1),
    (8, 17, 5, -1),
    (22, 49, 21, 1),
    (29, 49, 10, -1),
    (34, 51, 9, 1),
]:
    for j in range(n):
        x = lerp((j + rhs(0.18, 0.82)) / n, a, b)
        y = elm(x) + side * (span(x) + rhs(0.63, 2.1))
        z = green(x, y) if side == 1 else road(x) + 0.14
        typ = rng.choice(["formal", "lady", "hat", "formal"])
        coat = rng.choice(
            [
                "navy",
                "smoke",
                "charcoal",
                "sand",
                "violet",
                "blue",
                "red",
                "cream",
                "brown",
                "steel",
            ]
        )
        standing(
            (x, y, z),
            atan2(-y, -x) + rhs(-0.42, 0.42),
            typ,
            coat,
            "camera" if j % 9 == 4 else "down",
            rhs(0.91, 1.067),
        )
for j in range(25):
    x = rhs(56, 59)
    y = rhs(-31, 21)
    standing(
        (x, y, GH + 0.39),
        pi + 0.35,
        "formal",
        rng.choice(["navy", "suit", "tan", "violet", "blue"]),
        "down",
        rhs(0.92, 1.05),
    )
g("13 Crowd / Observers on pedestal")
standing((*Z[:2], 12 * ft), atan2(-Z[1], -Z[0]), "formal", "brown", "camera", 0.983)
standing((Z[0] - 0.244, Z[1] + 0.38, 12 * ft), -0.87, "lady", "cream", "down", 0.925)
g("14 Background / Parked vehicles")
for yy in [38, 53, 68, 84]:
    for xx in range(-50, -1, 3):
        if (
            rng.random() < 0.48
            or xx < -41 + (yy - 38) * 0.62
            or any(
                hypot(xx + 1.5 - u, yy - v) < 4
                for u, v in [(-8, 61), (-18, 65), (-39, 85), (-2, 90), (-49, 35)]
            )
        ):
            continue
        with at((xx + 1.5, yy, 3.71), pi / 2 + rhs(-0.036, 0.036)):
            m = rng.choice(
                [
                    "car2",
                    "car3",
                    "car4",
                    "car5",
                    "car6",
                    "car7",
                    "car8",
                    "car9",
                    "car10",
                ]
            )
            rounded(0, 0, 0.631, 5.13, 1.9, 0.641, 0.24, m, 2)
            rounded(-0.15, 0, 1.158, 2.78, 1.664, 0.549, 0.185, "paneC", 2)
            rounded(-0.19, 0, 1.458, 2.56, 1.732, 0.081, 0.24, m, 2)
            for j in [-1, 1]:
                box(2.562 * j, 0, 0.421, 0.106, 1.859, 0.146, "trim")
                for k in [-1, 1]:
                    tube(
                        (j * 1.539, k * 0.844, 0.322),
                        (j * 1.539, k * 0.966, 0.322),
                        0.322,
                        "rubber",
                        12,
                    )
