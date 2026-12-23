# Dealey Plaza, 1963

[![Reproduce public results](https://github.com/earthwalker17/jfk/actions/workflows/verify.yml/badge.svg)](https://github.com/earthwalker17/jfk/actions/workflows/verify.yml)
[![Release](https://img.shields.io/github/v/release/earthwalker17/jfk)](https://github.com/earthwalker17/jfk/releases/latest)
[Study](docs/STUDY.md) · [Reproduction guide](docs/REPRODUCE.md) · [Sources](data/provenance/sources.csv) · [Open questions](docs/ROADMAP.md)

How far can a short sequence of film and two historical surveys constrain the direction of the fatal shot in Dallas on 22 November 1963?

This research project connects **reproducible image measurements** with an **editable metric reconstruction** of Dealey Plaza. The measurements are consistent with the historical rear-origin account under the stated assumptions. They do not independently identify a window, a person or a second firing position. This is an exploratory, AI-assisted analysis awaiting independent review.

![Reconstructed view across Dealey Plaza toward the Depository, with the motorcade on Elm Street](docs/figures/overview.png)

*Static reconstruction near frame Z312. Buildings, people, terrain and vehicle spacing vary in fidelity. The figures are scale proxies. No archival footage is embedded.*

## Read the illustrated reports

* **[Film and direction · 8-page PDF](https://github.com/earthwalker17/jfk/releases/download/v0.2.0/direction.pdf)** covers film timing, edge tracking, directional geometry and the acoustic hypothesis. [Editable HTML](docs/reports/direction.html) · [Direction map](docs/figures/direction-map.png)
* **[Spatial reconstruction · 6-page PDF](https://github.com/earthwalker17/jfk/releases/download/v0.2.0/reconstruction.pdf)** covers the survey, reference heights, held-out landmarks and dynamic model. [Editable HTML](docs/reports/reconstruction.html) · [Landmark map](docs/figures/plaza-map.png)

## Explore the scene

| Resource | Use |
| --- | --- |
| [Offline viewer · English](https://github.com/earthwalker17/jfk/releases/download/v0.2.0/Dealey-Viewer.html) | Save the HTML file and open locally in a current WebGL 2 browser. Choose **Uncertainty** to compare the three facade markers. |
| [Direction comparison](https://github.com/earthwalker17/jfk/releases/download/v0.2.0/direction-test.html) | Open locally to compare the plan, side and oblique projections. |
| [Blender project](models/Dealey-1963.blend) · [GLB](models/Dealey-1963.glb) | Use Blender 4.5 for the editable scene, 16 cameras and comparison geometry. GLB carries the portable static scene. |
| [Eleven stills](media/stills) · [33-second video](media/direction-study.mp4) | Original visuals for review and editing. The silent video includes English captions. |
| [Release files and checksums](https://github.com/earthwalker17/jfk/releases/tag/v0.2.0) | Download individual models, the viewer and both reports without cloning. |

## Three measurements to review

| Question | Result | Interpretation |
| --- | --- | --- |
| [Where did the tracked edge move?](data/film/changes.csv) | Z312→313 **+12 px**, Z313→314 **−1 px**, Z313→317 **−38 px** | All 54 settings give the same sign for the first and last intervals. The middle interval crosses zero. These are image coordinates relative to the car. |
| [Can the model predict unused landmarks?](data/validation/framecheck.csv) | **17.79 px** at the divider and **41.83 px** at the hair contour | Two points determine the alignment. The two other points expose the remaining mismatch. |
| [Do the historical heights agree?](data/validation/checks.json) | A shared-origin projection falls **3.76 m** below the published centre | This conditional discrepancy is smaller than the committee’s approximate 7 m error radius. Its cause is unresolved. |

[Read the derivations, limitations and historical context](docs/STUDY.md). The data include unsuccessful and ambiguous measurements. No probability of a second shooter is estimated.

## Run a first check

Use Python 3.11 in a fresh environment. From the repository root run

```sh
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

The default run recomputes 11 tables without archival images. The tests also recalculate paired changes from the public per-setting data. For all 21 tables, see the [local image workflow](docs/REPRODUCE.md#optional-image-workflow). Historical sources may contain graphic injury imagery. The project does not fetch these inputs.

## Repository guide

| Path | Contents |
| --- | --- |
| [analysis/](analysis) · [tests/](tests) | Registration, alternative alignments, map geometry, dynamics and numerical checks |
| [data/](data) | Inputs by identifier and hash, film measurements, model outputs and validation tables |
| [scene/](scene) · [models/](models) | Parametric Blender source and ready-to-open files |
| [viewer/](viewer) | Offline Three.js application, English interface and locked dependencies |
| [media/](media) | Stills, video, camera projections and production scripts |
| [docs/](docs) | Methods, review priorities, figures and printable reports |

## Review and reuse

All public materials are in English. Other language editions remain local. See the [publication language policy](LANGUAGE.md).

[Contributing](CONTRIBUTING.md) describes how to challenge a result or report a replication. See [CITATION.cff](CITATION.cff) for citation metadata and [CHANGELOG.md](CHANGELOG.md) for version history.

Software is licensed under [MIT](LICENSE). Original research materials and models use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Rights and source access](RIGHTS.md) explains the archival exclusions and third-party notices. Please label rendered images as reconstructions.
