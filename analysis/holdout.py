"""Check a two-frame reading by leaving car landmarks out in turn.
Use reproduce.py --images with locally authorized data. No interpolated frames.
"""

from pathlib import Path
import numpy as np, csv, cv2 as c, sys

base = Path.cwd()
inp = Path(sys.argv[1]) if len(sys.argv) > 1 else base / "input"
a, b = [c.imread(str(inp / f"band{z}.png")) for z in [312, 313]]
ref = [
    ("rear_mount", 628, 147, 709, 249),
    ("deck", 752, 238, 822, 289),
    ("seat_trim", 928, 195, 1036, 287),
    ("seat_corner", 1002, 174, 1106, 254),
    ("bar_top", 1514, 62, 1634, 167),
    ("bar_base", 1520, 179, 1613, 274),
    ("windshield", 1737, 58, 1826, 211),
]


def match(u, v, box, guess=(-90, 31)):
    l, t, r, d = box
    x, y = l + int(round(guess[0])) - 25, t + int(round(guess[1])) - 21
    h = c.matchTemplate(
        v[y : y + 42 + d - t, x : x + 50 + r - l], u[t:d, l:r], c.TM_CCOEFF_NORMED
    )
    _, s, _, (i, j) = c.minMaxLoc(h)

    def off(a, b, d):
        return (a - d) * 0.5 / (a - 2 * b + d)

    return np.array(
        [
            x + i - l + (off(h[j, i - 1], s, h[j, i + 1]) if 0 < i < 50 else 0),
            y + j - t + (off(h[j - 1, i], s, h[j + 1, i]) if 0 < j < 42 else 0),
        ]
    ), s


p = []
q = []
out = []
for name, l, t, r, d in ref:
    delta, score = match(a, b, (l, t, r, d))
    # back-register a patch centered on the correct position
    x, y = np.rint(delta).astype(int)
    rev, score2 = match(b, a, (l + x, t + y, r + x, d + y), -delta)
    p.append([(l + r) / 2, (t + d) / 2])
    q.append(delta)
    out.append([name, *p[-1], *delta, score, np.linalg.norm(rev + delta)])
print(
    "X, Y, DX, DY, NCC and reverse consistency",
    np.round(np.array([x[1:] for x in out]), 2),
)


def save(file, header, rows):
    with (base / file).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)


save("anchors.csv", "label x y dx dy NCC forward_reverse_gap", out)
p, q = np.array(p), np.array(q)


def predict(method, ii, X):
    u, v = p[ii], q[ii]
    if method == "shift":
        return np.median(v, axis=0)
    if method == "along":
        return (
            np.r_[1, X[0]]
            @ np.linalg.lstsq(np.c_[np.ones(len(ii)), u[:, 0]], v, rcond=None)[0]
        )
    if method == "affine":
        return (
            np.r_[1, X] @ np.linalg.lstsq(np.c_[np.ones(len(ii)), u], v, rcond=None)[0]
        )

    def H(x, y):
        return [[1, 0, x, -y], [0, 1, y, x]]

    return (
        np.array(H(*X))
        @ np.linalg.lstsq(np.vstack([H(*w) for w in u]), v.ravel(), rcond=None)[0]
    )


def edge(img, dx=0, dy=0):
    patch = c.getRectSubPix(img, (161, 7), (1130.0 + float(dx), 190.0 + float(dy)))[
        :, :, 2
    ].mean(0)
    return (
        1050
        + 40
        + np.argmin(
            np.gradient(c.GaussianBlur(patch[None, :], (0, 0), 4).ravel())[40:121]
        )
    )


rows = []
for method in ["shift", "along", "similarity", "affine"]:
    for k in [-1, *range(len(p))]:
        idx = [i for i in range(len(p)) if i != k]
        delta = predict(method, idx, [1131, 190])
        e = (predict(method, idx, p[k]) - q[k]) if k >= 0 else [np.nan, np.nan]
        rows.append(
            [
                method,
                "none" if k < 0 else ref[k][0],
                *delta,
                edge(a),
                edge(b, *delta),
                edge(b, *delta) - edge(a),
                *e,
            ]
        )
    print(method, np.round([v[2:] for v in rows[-8:]], 2))
save(
    "holdout.csv",
    "model omitted dx dy edge312 edge313 change heldout_dx_error heldout_dy_error",
    rows,
)
