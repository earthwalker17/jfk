# What the measurements can establish

**Working paper · v0.2.0 · 22 November 1963, Dealey Plaza, Dallas**

The central question is whether image motion and published survey geometry can independently locate a second firing position. This study finds no such constraint. It does find a repeatable forward shift of one image edge before a larger rearward shift, a measurable mismatch in a camera reconstruction and a vertical discrepancy when comparing two historical accounts. Each has a different unit and a different source of uncertainty.

[Source register](../data/provenance/sources.csv) · [Code and data guide](REPRODUCE.md) · [Review agenda](ROADMAP.md)

## 1. Separate two historical questions

The [Warren Commission, chapter 3](https://www.archives.gov/research/jfk/warren-commission-report/chapter-3.html) and the [House Select Committee on Assassinations (HSCA), part I.A](https://www.archives.gov/research/jfk/select-committee-report/part-1a.html) associated the fatal shot with the Depository behind the car. The medical record and the committee’s reconstruction of posture enter this analysis as published interpretations. We have no independent examination of the autopsy material. Differences among the reported entry heights matter for any attempted vertical projection.

The committee separately entertained an additional shot from the knoll in [part I.B](https://www.archives.gov/research/jfk/select-committee-report/part-1b.html). A shot that missed would leave no path through the occupant to reconstruct. The acoustic timing was challenged in the [1982 National Research Council review](https://www.nationalacademies.org/publications/10264) and later [synchronization analysis by Linsker and colleagues](https://pubmed.ncbi.nlm.nih.gov/16686272/). See also the [alternative acoustic interpretation](https://pubmed.ncbi.nlm.nih.gov/11215295/). We did not synchronize a police recording or infer a source location from audio.

## 2. Track a visible edge in the car’s reference frame

The primary inputs are [NARA’s duplicate-slide scans](https://catalog.archives.gov/id/696197163). The numbered Z frames refer to film imagery. The [87.38 reproduction master](https://catalog.archives.gov/id/13251) is a separate digital transfer of related material. A nominal camera rate of 18.3 frames/s gives 54.64 ms between exposures. Adjacent samples in a 24 fps transfer cannot be used as the original exposure clock.

We registered Z306–321 against Z312 with normalized cross-correlation. Two car templates cover rear trim and the forward divider. The nominal translation uses 60% rear and 40% forward estimates. A windshield template checks agreement. After registration, the estimator averages seven rows centred at y = 190, smooths the red profile with a Gaussian of σ = 4 px and selects the steepest falling edge in 1055 ≤ x < 1169. Positive x points toward the front of the car.

| Interval | Nominal change | Range across settings | Positive / zero / negative |
| --- | ---: | ---: | ---: |
| Z312 → Z313 | +12 px | +7 to +15 | 54 / 0 / 0 |
| Z313 → Z314 | −1 px | −2 to +2 | 13 / 19 / 22 |
| Z313 → Z317 | −38 px | −41 to −32 | 0 / 0 / 54 |

The [54 settings](../data/film/settings.csv) vary rear weight (0, 0.6, 1), centre row (187, 190, 193), channel (green, red) and smoothing (3, 4, 6 px). The [paired changes](../data/film/changes.csv) use the same setting on both images. Choices were made after inspecting the material. They share frames and may share systematic error. Ranges describe sensitivity and carry no confidence level. The main interpretation is limited to Z310–317. Edge switching occurs elsewhere, including around Z309 and Z319.

Three checks probe different weaknesses.

* Seven [intensity thresholds](../data/film/threshold.csv) give +10 to +12 px for Z312→313. Fifteen [synthetic blur controls](../data/film/null.csv) yield −2 to +4 px. These controls sample a limited blur family.
* The [other transfer](../data/film/film.csv) shows positive motion for the selected pair, frames 478 and 479 counted from zero. Scale, sampling and transfer artifacts differ. It is the same event and camera.
* Four [registration models](../analysis/holdout.py) each omit one of seven car features in turn. All [28 omissions](../data/validation/holdout.csv) give +12 to +14 px, with a maximum omitted-feature residual of about 8.1 px. Four additional rows use all features. A car feature and a hair contour lie at different depths.

The tracked quantity is the visible rear hair boundary. Exposure, changing silhouette, rotation, occlusion and depth can all shift it. The data support a sign change over the wider interval. Inferring a head centre trajectory or projectile direction from that change alone would require additional measurements.

## 3. Compare map directions and vertical references

[BBN’s 1978 test plan, figure 12](https://www.aarclibrary.org/publib/jfk/hsca/reportvols/vol8/pdf/HSCA_Vol8_AS_2_BBN.pdf#page=49) supplies the horizontal layout. Test target 3 stands in for the car position. We use bearings from the car **toward** a possible origin, clockwise from true north. The north arrow is 15.07° clockwise from the positive local y-axis. The [first map calculation](../data/spatial/geometry.json) gives about 31.03° to the Depository corner, roughly 2° from the committee’s 29° bearing. The chosen historical fence reference has a horizontal gap of about 120°. This comparison assumes the committee’s wound direction. The 729 [plan variations](../data/spatial/map_grid.csv) are a sensitivity exercise.

The [metric scene](../scene/base.py) refines the corner proxy with an assumed window offset. Its scale is fitted to a 265.3 ft slope distance and 15°21′ elevation from the Warren reconstruction. Agreement with that distance follows by construction. The [survey check](../analysis/audit.py) uses [CE 884](https://www.aarclibrary.org/publib/jfk/wc/wcvols/wh17/pdf/WH17_CE_884.pdf), the [West plan](https://catalog.archives.gov/id/486748865?objectPage=9) and [HSCA volume VI, paragraphs 123 and 139–141](https://www.history-matters.com/archive/jfk/hsca/reportvols/vol6/pdf/HSCA_Vol6_2_Shots.pdf#page=21).

![Three reference marks on a reconstructed south facade](figures/facade.png)

*Front elevation with a schematic error circle. The committee’s original section was oblique. The overlay is a comparison of reference definitions.*

| Mark | How it was constructed | Height relative to the assumed sill |
| --- | --- | ---: |
| Cyan | 265.3 ft × sin(15°21′) plus the 421.75 ft reference elevation, less 490.90 ft | +0.329 m |
| Yellow | Intersect a 29° bearing and 16° elevation from the common reference with the model facade | +0.816 m |
| Orange | Transfer the committee’s description of a centre about 11 ft west of the corner and 15 ft above the sill | +4.572 m |

The orange and yellow heights differ by **3.756 m**. Using the Warren horizontal distance unchanged would put the yellow point at +1.283 m. A [27-case stress test](../data/validation/datum_stress.csv) varies horizontal distance by ±2 m, elevation by ±1° and reference height by ±0.3 m. The yellow height spans −1.455 to +3.177 m. These choices explore dependence on definitions. The committee’s roughly 23 ft (7.01 m) minimum error radius concerns a different construction. It is useful for scale and provides no statistical significance test. Recovering the original drawing coordinates could explain the difference.

## 4. Test the camera independently of the edge measurement

A two-point similarity transformation maps the [pedestal render](../media/stills/06-Pedestal.png) into the Z312 strip. The far rear deck junction and upper windshield corner set translation, scale and rotation. Their zero residuals are forced. The [unused features](../data/validation/framecheck.csv) miss by **17.79 px** at the divider and **41.83 px** at the hair contour. Moving each anchor coordinate by −6, 0 or +6 render pixels and −12, 0 or +12 scan pixels gives 6,561 combinations. With the check features held fixed, the hair residual spans 19.53–66.54 px.

This test compares a synthetic view to a historical image at one time. The earlier test compares two historical images. Subtracting the two errors would mix estimands. The model is suitable for inspecting spatial relationships. The available fit cannot calibrate a small three-dimensional head displacement.

## 5. Test whether motion alone identifies an impulse

[Two coupled masses](../analysis/audit.py) illustrate how a positive impulse may be followed by a declining or negative displacement. Let x₁ and x₂ be forward displacements. With F = k(x₁ − x₂) + c(v₁ − v₂), the equations are

```text
m₁ a₁ = −F
m₂ a₂ = F − K x₂ − C v₂
```

The illustrative masses are 4.7 and 35 kg, K = 2,500 N/m, C = 150 N·s/m and initial momentum 4.719 N·s. A subset includes an imposed delayed reverse impulse. [105 parameter combinations](../data/dynamics/dynamics_grid.csv) use classical fourth-order Runge–Kutta integration at 0.5 ms. Three [examples](../data/dynamics/dynamics.csv) also have a half-step numerical check. That check concerns integration error alone. The optional reverse impulse is a model input. Its occurrence in Dallas has not been established.

This is a one-dimensional demonstration without anatomy, rotation, tissue failure or camera projection. We did not fit it to the pixel measurements. See [Nalli’s analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5934694/) and a [finite-element study](https://pubmed.ncbi.nlm.nih.gov/35305439/) for distinct modeling approaches.

## Scope of the contribution

The reusable contribution is a set of explicit comparisons, failure cases, tests and an editable scene. AI assistance was used in coding, visual inspection, reconstruction and writing. The image measurements use deterministic operations and manually selected features. No generated detail or synthetic intermediate frame enters the measurements. The calculations do not establish a previously unknown historical fact. Independent redigitization and alternative reference choices are welcome.
