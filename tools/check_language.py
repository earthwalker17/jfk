"""Check the publication boundary. See LANGUAGE.md for manual review steps."""

import argparse
import csv
import hashlib
import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "data/provenance/reviewed-assets.csv"
NON_ENGLISH = re.compile(
    r"[\u3000-\u303f\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff"
    r"\uff01-\uff60\U00020000-\U000323af]"
)
LOCAL_NAME = re.compile(r"(^|[./_-])zh(?:[-_](?:cn|tw|hans|hant))?([./_-]|$)", re.I)
REVIEWED = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".glb", ".blend"}
PDF_PAGES = {"direction.pdf": 8, "reconstruction.pdf": 6}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_text(name, text):
    source = html.unescape(text)
    if NON_ENGLISH.search(source):
        raise ValueError(f"Check characters in {name}")
    if name.endswith(".html") and not re.search(r'<html\s+lang="en(?:-[A-Za-z]+)?"', source):
        raise ValueError(f"Missing English locale in {name}")
    if name.endswith((".md", ".html", ".js", ".cjs")) and re.search(
        r"(?:docs/zh/|\.zh(?:-cn|-tw)?\.(?:pdf|html|mp4|py|png))", source, re.I
    ):
        raise ValueError(f"Local edition reference in {name}")


def check_pdf(path):
    import pymupdf

    with pymupdf.open(path) as doc:
        if len(doc) != PDF_PAGES[path.name]:
            raise ValueError(f"Check page count in {path.name}")
        check_text(path.name, str(doc.metadata))
        for page in doc:
            text = page.get_text()
            if "DEALEY PLAZA" not in text or "RESEARCH EDITION" not in text:
                raise ValueError(f"Review running title and footer on page {page.number + 1}")
            check_text(path.name, text)
            if any("file:" in str(link) for link in page.get_links()):
                raise ValueError(f"Local file link in {path.name}")


def check_repository():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = [p.decode("utf-8") for p in tracked.split(b"\x00") if p]
    with INVENTORY.open(encoding="utf-8", newline="") as stream:
        reviewed = {r["path"]: r["sha256"] for r in csv.DictReader(stream)}
    seen = set()
    for name in paths:
        path = ROOT / name
        if NON_ENGLISH.search(name) or LOCAL_NAME.search(name) or name.startswith("_local/"):
            raise ValueError(f"Local filename in Git: {name}")
        if path.suffix.lower() in REVIEWED:
            if reviewed.get(name) != digest(path):
                raise ValueError(f"Visual review required for {name}")
            seen.add(name)
        else:
            check_text(name, path.read_text(encoding="utf-8-sig"))
    if seen != set(reviewed):
        raise ValueError("The reviewed asset list contains obsolete entries")
    print(f"Checked {len(paths)} Git paths including {len(seen)} reviewed binaries.")


def check_release(folder):
    names = {p.name for p in folder.iterdir()}
    required = {"Dealey-Viewer.html", *PDF_PAGES}
    if not required <= names:
        raise ValueError(f"Missing release files: {required - names}")
    permitted = {p.name: p for p in (
        ROOT / "models/Dealey-1963.blend", ROOT / "models/Dealey-1963.glb",
        ROOT / "media/direction-study.mp4", ROOT / "docs/direction-test.html",
        ROOT / "docs/figures/plaza-map.png", ROOT / "docs/figures/direction-map.png",
    )}
    for file in folder.iterdir():
        if file.name in PDF_PAGES:
            check_pdf(file)
        elif file.name in {"Dealey-Viewer.html", "SHA256SUMS"}:
            check_text(file.name, file.read_text(encoding="utf-8"))
        elif file.name not in permitted or digest(file) != digest(permitted[file.name]):
            raise ValueError(f"Unexpected item in release directory: {file.name}")
    print(f"Checked {len(names)} release files, including both reports.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-dir", type=Path)
    args = parser.parse_args()
    check_repository()
    if args.release_dir:
        check_release(args.release_dir)
