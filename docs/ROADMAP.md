# Research agenda

Work in priority order. A good result can narrow an uncertainty, expose a failed assumption or show that an observation is too weak to use. Record the input version, the test and the result even if no discrepancy survives.

## 1. Reconcile the vertical references

**Question.** Does the 3.756 m difference survive recovery of the original projection definitions?

* Locate the working coordinates, drawing scale, sight-line definitions, elevation datum and head-position notes behind HSCA volume VI figure II-12. Begin with [sources 2–5, 7 and 20](../data/provenance/sources.csv).
* Transcribe the figure twice independently. Keep the distinction between an oblique section and a frontal elevation. Check the definition of the survey point at the sill, the reference inside the vehicle and any slope correction.
* Deliver a transformation table with source pages and units. Recompute the three facade points with each defensible definition. If an apparent difference disappears with a documented transformation, retire that discrepancy.

## 2. Test the map without the fitted distance

**Question.** Does an independently scaled map predict the distance now used to calibrate it?

* Obtain a survey with a documented vertical datum and stable historical control points. Treat modern LiDAR as an additional epoch. Check renovations, changed grades and relocated curbs.
* Establish a local metric frame using multiple controls away from the vehicle and Depository reference. Reserve other controls for evaluation. Publish control and check residuals separately.
* Predict the withheld slope distance, pedestal sight line and facade orientation. Release a residual map, rejected-point log and an estimate of sensitivity to control selection.

## 3. Quantify image uncertainty before increasing scene detail

**Question.** Which part of the single-frame mismatch comes from camera pose, geometry, manual readings or optical effects?

* Ask independent readers to annotate blinded vehicle features in authorized images. Distribute only the coordinates and identifiers where rights permit. Estimate variation between readers.
* Establish a lens and shutter model using static landmarks. Keep the divider and other features out of the fit. Test additional neighbouring frames with the same model.
* Compare held-out errors to the current [17.79 and 41.83 px baseline](../data/validation/framecheck.csv). Report feature-specific residuals, changes to the camera, and unused observations. Never tune a pose to a desired trajectory.

## 4. Challenge the edge estimator

* Freeze the search window and rejection criteria before a second measurement. Include the weak Z309 and Z319 context frames and account for switching edges.
* Test asymmetric smear, frame weave, rotation, channel saturation and parallax against stationary car features. Compare an independent estimator and publish its failures.
* State which perturbations reverse the sign of Z312→313. Report the ambiguous Z313→314 interval alongside stable intervals. Avoid treating related settings as independent samples.

## 5. Look for independent temporal evidence

* Identify the highest-generation accessible Nix and Muchmore material and obtain permission for analysis. Document provenance, duplication, dropped frames and film speed.
* Synchronize using independent visible landmarks and events. Report a timing interval before drawing geometric conclusions. If correspondence cannot be established, preserve that negative result.
* An additional missed shot requires its own evidence. Keep acoustic timing, eyewitness reports and physical traces separate until a documented link is found.

## Review gate for future claims

A new location claim needs a traceable observation, an independently checked transformation, an uncertainty region that includes systematic errors and a comparison against competing explanations. Improvements in rendering quality, lower numerical integration error and repeated use of the same image sequence cannot satisfy those requirements alone.
