# Dignitaries, utilities, photo cars, buses. Locations below are grid blocking only.
g("12 Motorcade / Houston continuation • illustrative")
for j, d in enumerate([82, 91, 100, 109, 118, 127, 136, 145, 154, 164, 178, 192]):
    p, r = locate(d)
    with at(p, r=r):
        m = [
            "car8",
            "car4",
            "car7",
            "car3",
            "car5",
            "car2",
            "car8",
            "car4",
            "car3",
            "car3",
            "car3",
            "car3",
        ][j]
        if j < 9:
            rounded(0, 0, 0.594, 5.38, 1.954, 0.664, 0.214, m, 3)
            rounded(-0.2, 0, 1.137, 2.99, 1.68, 0.565, 0.17, "paneC", 3)
            rounded(-0.23, 0, 1.46, 2.81, 1.71, 0.071, 0.16, m)
            for v in [-1, 1]:
                box(2.684 * v, 0, 0.414, 0.127, 1.888, 0.125, "metal")
                for k in [-1, 1]:
                    tube(
                        (v * 1.6, k * 0.77, 0.337),
                        (v * 1.6, k * 0.989, 0.337),
                        0.34,
                        "rubber",
                        16,
                    )
                    tube(
                        (v * 1.6, k * 0.98, 0.337),
                        (v * 1.6, k * 1.004, 0.337),
                        0.218,
                        "trim",
                        16,
                    )
                    box(
                        v * 2.674,
                        k * 0.731,
                        0.716,
                        0.126,
                        0.336,
                        0.178,
                        "beam" if v > 0 else "wine",
                    )
                    box(-0.159, k * 0.855, 1.15, 0.083, 0.066, 0.563, "trim")
        else:
            rounded(0, 0, 1.774, 10.9, 2.43, 2.761, 0.36, "metal")
            rounded(0, 0, 2.47, 10.84, 2.458, 0.988, 0.29, "paneC")
            rounded(0, 0, 3.089, 10.94, 2.462, 0.356, 0.325, "pearl")
            for k in [-1, 1]:
                for n in range(12):
                    box(-4.94 + 0.918 * n, k * 1.232, 2.44, 0.076, 0.111, 1.048, "trim")
                box(0, k * 1.221, 1.683, 10.67, 0.045, 0.41, "car9")
                for n in [-1, 1]:
                    tube(
                        (n * 3.435, k * 0.932, 0.49),
                        (n * 3.435, k * 1.25, 0.49),
                        0.485,
                        "rubber",
                        18,
                    )
                    tube(
                        (n * 3.435, k * 1.24, 0.49),
                        (n * 3.435, k * 1.268, 0.49),
                        0.291,
                        "hub",
                        18,
                    )
                box(5.43 * k, 0, 0.472, 0.178, 2.324, 0.219, "trim")
# The assumed 1964 line, 1979 printed center, and the reconstruction at a shared datum are distinct.
g("15 Evidence / CE 884 reference • hidden")
tube(TT, W, 0.067, "teal", 12)
ell(*W, 0.23, 0.23, 0.23, "teal", 12, 8)
g("15 Evidence / HSCA published facade circle • hidden")
H = (D[0] - 11 * ft, D[1] - 0.67, SILL + 15 * ft)
torus(H, 23 * ft, 0.098, "orange", 100, 8)
ell(*H, 0.26, 0.26, 0.26, "orange", 12, 8)
g("15 Evidence / HSCA orientation with shared origin • hidden")
r = D[1] / cos(N + radians(29))
point = (r * sin(N + radians(29)), D[1], HH + r * tan(radians(16)))
tube(TT, point, 0.049, "lemon", 12)
ell(point[0], point[1] - 0.715, point[2], 0.235, 0.235, 0.235, "lemon")
# auxiliary set-out points
for label, x in [
    ("P01 Seat datum", TT),
    ("P02 Southeast corner", (D[0], D[1], GH)),
    ("P03 West sill", (W[0], W[1], SILL)),
    ("P04 Observation point", Z),
    ("P05 Published facade center", H),
    ("P06 Shared-datum orientation", point),
]:
    ob = bpy.data.objects.new(label, None)
    ob.empty_display_size = 0.23
    ob.location = x
    col = bpy.data.collections.get("00 Survey controls")
    if col == None:
        col = bpy.data.collections.new("00 Survey controls")
        scene.collection.children.link(col)
    col.objects.link(ob)
print("CENTRE", H, point, flush=True)
