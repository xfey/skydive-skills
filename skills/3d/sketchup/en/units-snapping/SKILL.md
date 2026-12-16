---
name: sketchup-units-snapping
title: "Model units, display precision and snapping"
description: "Control displayed values and cursor increments without unintentionally changing geometry."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Model Info", "Units", "Length Snapping", "Angle Snapping"]
sources:
  - title: "SketchUp · Managing Units of Measurement"
    url: "https://help.sketchup.com/en/managing-units-measurement"
  - title: "SketchUp · Using the Measurements Box"
    url: "https://help.sketchup.com/en/using-measurements-box"
  - title: "SketchUp · Scaling Your Model or Parts of Your Model"
    url: "https://help.sketchup.com/en/sketchup/scaling-your-model-or-parts-your-model"
---

# Model units, display precision and snapping

**Window → Model Info → Units** sets measurement conventions for the current model. **Format** offers Architectural, Decimal, Engineering and Fractional.

- With **Decimal** choose length, area and volume units separately. For example, enter lengths in millimeters but read face areas in square meters and solid volumes in cubic meters.

- **Display Precision** rounds the readout. Increase precision to distinguish nearby values or investigate an approximation mark. Existing vertices stay at their original coordinates.

![Same length  ·  different units · Snapping  ·  10 mm steps](./assets/controls.svg)

- **Enable Length Snapping** biases the cursor toward multiples of the specified increment. Clear it for small offsets or close endpoint inferences. **Angle Snapping** controls angular steps independently.

- Toggle **Display Units Format** to show unit suffixes where supported. Explicit input such as ~1.25m~ still overrides the default for an individual measurement.

- Changing units redisplays a 1 m edge as 1000 mm. To actually change its length proportionally with the model, press ~T~, measure the edge and enter the intended length.
