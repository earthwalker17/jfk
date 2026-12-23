# Anatomical proxies. Seated geometry is deliberately static.
def limb(a, b, w, t, m, n=12):
    d = V(b) - V(a)
    with at(a, r=d.to_track_quat("Z", "Y").to_matrix().to_4x4()):
        h = d.length
        profile(
            [
                (0, 0, 0, w * 0.77, w * 0.76),
                (h * 0.09, 0, 0, w, w * 0.91),
                (h * 0.57, 0, 0, (w + t) * 0.5, (w + t) * 0.5),
                (h * 0.94, 0, 0, t, t),
                (h, 0, 0, t * 0.85, t * 0.85),
            ],
            m,
            n,
        )


def bust(
    mode="formal",
    coat="suit",
    skin="skin3",
    hair="hair",
    tilt=0.04,
    turn=0,
    pose="lap",
    detail=True,
):
    # pelvis datum is the top of the seat. Body faces +X.
    woman = mode in ["rose", "gold", "lady"]
    rose = mode == "rose"
    n = 20 if detail else 9
    w = 0.87 if woman else 1
    with at((0, 0, 0.025), r=ry(tilt)):
        profile(
            [
                (0, 0, 0, 0.12, 0.156 * w),
                (0.069, 0, 0, 0.145, 0.178 * w),
                (0.144, -0.014, 0, 0.12, 0.152 * w),
                (0.315, -0.015, 0, 0.135, 0.186 * w),
                (0.427, -0.02, 0, 0.125, 0.217 * w),
                (0.493, -0.021, 0, 0.096, 0.199 * w),
                (0.536, -0.007, 0, 0.076, 0.105),
            ],
            coat,
            n,
            0.69,
        )
        if detail:
            panel(
                [
                    (0.117, -0.098, 0.472),
                    (0.125, 0, 0.285),
                    (0.117, 0.098, 0.472),
                    (0.066, 0, 0.53),
                ],
                "pearl" if not woman else "pink2" if rose else "cream",
            )
            for side in [-1, 1]:
                # two lapels
                panel(
                    [
                        (0.117, side * 0.072, 0.495),
                        (0.125, side * 0.156, 0.435),
                        (0.125, side * 0.114, 0.4),
                        (0.134, side * 0.125, 0.39),
                        (0.13, 0.0, 0.245),
                    ],
                    "charcoal" if not woman else coat,
                )
                tube(
                    (0.063, side * 0.062, 0.516),
                    (0.124, side * 0.043, 0.439),
                    0.016,
                    "pearl",
                    8,
                    0.003,
                )
            if not woman:
                panel(
                    [
                        (0.123, -0.026, 0.476),
                        (0.146, -0.018, 0.441),
                        (0.143, -0.027, 0.31),
                        (0.146, 0, 0.272),
                        (0.143, 0.027, 0.31),
                        (0.146, 0.018, 0.441),
                        (0.123, 0.026, 0.476),
                    ],
                    "tie",
                )
            if rose:
                for z in [0.187, 0.283, 0.379]:
                    ell(0.131, 0, z, 0.012, 0.014, 0.014, "bronze", 8, 5)
                pipe(
                    [
                        (0.126, -0.15, 0.392),
                        (0.14, -0.074, 0.365),
                        (0.15, 0, 0.36),
                        (0.14, 0.074, 0.365),
                        (0.126, 0.15, 0.392),
                    ],
                    0.009,
                    "navy",
                )
        tube((0, 0, 0.466), (0.02, 0, 0.634), 0.061, skin, n, 0.055)
        with at(
            (0.026, 0, 0.549),
            r=rz(turn)
            @ ry(0.27 if pose == "fold" else (0.19 if pose == "reach" else 0.018)),
        ):
            profile(
                [
                    (0.004, 0.055, 0, 0.044, 0.05),
                    (0.037, 0.027, 0, 0.083, 0.071),
                    (0.089, 0.011, 0, 0.107, 0.085),
                    (0.162, 0.004, 0, 0.106, 0.087),
                    (0.205, -0.009, 0, 0.089, 0.079),
                    (0.236, -0.019, 0, 0.052, 0.047),
                ],
                skin,
                n,
            )
            if detail:
                for s in [-1, 1]:
                    ell(-0.003, s * 0.086, 0.101, 0.018, 0.014, 0.032, skin, 10, 7)
                    ell(0.104, s * 0.037, 0.113, 0.006, 0.016, 0.004, "brown", 10, 5)
                    pipe(
                        [
                            (0.107, s * 0.018, 0.132),
                            (0.101, s * 0.043, 0.137),
                            (0.093, s * 0.058, 0.13),
                        ],
                        0.0046,
                        hair,
                    )
                    if woman:
                        ell(-0.001, s * 0.09, 0.075, 0.008, 0.009, 0.008, "pearl")
                profile(
                    [
                        (0.068, 0.104, 0, 0.015, 0.018),
                        (0.079, 0.115, 0, 0.02, 0.017),
                        (0.112, 0.105, 0, 0.01, 0.01),
                        (0.135, 0.102, 0, 0.006, 0.008),
                    ],
                    skin,
                    9,
                )
                ell(0.111, 0, 0.045, 0.006, 0.027, 0.005, "lip", 10, 5)
            ell(-0.021, 0, 0.184, 0.113, 0.096, 0.077, hair, n, 9)
            ell(-0.069, 0, 0.136, 0.063, 0.087, 0.096, hair, n, 8)
            for s in [-1, 1]:
                ell(-0.024, 0.073 * s, 0.165, 0.078, 0.026, 0.047, hair, n, 6)
                if woman:
                    ell(-0.059, s * 0.062, 0.093, 0.097, 0.054, 0.111, hair, 12, 7)
            if detail and not woman:
                with at((0.035, 0, 0.215), 0.43):
                    ell(0, 0, 0, 0.067, 0.076, 0.032, hair, 14, 7)
                for j in range(6):
                    y = (j - 2.5) * 0.018
                    pipe(
                        [
                            (0.084, y, 0.202),
                            (0.053, y + 0.014, 0.237),
                            (-0.016, y + 0.014, 0.256),
                            (-0.072, y, 0.233),
                        ],
                        0.003,
                        "brown",
                        5,
                    )
            if rose:
                with at((-0.037, 0, 0.243), r=ry(-0.14)):
                    disk(0, 0, 0, 0.113, 0.073, "pink", 28, 0.106)
                    disk(0, 0, -0.026, 0.115, 0.014, "pink2", 28)
                    ell(-0.103, 0.024, -0.016, 0.019, 0.034, 0.027, "pink")
            if mode == "officer":
                ell(0, 0, 0.203, 0.122, 0.111, 0.083, "pearl")
                ell(0.094, 0, 0.172, 0.075, 0.104, 0.012, "black")
                disk(0, 0, 0.185, 0.112, 0.031, "navy")
            if mode == "hat":
                ell(0, 0, 0.2, 0.192, 0.169, 0.018, "ivory")
                disk(0, 0, 0.239, 0.11, 0.084, "ivory", 18, 0.091)
                disk(0, 0, 0.214, 0.111, 0.024, "walnut", 18)
        for s in [-1, 1]:
            h = s * w
            shoulder = (-0.018, h * 0.193, 0.418)
            elbow = (0.06, h * 0.217, 0.161)
            wrist = (0.266, h * 0.137, 0.087)
            if pose == "fold":
                elbow = (0.126, h * 0.209, 0.21)
                wrist = (0.171, h * 0.072, 0.438 if s == -1 else 0.394)
            if pose == "reach" and s == -1:
                elbow = (0.09, -0.276, 0.18)
                wrist = (0.126, -0.515, 0.285)
            if pose == "steer":
                elbow = (0.145, h * 0.232, 0.22)
                wrist = (0.36, h * 0.16, 0.325)
            if pose == "down":
                elbow = (0.017, h * 0.248, 0.132)
                wrist = (0.047, h * 0.23, -0.123)
            if pose == "bar":
                elbow = (0.07, h * 0.233, 0.148)
                wrist = (0.291, h * 0.17, 0.013)
            if pose == "camera":
                elbow = (0.119, h * 0.246, 0.322)
                wrist = (0.169, h * 0.078, 0.62)
            ell(*shoulder, 0.089, 0.076, 0.094, coat, 12, 7)
            limb(shoulder, elbow, 0.079, 0.057, coat, n)
            ell(*elbow, 0.055, 0.054, 0.061, coat, 10, 6)
            limb(elbow, wrist, 0.059, 0.042, coat, n)
            v = (V(wrist) - V(elbow)).normalized()
            tube(
                V(wrist) - v * 0.03,
                wrist,
                0.045,
                "pearl" if not rose else "navy",
                10,
                0.04,
            )
            ell(*(V(wrist) + v * 0.032), 0.037, 0.034, 0.048, skin, 9, 6)
            if detail:
                for k in range(4):
                    off = V((0.0, (k - 1.5) * 0.013, 0))
                    tube(
                        V(wrist) + v * 0.043 + off,
                        V(wrist) + v * (0.09 - abs(k - 1.5) * 0.007) + off,
                        0.008,
                        skin,
                        7,
                        0.007,
                    )
                ell(
                    *(V(wrist) + v * 0.041 + V((0.0, -s * 0.028, 0.005))),
                    0.019,
                    0.017,
                    0.024,
                    skin,
                    8,
                    5,
                )
        if pose == "camera":
            box(0.17, 0, 0.65, 0.116, 0.077, 0.09, "steel")
            tube((0.217, 0, 0.651), (0.261, 0, 0.651), 0.025, "black")


