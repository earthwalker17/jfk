"""Rebuild numerical results in isolated directories and compare with the public tables."""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
BUILD = ROOT / "build"
SCRIPTS = ROOT / "analysis"


def digest(file):
    with file.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def rows(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(a, b, label="root", tol=1e-8):
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys():
            raise ValueError(f"{label}: different keys")
        for name in a:
            check(a[name], b[name], f"{label}.{name}", tol)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            raise ValueError(f"{label}: {len(a)} vs {len(b)} rows")
        for i, (x, y) in enumerate(zip(a, b)):
            check(x, y, f"{label}[{i}]", tol)
    elif a != b:
        try:
            if math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=tol):
                return
        except (TypeError, ValueError):
            pass
        raise ValueError(f"{label}: {a!r} vs {b!r}")


def compare(expected, actual):
    if not actual.is_file():
        raise FileNotFoundError(actual)
    if expected.suffix == ".json":

        def read(p):
            return json.loads(p.read_text(encoding="utf8"))
    else:
        read = rows
    tol = (
        0.001
        if expected.name
        in (
            "anchors.csv",
            "holdout.csv",
            "registration.csv",
            "data.json",
            "settings.csv",
            "film.csv",
            "null.csv",
        )
        else 1e-8
    )
    check(read(expected), read(actual), expected.name, tol)
    print("  ok", expected.relative_to(ROOT).as_posix())


def execute(name, cwd):
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / (name + ".py"))],
        cwd=cwd,
        capture_output=True,
        text=True,
    )
    if proc.returncode:
        raise RuntimeError(f"{name} failed.\n{proc.stdout}\n{proc.stderr}")
    (cwd / (name + ".log")).write_text(proc.stdout, encoding="utf-8")


def prepare_images(folder, assets):
    # Never download private or archival materials. TIFFs can stay in an external folder.
    import numpy as np
    import cv2 as cv

    folder.mkdir()
    hashes = {
        Path(r["path"]).name: r["sha256"]
        for r in rows(DATA / "provenance" / "inputs.csv")
    }
    for row in rows(DATA / "provenance" / "scans.csv"):
        z = int(row["Z"])
        if z > 321:
            continue
        name = f"band{z}.png"
        target = folder / name
        img = assets / name
        if img.is_file():
            if digest(img) != hashes[name]:
                raise ValueError("Image hash mismatch: " + name)
            shutil.copyfile(img, target)
            continue
        src = assets / f"ZF-ZF-{z}.tif"
        if not src.is_file():
            raise FileNotFoundError(f"Provide {img} or {src}. See docs/REPRODUCE.md")
        lo, hi = int(row["offset_start_bytes"]), int(row["exclusive_end_bytes"])
        with src.open("rb") as f:
            f.seek(lo)
            raw = f.read(hi - lo)
        if hashlib.sha256(raw).hexdigest() != row["source_band_sha256"]:
            raise ValueError("Unexpected scan bytes: " + str(z))
        w = int(row["width"])
        h = int(row["exclusive_end_y"]) - int(row["first_y"])
        a = (np.frombuffer(raw, "<u2").reshape(h, w, 3)[:, :, ::-1] >> 8).astype(
            "uint8"
        )
        im = cv.resize(a, (round(w / 4), round(h / 4)), interpolation=cv.INTER_AREA)
        if not cv.imwrite(str(target), im):
            raise IOError(target)
    video = assets / "87.38_50mbps.mp4"
    if video.is_file():
        known = next(
            r
            for r in rows(DATA / "provenance" / "media.csv")
            if r["path"].endswith(video.name)
        )
        if digest(video) != known["sha256"]:
            raise ValueError("Unexpected video file")
        cap = cv.VideoCapture(str(video))
        try:
            for i in range(480):
                ok, frame = cap.read()
                if not ok:
                    raise IOError("Video decode failed at " + str(i))
                if i >= 478:
                    cv.imwrite(str(folder / f"mp{i}.png"), frame)
        finally:
            cap.release()
    else:
        for name in ["mp478.png", "mp479.png"]:
            if digest(assets / name) != hashes[name]:
                raise ValueError("Frame mismatch: " + name)
            shutil.copyfile(assets / name, folder / name)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--images",
        type=Path,
        help="Optional local, authorized scan and film directory (graphic content).",
    )
    args = ap.parse_args()
    BUILD.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD) as td:
        cwd = Path(td)
        for name in ["physics", "audit", "landmarks"]:
            execute(name, cwd)
        if args.images:
            prepare_images(cwd / "input", args.images.resolve())
            for name in ["measure", "holdout"]:
                execute(name, cwd)
        log_dir = BUILD / "reproduced" / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        for log in cwd.glob("*.log"):
            shutil.copyfile(log, log_dir / log.name)
        groups = ["spatial", "dynamics", "validation"]
        if args.images:
            groups.append("film")
        count = 0
        for name in groups:
            for p in sorted((DATA / name).iterdir()):
                if p.suffix not in (".csv", ".json"):
                    continue
                if not args.images and p.name in ["anchors.csv", "holdout.csv"]:
                    continue
                actual = (
                    cwd / "tables" if name in ["film", "spatial"] else cwd
                ) / p.name
                compare(p, actual)
                out = BUILD / "reproduced" / name
                out.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(actual, out / p.name)
                count += 1
        print(f"{count} tables match. Generated files are in build/reproduced/.")
        if not args.images:
            print(
                "Image registration was skipped. Use --images with authorized local inputs."
            )


if __name__ == "__main__":
    main()
