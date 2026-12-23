"""Directional consistency and impulse sensitivity. Angles are bearings FROM the car
TOWARD a potential origin unless explicitly projected onto the image. This is a
historical reconstruction, not a ballistic targeting tool or a likelihood model."""

import math, itertools, os, json, csv
from pathlib import Path
from math import sin, cos, radians as rad, degrees as deg, atan2, hypot, acos

P = Path("tables")
P.mkdir(exist_ok=True)


def save(name, head, data):
    with open(P / name, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head.split())
        for r in data:
            w.writerow([round(q, 6) if type(q) == float else q for q in r])


# Figure 12, BBN report, HSCA VIII p.81. Projected cropped PDF space:
# page 49, 5 px/pt, clip (66,59,360,270) in PyMuPDF; +x right, +y down.
T = (693, 662)  # center, test target 3
D = (1170, 203)  # SE corner, used as a proxy for the nearby window
Z = (571, 537)  # estimated pedestal tip
K = (475, 598)  # fence turn
W = (148, 678)  # west end, for local alignment of the fence


def grid(p, c=T):
    return deg(atan2(p[0] - c[0], c[1] - p[1])) % 360


def dist(p, c=T):
    return hypot(p[0] - c[0], p[1] - c[1])


N = grid((218, 103), (190, 207))


def az(p, c=T, n=N):
    return (grid(p, c) - n) % 360


def diff(a, b):
    return abs((a - b + 180) % 360 - 180)


def angle(a, e, b, f):
    dot = cos(rad(e)) * cos(rad(f)) * cos(rad(a - b)) + sin(rad(e)) * sin(rad(f))
    return deg(acos(max(-1, min(1, dot))))


hs_az = 29.0
hs_el = 16.0
wc_el = 15 + 21 / 60
span = 265.3 * cos(rad(wc_el))
pxft = dist(D) / span


def fence(k=K, ft=8):
    return tuple(v + (w - v) * ft * pxft / dist(W, k) for v, w in zip(k, W))


F = fence()
meta = dict(
    origin=T,
    corner=D,
    camera=Z,
    fence=K,
    tick=F,
    north=N,
    px_per_ft=pxft,
    az_D=az(D),
    az_F=az(F),
    az_K=az(K),
    az_Z=az(Z),
    az_W=az(W),
    cam_dist_ft=dist(Z) / pxft,
    psi_D=diff(az(D), hs_az),
    psi_F=diff(az(F), hs_az),
    psi_rev=diff(az(F), hs_az + 180),
    cmp_D=angle(az(D), wc_el, hs_az, hs_el),
    az_H=hs_az,
    el_H=hs_el,
    cam_el=deg(atan2(13, dist(Z) / pxft)),
)
st = []


def gridpts(p, m):
    return [(p[0] + i, p[1] + j) for i, j in itertools.product([-m, 0, m], repeat=2)]


# Deterministic stress test. No random draws, no confidence intervals.
for t, k, ft, n in itertools.product(
    gridpts(T, 18), gridpts(K, 10), [3, 8, 13], [N - 2, N, N + 2]
):
    g = az(fence(k, ft), t, n)
    st.append([*t, *k, ft, n, g, diff(g, hs_az), diff(g, hs_az + 180)])
save("map_grid.csv", "t_x t_y k_x k_y fence_ft grid_north bearing gap reversed_gap", st)
for ind, key in [(6, "fbounds"), (7, "gbounds"), (8, "revbounds")]:
    meta[key] = [min(a[ind] for a in st), max(a[ind] for a in st)]
meta["n_map"] = len(st)
# 3-D comparison with unknown fence height swept over the upper hemisphere.
elevation = [[e, angle(az(F), e, hs_az, hs_el)] for e in range(91)]
save("angle3d.csv", "candidate_elevation three_d_separation", elevation)
meta["min3d"] = min(q[-1] for q in elevation)
# Nalli 2018 Table 4 impulses and Table 2 anthropometric ratios. A free-mass
# demonstration. No assumption that the silhouette tracks a center of mass.
I = [4.215, 4.479, 4.719, 4.934]
M = [77.1 * f for f in [0.055, 0.061, 0.067]]
dx = []
for J, m, phase, fps in itertools.product(
    I, M, [0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [18.0, 18.3, 18.5]
):
    x = 1000 * J / m * phase / fps
    dx.append([J, m, phase, fps, x])
save("impulse.csv", "impulse_Ns mass_kg exposure_fraction fps free_motion_mm", dx)
meta["dx"] = [min(v[-1] for v in dx), max(v[-1] for v in dx)]
# Momentum leaving the system opposite to the net recoil. Sign demonstration
# only. Time of ejection, air entrainment and spray orientation are unknown.
spr = []
for j, m, v, theta in itertools.product(
    I, [0.21, 0.42, 0.63], [30, 32, 34, 36], [40, 50, 60, 70, 80]
):
    P_out = m * v * cos(rad(theta))
    spr.append([j, m, v, theta, P_out, j - P_out])
save(
    "recoil.csv",
    "impulse_Ns expelled_kg speed_m_s angle_deg longitudinal_out_Ns net_Ns",
    spr,
)
meta["recoil"] = [min(q[-1] for q in spr), max(q[-1] for q in spr)]
meta["mid"] = [[t, 4.719 - 0.42 * 32 * cos(rad(t))] for t in (60, 80)]
meta["total_momentum"] = 0.0105 * 557
meta["width_at_80m_for_5deg_half_angle"] = 2 * 80.0 * math.tan(rad(5))
meta["gap_time_ms"] = [1000 / 18.5, 1000 / 18]
meta["az_camera_right"] = (az(Z) + 270) % 360
# Unit impulse direction on the horizontal image axis. A direction alone cannot
# determine an impulse magnitude, timing, depth component or range.
meta["projH"] = cos(rad(hs_az + 180 - meta["az_camera_right"])) * cos(rad(hs_el))
meta["projF_flat"] = cos(rad(az(F) + 180 - meta["az_camera_right"]))
(P / "geometry.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf8"
)
print(json.dumps(meta, indent=1))