def seated(
    p,
    mode="formal",
    coat="suit",
    turn=0,
    tilt=0.058,
    pose="lap",
    detail=True,
    rot=0,
    skin="skin3",
    hair="hair",
):
    with at(p, rot):
        for s in [-1, 1]:
            thigh = (0.035, s * 0.096, 0.066)
            knee = (0.38, s * 0.116, 0.058)
            limb(thigh, knee, 0.086, 0.065, coat)
            ell(*knee, 0.065, 0.065, 0.073, coat, 9, 6)
            limb(knee, (0.465, s * 0.11, -0.252), 0.065, 0.043, coat)
            ell(0.51, s * 0.111, -0.258, 0.121, 0.055, 0.044, "black")
        bust(mode, coat, skin, hair, tilt, turn, pose, detail)


def standing(p, ang=0, kind="formal", coat="suit", pose="down", t=1):
    with at(p, r=rz(ang) @ M.Scale(t, 4)):
        for s in [-1, 1]:
            a = (0.03 * s, s * 0.122, 0.067)
            ell(*a, 0.144, 0.059, 0.065, "black", 9, 5)
            k = (0.036 * s, s * 0.11, 0.502)
            limb(a, k, 0.049, 0.078, coat, 8)
            limb(k, (0, s * 0.091, 0.95), 0.077, 0.093, coat, 9)
        if kind == "lady":
            disk(0, 0, 0.74, 0.227, 0.49, coat, 10, 0.169)
        with at((0, 0, 0.917)):
            bust(
                kind,
                coat,
                rng.choice(["skin", "skin2", "skin3", "skin4"]),
                rng.choice(["hair", "walnut", "brown", "cream", "black"]),
                0.04,
                0,
                pose,
                False,
            )
