"""Two landmark alignment versus Z312. Not a photogrammetric pose estimator.
Reference 1 is the junction of the far rear deck and seat. Reference 2 is the
upper windshield corner. Coordinate candidates are approximate readings.
"""

import itertools, cmath, math, csv, statistics, sys
from pathlib import Path

p = Path.cwd()
render = [646 + 421j, 1267 + 343j, 1089 + 335j, 744 + 440j]
scan = [1060 + 184j, 1757 + 77j, 1546 + 88j, 1131 + 190j]


def change(a, b, c, d):
    s = (d - c) / (b - a)
    return s, lambda z: c + (z - a) * s


def summary():
    s, f = change(render[0], render[1], scan[0], scan[1])
    rows = []
    for n, x, y in zip(["rear_far", "windshield", "bar", "hair"], render, scan):
        pred = f(x)
        d = pred - y
        rows.append(
            [
                n,
                x.real,
                x.imag,
                y.real,
                y.imag,
                pred.real,
                pred.imag,
                d.real,
                d.imag,
                abs(d),
            ]
        )
    print(rows, "scale", abs(s), "angular correction", math.degrees(cmath.phase(s)))
    with (p / "framecheck.csv").open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.writer(h)
        w.writerow(
            "point render_x render_y scan_x scan_y pred_x pred_y dx dy length".split()
        )
        w.writerows(rows)
    # vary both anchor points, holding the check features fixed; no probabilistic meaning
    ds = [complex(u, v) for u, v in itertools.product([-1, 0, 1], repeat=2)]
    out = []
    for aa, bb, cc, dd in itertools.product(ds, repeat=4):
        S, F = change(
            render[0] + aa * 6, render[1] + bb * 6, scan[0] + cc * 12, scan[1] + dd * 12
        )
        out.append([abs(F(x) - y) for x, y in zip(render[2:], scan[2:])])
    for name, v in zip(["bar", "hair"], zip(*out)):
        print(name, len(v), min(v), statistics.median(v), max(v))


if __name__ == "__main__":
    summary()
