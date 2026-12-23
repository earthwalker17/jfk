"""Dealey Plaza historical film registration experiment. Run with Python + numpy + opencv-python-headless.
Coordinates are zero-based. x is positive to image right (the front of the limousine).
Numerical precision in the CSV is for reproduction only. No world-length calibration.
"""

import csv, itertools, json, os, sys
from pathlib import Path
import numpy as np
import cv2 as cv

BASE = Path.cwd()

P = Path("tables")
P.mkdir(exist_ok=True)
cv.setNumThreads(2)


def rows(name, fields, data):
    with (P / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(fields.split())
        for r in data:
            w.writerow(
                [
                    round(float(x), 5) if isinstance(x, (float, np.floating)) else x
                    for x in r
                ]
            )


def corr(a, b, roi, guess=(0, 0), pad=(220, 125)):
    # Integer-peak normalized cross-correlation with a three-point subpixel interpolation.
    x0, y0, x1, y1 = roi
    x = max(0, x0 + round(guess[0]) - pad[0])
    y = max(0, y0 + round(guess[1]) - pad[1])
    ar = b[y : y1 + round(guess[1]) + pad[1], x : x1 + round(guess[0]) + pad[0]]
    m = cv.matchTemplate(ar, a[y0:y1, x0:x1], cv.TM_CCOEFF_NORMED)
    _, mx, _, (u, v) = cv.minMaxLoc(m)

    def off(l, c, r):
        return 0.5 * (l - r) / (l - 2 * c + r) if l + r != 2 * c else 0

    ox = off(m[v, u - 1], mx, m[v, u + 1]) if u != 0 and u != m.shape[1] - 1 else 0
    oy = off(m[v - 1, u], mx, m[v + 1, u]) if v != 0 and v != m.shape[0] - 1 else 0
    return np.array([x + u + ox - x0, y + v + oy - y0, mx])


def reg(b, d):
    return cv.warpAffine(
        b, np.float32([[1, 0, -d[0]], [0, 1, -d[1]]]), (b.shape[1], b.shape[0])
    )


def edge(a, y, ch, sigma, x0=1055, x1=1169, dy=3):
    line = a[y - dy : y + dy + 1, x0 - 24 : x1 + 24, ch].mean(axis=0)
    t = cv.GaussianBlur(line.reshape(1, -1), (0, 0), sigma).reshape(-1)
    score = -np.gradient(t)[24:-24]
    k = int(np.argmax(score))
    return x0 + k, float(score[k])


def anchors(r, b):
    front = corr(r, b, (1515, 72, 1635, 245))
    rear = corr(r, b, (923, 168, 1070, 282), front[:2], (50, 36))
    wind = corr(r, b, (1745, 75, 1820, 215), front[:2], (50, 36))
    return front, rear, wind


def stills():
    a = {z: cv.imread(f"input/band{z}.png") for z in range(306, 322)}
    # 322-323 are in the download, but outside the registration span.
    src = a[312]
    res = []
    cross = []
    whole = {}
    details = {}
    for z, b in a.items():
        f, r, w = anchors(src, b)
        # Interpolate translations across x between the front partition and the seat.
        # w is kept out of the estimate, for an independent car check.
        d = 0.6 * r[:2] + 0.4 * f[:2]
        u = reg(b, d)
        x, gr = edge(u, 190, 2, 4)
        res.append(
            [
                z,
                1000 * (z - 312) / 18.3,
                *f,
                *r,
                *w,
                *d,
                x,
                x + d[0],
                gr,
                "core" if 310 <= z <= 317 else "context",
            ]
        )
        # Simultaneous changes to anchor choice, row, color plane and horizontal smoothing.
        v = []
        for weight in (0, 0.60, 1):
            t = reg(b, weight * r[:2] + (1 - weight) * f[:2])
            for y, ch, s in itertools.product([187, 190, 193], [1, 2], [3, 4, 6]):
                xe, ge = edge(t, y, ch, s)
                v.append(xe)
                cross.append([z, weight, y, "BGR"[ch], s, xe, ge])
        whole[z] = np.array(v)
        details[z] = dict(
            x=x, dx=d[0], dy=d[1], f=f.tolist(), r=r.tolist(), w=w.tolist()
        )
    # Secondary threshold estimator on the two key frames, independent of the gradient filter.
    vals = []
    for z in (312, 313):
        h = details[z]
        u = reg(a[z], [h["dx"], h["dy"]])
        line = u[187:194, 1090:1170, 2].mean(axis=0)
        vals.append(
            [
                1090 + int(np.flatnonzero((line[:-1] >= q) & (line[1:] < q))[0]) + 1
                for q in range(60, 181, 20)
            ]
        )
    rows(
        "threshold.csv",
        "level x312 x313 diff",
        [[q, p0, p1, p1 - p0] for q, p0, p1 in zip(range(60, 181, 20), *vals)],
    )
    pairs = [
        [306, 312],
        [309, 310],
        [310, 311],
        [311, 312],
        [312, 313],
        [313, 314],
        [314, 315],
        [315, 316],
        [316, 317],
        [313, 317],
        [312, 317],
        [312, 320],
    ]
    tests = []
    for i, j in pairs:
        dif = whole[j] - whole[i]
        tests.append(
            [
                i,
                j,
                details[j]["x"] - details[i]["x"],
                np.min(dif),
                np.median(dif),
                np.max(dif),
                sum(dif > 0),
                sum(dif == 0),
                sum(dif < 0),
            ]
        )
    rows(
        "registration.csv",
        "Z t_ms front_x front_y front_r rear_x rear_y rear_r check_x check_y check_r dx dy edge_x edge_raw_x slope window",
        res,
    )
    rows("settings.csv", "Z weight_rear row channel sigma edge_x slope", cross)
    rows(
        "changes.csv",
        "from_Z to_Z nominal min median max positive zero negative",
        tests,
    )
    rows(
        "trajectory.csv",
        "Z nominal min median max",
        [
            [
                z,
                details[z]["x"] - details[312]["x"],
                int(min(v - whole[312])),
                np.median(v - whole[312]),
                int(max(v - whole[312])),
            ]
            for z, v in whole.items()
        ],
    )
    print("Changes", tests)
    # No actual motion in this control. Use known translation and a finite, centered line blur.
    # This does not model shutter phase, depth, local lighting changes, moving edges or rotation.
    null = []
    for length, tilt in itertools.product([1, 9, 17, 25, 33], [-0.15, 0, 0.15]):
        k = np.zeros((39, 39), np.float32)
        for i in range(-(length // 2), 1 + length // 2):
            k[19 + round(i * tilt), 19 + i] = 1 / length
        b = reg(cv.filter2D(src, -1, k), [90, -32])
        f, r, w = anchors(src, b)
        d = 0.6 * r[:2] + 0.4 * f[:2]
        x, g = edge(reg(b, d), 190, 2, 4)
        null.append([length, tilt, *d, x - details[312]["x"], g])
    rows("null.csv", "blur_px slope dx dy apparent_change edge_strength", null)
    print("Centered blur control, px:", [q[4] for q in null])
    return details


def film():
    video = BASE / "input" / "87.38_50mbps.mp4"
    if video.exists():
        cap = cv.VideoCapture(str(video))
        cap.set(cv.CAP_PROP_POS_FRAMES, 478)
        a, b = cap.read()[1], cap.read()[1]
        cap.release()
    else:
        a, b = [cv.imread("input/mp%d.png" % i) for i in (478, 479)]
    assert a is not None and b is not None
    f = corr(a, b, (1320, 823, 1499, 1050), pad=(195, 100))
    r = corr(a, b, (560, 925, 728, 1070), pad=(195, 100))
    table = []
    for weight in (0, 0.6, 1):
        d = weight * r[:2] + (1 - weight) * f[:2]
        t = reg(b, d)
        for y, ch, s in itertools.product([966, 970, 974], [1, 2], [4, 5, 7]):
            x1, g1 = edge(a, y, ch, s, 760, 912, 4)
            x2, g2 = edge(t, y, ch, s, 760, 912, 4)
            table.append([weight, y, "BGR"[ch], s, *d, x1, x2, x2 - x1, *f, *r])
    rows(
        "film.csv",
        "weight_rear row channel sigma dx dy x_478 x_479 diff front_x front_y front_r rear_x rear_y rear_r",
        table,
    )
    v = [q[8] for q in table]
    print(
        "16 mm:", [q[:9] for q in table if q[:4] == [0.6, 970, "R", 5]], min(v), max(v)
    )
    return [[min(v), max(v)], next(q[8] for q in table if q[:4] == [0.6, 970, "R", 5])]


if __name__ == "__main__":
    data = stills()
    movie = film()
    (P / "data.json").write_text(
        json.dumps({"stills": data, "film": movie}, ensure_ascii=False, indent=2),
        encoding="utf8",
    )
