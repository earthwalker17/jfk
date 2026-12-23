# Reproduction guide

All commands start at the repository root. Scripts write under `build/` and `dist/`. Use an isolated environment. For the numerical checks, the tested interpreter is CPython 3.11 with the versions in [requirements.txt](../requirements.txt). Dependency installation may use the network. The calculations themselves read local files.

## Public workflow

```sh
git clone https://github.com/earthwalker17/jfk.git
cd jfk
python -m venv .venv
# Activate .venv using your shell, then run
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

In PowerShell the activation command is `.\.venv\Scripts\Activate.ps1`. On macOS or Linux use `source .venv/bin/activate`. Directly invoking the environment's Python also works.

The runner launches each stage in a temporary directory, compares fields against the published tables, and saves successful outputs under `build/reproduced/`. Logs include the 6,561 landmark perturbations. Expect 11 matching tables on the public path. Tests independently recompute all paired sign counts from the already extracted measurements. This verifies arithmetic and consistency. Inspecting the original edge selection requires the optional inputs below.

The comparator requires matching column names, keys, row order and categorical values. Numeric comparisons allow relative tolerance 1e−9 and absolute tolerance 1e−8, relaxed to 0.001 for selected image processing outputs. See [reproduce.py](../reproduce.py) for the exact list. Investigate differences before updating a baseline. A zero exit code only establishes replication under these conventions.

## Optional image workflow

**Content warning.** Some historical images show severe injuries. Refer to the [rights and access notes](../RIGHTS.md) before obtaining material. The repository contains no historical film, scan or credential. The runner never downloads it.

1. Use an authorized local folder. Locate the [duplicate slides](https://catalog.archives.gov/id/696197163) and [reproduction master](https://catalog.archives.gov/id/13251) from the source catalog. The [scan manifest](../data/provenance/scans.csv) gives exact object identifiers and source URLs. The [media register](../data/provenance/media.csv) records complete-file hashes where available.
2. Provide `ZF-ZF-306.tif` through `ZF-ZF-321.tif` and `87.38_50mbps.mp4` in the same directory. Original files can be large. For any scan the equivalent prepared `band306.png` through `band321.png` may be substituted individually. The two files `mp478.png` and `mp479.png` can replace the video together. Prepared PNGs must match the [input hashes](../data/provenance/inputs.csv).
3. Install the optional dependency and supply the folder path.

```sh
python -m pip install -r requirements-images.txt
python reproduce.py --images /path/to/authorized-inputs
```

Expect **21 matching tables**. The runner hashes the exact, half-open byte range of each TIFF strip. This layout applies to the listed objects only. The bytes contain little-endian unsigned 16-bit RGB. The conversion reverses the channel order for OpenCV, shifts right by eight bits and resizes to one quarter of each dimension with area interpolation, rounding the dimensions to the nearest integer. It does not rescale contrast. Video frame indices start at zero. An alternate transcode will fail the file check. The catalogue includes Z322–323 and the original plan crop for provenance, although this workflow uses neither.

The release was checked with all prepared PNGs and again with the two complete Z312/313 TIFF files, the other prepared strips and the full 87.38 transfer. The full-file TIFF route for all other frames was not run in this release. A successful match does not verify the historical chain of custody.

## Table and code index

| Implementation | Baseline | Meaning |
| --- | --- | --- |
| [measure.py](../analysis/measure.py) | [film/](../data/film) | `registration` and `data.json` contain template results. `settings` stores 16 × 54 edge positions. `trajectory` uses Z312 as zero. `changes` pairs settings across frames. `threshold`, `null` and `film` cover alternative estimators, blur and the second transfer. |
| [holdout.py](../analysis/holdout.py) | [anchors](../data/validation/anchors.csv), [holdout](../data/validation/holdout.csv) | Seven car features, normalized correlation, forward–reverse gap and four fits. `omitted=none` means all anchors were used. Its held-out errors are undefined. |
| [physics.py](../analysis/physics.py) | [spatial/](../data/spatial) | Plan bearings, angular differences, 729 mapped variations and directional and impulse sensitivity tables. `geometry.json` records the original corner-based plan definition. |
| [audit.py](../analysis/audit.py) | [validation/](../data/validation) and [dynamics/](../data/dynamics) | `checks.json` contains metric references. `plancheck` maps selected West plan features. `datum_stress` varies three assumptions. `dynamics` contains three time series. `dynamics_grid` contains 105 cases. |
| [landmarks.py](../analysis/landmarks.py) | [framecheck](../data/validation/framecheck.csv) | Four manually read pairs. Residuals are prediction minus scan in pixels. The final two pairs are withheld from alignment. |

### Coordinates and precision

* Image origins are at upper left. x increases rightward, y downward. In the primary film view +x points toward the front of the car. Time in `registration.csv` is relative to Z312. The dynamics clock has a separate origin.
* Plan coordinates refer to the BBN figure crop described in [physics.py](../analysis/physics.py). T marks test target 3, D the Depository corner, Z the camera pedestal and K the fence bend. A first-pass scale uses T to D. The later metric scene adjusts D to an approximate window reference. Do not merge the two scales silently.
* Blender uses metres and Z up. The road under the reference position is (0, 0, 0). The reference point is 1.2192 m above it. Positive y runs approximately along Houston Street toward the Depository. Positive x runs along the facade toward its east end. North is about 15.07° clockwise from positive y. One foot is 0.3048 m. No absolute geographic coordinate system is claimed.
* The GLB and viewer map (x, y, z) to (x, z, −y). The comparator's `ref`, `common`, and `published` points are the cyan, yellow and orange marks. Calculated decimal places exceed observational precision.

## Scene and offline viewer

The [editable project](../models/Dealey-1963.blend) was built in Blender 4.5.3. Open it directly, or use Blender’s Python interpreter with the source below. Examples assume the Blender executable is on PATH.

```sh
blender -b --factory-startup --python-exit-code 1 -P scene/make.py -- final export
blender -b --factory-startup --python-exit-code 1 -P scene/make.py -- Pedestal:1920:8
```

Outputs go to `build/scene/`. The second command renders a camera by name, width and sample count. Collection 00 contains reference markers. Collection 15 holds optional comparison geometry. The Blender scene includes 43 meshes, 475,530 polygon faces including reference geometry and 16 cameras. The portable GLB omits the camera rig, lights, helper geometry and detailed shader nodes. Blender files can carry machine-specific metadata. Inspect and strip it before replacing a public asset.

For the standalone viewer use Node.js 22 and npm. The build reads the **tracked** GLB, poster and check table. It embeds the scene and the locally bundled runtime into one English HTML file.

```sh
npm ci --prefix viewer --ignore-scripts --no-audit --no-fund
npm run --prefix viewer build
```

Open `dist/Dealey-Viewer.html` locally. Use a browser with WebGL 2 and gzip DecompressionStream. Check all eight views, comparison markers and layer toggles. Save PNG exports the canvas without the HTML labels.

## Production assets

[media/stills](../media/stills) contains 11 original images. Shots 09 and 10 are empty plates. The optional production workflow uses Pillow, FFmpeg with libx264 and locally licensed Arial and Consolas fonts. Set `DEALEY_FONTS` to the directory containing `arial.ttf`, `arialbd.ttf` and `consolab.ttf` outside Windows.

```sh
python -m pip install Pillow
python media/production/film.py --test
python media/production/film.py
blender -b models/Dealey-1963.blend --python-exit-code 1 -P scene/overhead.py
python media/production/figures.py
blender -b models/Dealey-1963.blend --python-exit-code 1 -P scene/plates.py
```

The video script uses the published plates, dynamics and trajectory. The remaining commands create a plan and comparison panels, or render replacement plates with projection coordinates under `build/`. Some diagram labels and screen coordinates were composed by hand for the published framing. Review them if changing the camera.

## Illustrated reports and release review

Open [Film and direction](reports/direction.html) and [Spatial reconstruction](reports/reconstruction.html) in a local checkout. Print each report in Chromium with CSS page size, background graphics enabled, no margins and no browser header or footer. Save the output as `dist/direction.pdf` and `dist/reconstruction.pdf`. Verify the 8 and 6 pages respectively. Rasterization and line breaks may vary across platforms.

The standalone [direction comparison](direction-test.html) embeds an unlabelled base map and draws English labels. The [direction map](figures/direction-map.svg) is an editable SVG. To reproduce the PNG, open the SVG in Chromium at 1470 × 1000 CSS pixels with device scale 1 and capture the viewport. The figure script also creates `build/plaza-map.png` with the numbered legend.

Follow the [publication language policy](../LANGUAGE.md). Run the release check with `python tools/check_language.py --release-dir dist` after installing PyMuPDF in the build environment. This inspects the generated PDFs and HTML as well as tracked assets. The numerical workflow does not depend on PyMuPDF.
