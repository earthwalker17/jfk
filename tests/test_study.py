"""Checks independent of access to the historical footage."""

from collections import defaultdict
import csv
import json
import math
from pathlib import Path
import statistics
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHECKS = json.loads((DATA / "validation/checks.json").read_text(encoding="utf-8"))


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


class ResearchChecks(unittest.TestCase):
    def test_all_paired_settings(self):
        frames = defaultdict(dict)
        for r in rows("film/settings.csv"):
            key = tuple(r[k] for k in ("weight_rear", "row", "channel", "sigma"))
            frames[r["Z"]][key] = int(r["edge_x"])
        self.assertEqual(set(map(int, frames)), set(range(306, 322)))
        for r in rows("film/changes.csv"):
            a, b = frames[r["from_Z"]], frames[r["to_Z"]]
            self.assertEqual(len(a), 54)
            self.assertEqual(a.keys(), b.keys())
            diff = [b[k] - a[k] for k in a]
            self.assertEqual(
                (min(diff), statistics.median(diff), max(diff)),
                tuple(float(r[k]) for k in ("min", "median", "max")),
            )
            self.assertEqual(
                (sum(x > 0 for x in diff), diff.count(0), sum(x < 0 for x in diff)),
                tuple(int(r[k]) for k in ("positive", "zero", "negative")),
            )
        nominal = {r["Z"]: int(r["edge_x"]) for r in rows("film/registration.csv")}
        self.assertEqual(nominal["313"] - nominal["312"], 12)
        self.assertEqual(nominal["317"] - nominal["313"], -38)

    def test_leave_one_out(self):
        cases = [r for r in rows("validation/holdout.csv") if r["omitted"] != "none"]
        anchors = {r["label"] for r in rows("validation/anchors.csv")}
        self.assertEqual(len(cases), 28)
        self.assertEqual(
            {(r["model"], r["omitted"]) for r in cases},
            {
                (m, p)
                for m in ("shift", "along", "similarity", "affine")
                for p in anchors
            },
        )
        self.assertEqual({int(r["change"]) for r in cases}, {12, 13, 14})
        self.assertLess(
            max(
                math.hypot(float(r["heldout_dx_error"]), float(r["heldout_dy_error"]))
                for r in cases
            ),
            8.2,
        )

    def test_landmark_residuals(self):
        pts = rows("validation/framecheck.csv")
        self.assertEqual(
            [r["point"] for r in pts], ["rear_far", "windshield", "bar", "hair"]
        )
        for r, expected in zip(pts, [0, 0, 17.79, 41.83]):
            dist = math.hypot(
                *(float(r["pred_" + k]) - float(r["scan_" + k]) for k in "xy")
            )
            self.assertAlmostEqual(dist, expected, places=2)

    def test_reference_geometry(self):
        c = CHECKS
        ft = 0.3048
        self.assertAlmostEqual(math.dist([0, 0, 4 * ft], c["ref"]), 265.3 * ft)
        self.assertAlmostEqual(c["published"][2] - c["sixth_sill_local_z"], 15 * ft)
        self.assertAlmostEqual(
            c["ref"][2] - c["sixth_sill_local_z"],
            (265.3 * math.sin(math.radians(15.35)) - 490.90 + 421.75) * ft,
        )
        self.assertAlmostEqual(
            c["common"][2] - c["sixth_sill_local_z"], 0.81643, places=5
        )
        self.assertAlmostEqual(c["published"][2] - c["common"][2], 3.75557, places=5)
        self.assertEqual(len(rows("spatial/map_grid.csv")), 729)
        stress = [
            float(r["separation_from_sill_m"])
            for r in rows("validation/datum_stress.csv")
        ]
        self.assertEqual(len(stress), 27)
        self.assertEqual([min(stress), max(stress)], c["stress_bounds_m"])

    def test_dynamics(self):
        self.assertEqual(len(rows("dynamics/dynamics_grid.csv")), 105)
        for i in range(1, 4):
            self.assertLess(CHECKS[f"illustrative_{i}"]["halfstep_max_error_mm"], 1e-5)
        paths = rows("dynamics/dynamics.csv")
        for row in paths[::721]:
            self.assertEqual(float(row["t_ms"]), 0)
            self.assertAlmostEqual(
                4.7 * float(row["v1_mps"]) + 35 * float(row["v2_mps"]), 4.719
            )

    def test_archival_manifest(self):
        scans = rows("provenance/scans.csv")
        self.assertEqual([int(r["Z"]) for r in scans], list(range(306, 324)))
        for r in scans:
            expected = (
                6 * int(r["width"]) * (int(r["exclusive_end_y"]) - int(r["first_y"]))
            )
            self.assertEqual(
                int(r["exclusive_end_bytes"]) - int(r["offset_start_bytes"]), expected
            )
            self.assertRegex(r["source_band_sha256"], r"^[0-9a-f]{64}$")

    def test_portable_scene(self):
        file = ROOT / "models/Dealey-1963.glb"
        with file.open("rb") as f:
            magic, version, total, size, kind = struct.unpack("<4sIII4s", f.read(20))
            self.assertEqual(
                (magic, version, total, kind),
                (b"glTF", 2, file.stat().st_size, b"JSON"),
            )
            model = json.loads(f.read(size))
        self.assertGreater(len(model["meshes"]), 20)
        self.assertFalse(model.get("animations"))
        for asset in model["buffers"] + model.get("images", []):
            self.assertNotIn("uri", asset)


if __name__ == "__main__":
    unittest.main()
