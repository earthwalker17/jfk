"""Dimensional consistency and a deliberately non-identifying two-mass example.
Run with Python 3.11+/NumPy. No target optimization or probability inference.
Distances exported in metres unless column name says otherwise.
"""

import math, itertools, statistics, json, csv
import numpy as np
from pathlib import Path
from math import sin, cos, hypot, atan2, tan, sqrt, pi, radians as rad, degrees as deg

B = Path.cwd()


def write(name, header, vals):
    with open(B / (name + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
        c = csv.writer(f)
        c.writerow(header.split())
        c.writerows(vals)


# CE 884 Z313, West CD81, HSCA VI 123, 139–141.
ft = 0.3048
a0 = rad(15 + 21 / 60)
r0 = 265.3 * ft * cos(a0)
hh = 4 * ft
diff = (490.90 - 421.75) * ft
orig = 421.75 * ft - hh
offset = 30.48 / 14 - 0.585
P = 477**2 + 459**2
S = (477 * offset + sqrt((477 * offset) ** 2 + P * (r0 * r0 - offset**2))) / P
x, y = 477 * S, 459 * S
north = atan2(28, 104)
W = [x - offset, y, hh + r0 * tan(a0)]
H = [x - 11 * ft, y, hh + diff + 15 * ft]
phi = north + rad(29)
rr = y / cos(phi)
C = [rr * sin(phi), y, hh + rr * tan(rad(16))]
calc = {
    "slope_m_per_px": S,
    "sixth_sill_local_z": diff + hh,
    "corner": [x, y],
    "north_from_y_deg": deg(north),
    "ref": W,
    "published": H,
    "common": C,
    "CE884_horizontal_m": r0,
    "CE884_elev_R_ft": (W[2] + orig) / ft,
    "sill_ft": 490.9,
    "delta_from_sill_CE884_m": W[2] - hh - diff,
    "angular_change_keeping_distance_m": r0 * (tan(rad(16)) - tan(a0)),
    "shared_height_constant_range_m": r0 * tan(rad(16)) - diff,
    "common_height_above_sill_m": C[2] - hh - diff,
    "difference_published_to_common_m": H[2] - C[2],
    "z_offset_if_using_11ft_x_m": hypot(*H[:2]) * tan(rad(16)) - diff,
    "sensitivity_1_deg_m": rr * (tan(rad(17)) - tan(rad(16))),
    "published_radius_m": 23 * ft,
    "gap_w_to_pub_m": math.dist(W, H),
    "gap_w_to_shared_m": math.dist(W, C),
    "CE884_implied_azimuth": deg(atan2(*W[:2]) - north),
    "HSCA_map_Az": 29,
    "time_from_312_to_313_ms": 1000 / 18.3,
    "z255_313_mean_mps": (465.3 - 416.4) * ft * 18.3 / 58,
}
# What can be learned by allowing the two publications to have different origins?
rows = []
for hor_offset, inc, head_offset in itertools.product(
    [-2, 0, 2], [15, 16, 17], [-0.3, 0, 0.3]
):
    rows.append(
        [
            hor_offset,
            inc,
            head_offset,
            (rr + hor_offset) * tan(rad(inc)) - diff + head_offset,
        ]
    )
write(
    "datum_stress",
    "range_change_m inclination_deg height_change_m separation_from_sill_m",
    rows,
)
calc["stress_bounds_m"] = min(z[-1] for z in rows), max(z[-1] for z in rows)
# West 1963 cropped reference points in full 3064x2516 TIFF. 4+65.3 in CE884
# is interpolated on 1963 plan as a route proxy. Different surveys, unknown lane offset.
T = (1631 - 916j) * 0.347 + (1250 - 1252j) * 0.653
D = 2326 - 213j
k = complex(x, y) / (D - T)
tests = [
    ("D", D),
    ("station_proxy", T),
    ("lamp_1", 962 - 1307j),
    ("lamp_2", 1397 - 975j),
    ("lamp_3", 1756 - 690j),
    ("object_conc_post_not_identified", 1183 - 852j),
]
write(
    "plancheck",
    "name scan_x scan_y local_x local_y",
    [(n, z.real, -z.imag, (k * (z - T)).real, (k * (z - T)).imag) for n, z in tests],
)
calc["west_m_per_px"] = abs(k)
calc["west_scale_bar_ratio"] = abs(k) * 105 / (20 * ft)
# Camera proxy, no lens claimed.
calc["camera_m"] = [-122 * S, 125 * S, 17 * ft]
calc["view_depression_deg"] = deg(atan2(13 * ft, hypot(122, 125) * S))


# Small displacement linear system. x1 and x2 are perturbations about equilibrium.
# No anatomical claim. Values other than J, m1 scale are varied illustrative assumptions.
def trajectory(k, c, ret=0, lag=0.055, dt=0.0005, total=0.36):
    m1 = 4.7
    m2 = 35.0
    K = 2500.0
    C = 150.0
    J = 4.719
    state = np.array([0.0, 0.0, J / m1, 0.0])

    def dy(q):
        x, z, u, v = q
        F = k * (x - z) + c * (u - v)
        return np.array([u, v, -F / m1, (F - K * z - C * v) / m2])

    result = []
    for i in range(int(round(total / dt)) + 1):
        if i == round(lag / dt):
            state[2] -= ret / m1
        result.append([i * dt, *state])
        A = dy(state)
        Bv = dy(state + dt * 0.5 * A)
        Cv = dy(state + dt * 0.5 * Bv)
        D = dy(state + dt * Cv)
        state = state + dt * (A + 2 * Bv + 2 * Cv + D) / 6
    return np.array(result)


def extract(t):
    # Displacements in mm at nominal film time. Not in image pixels.
    ff = [0.0, 1.0 / 18.3, 2.0 / 18.3, 3.0 / 18.3, 4.0 / 18.3, 5.0 / 18.3]
    return np.interp(ff, t[:, 0], t[:, 1]) * 1000


cases = [(800.0, 56.0, 0.0), (2400.0, 55.0, 0.0), (800.0, 56.0, 4.0)]
series = []
results = []
for j, (a, b, c) in enumerate(cases):
    t = trajectory(a, b, c)
    t2 = trajectory(a, b, c, dt=0.00025)
    check = max(abs(t[:, 1] - t2[::2, 1])) * 1000
    calc["illustrative_" + str(j + 1)] = {
        "params": [a, b, c],
        "x_mm": extract(t).tolist(),
        "halfstep_max_error_mm": float(check),
    }
    series += [[j + 1, round(1000 * z[0], 3), *z[1:]] for z in t]
write("dynamics", "case t_ms x1_m x2_m v1_mps v2_mps", series)
for a, b, ret, lag in itertools.product(
    [500.0, 800.0, 1200.0, 1800.0, 2400.0],
    [25.0, 55.0, 90.0],
    [0.0, 2.0, 4.0],
    [0.035, 0.055, 0.075],
):
    if ret == 0 and lag != 0.055:
        continue
    t = trajectory(a, b, ret, lag)
    v = extract(t)
    results.append(
        [a, b, ret, lag, *v, np.max(t[:, 1]) * 1000, 1000 * t[np.argmax(t[:, 1]), 0]]
    )
write(
    "dynamics_grid",
    "k_N_m damping_Ns_m delayed_Ns delay_s x0_mm x1_mm x2_mm x3_mm x4_mm x5_mm peak_mm t_peak_ms",
    results,
)
calc["grid_count"] = len(results)
(B / "checks.json").write_text(json.dumps(calc, indent=2), encoding="utf-8")
print(json.dumps(calc, indent=1))
