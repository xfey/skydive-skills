---
name: sketchup-cad-import
title: "DWG and DXF import units, origin and cleanup"
description: "Preserve registration when needed and control imported layers, elevation and triangulation."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["DWG", "DXF", "Preserve Drawing Origin", "Merge Coplanar Faces"]
sources:
  - title: "SketchUp · Importing and Exporting CAD Files"
    url: "https://help.sketchup.com/en/sketchup/importing-and-exporting-cad-files"
  - title: "SketchUp · Scaling Your Model or Parts of Your Model"
    url: "https://help.sketchup.com/en/sketchup/scaling-your-model-or-parts-your-model"
  - title: "SketchUp · Importing Geolocated Content"
    url: "https://help.sketchup.com/en/sketchup/importing-preexisting-terrain-sketchup-and-geolocate-model"
---

# DWG and DXF import units, origin and cleanup

**File → Import** → choose **AutoCAD Files (DWG/DXF)** → **Options**. Under **Scale** choose the drawing unit. One source unit representing a millimeter needs Millimeters, even in a meter-based SKP.

- Enable **Preserve Drawing Origin** to align multiple registered drawings. Clear it to bring geometry near SketchUp’s origin when distant survey coordinates cause clipping or imprecise navigation.

- **Import Layers as Groups** separates source layers into containers. **Import Linework Flattened** sets Z to zero. Use it for slightly uneven plans, and leave it off for elevated contours.

![Keep origin  ·  shared datum · Merge coplanar faces](./assets/controls.svg)

- **Merge Coplanar Faces** removes interior triangulation from flat surfaces. **Orient Faces Consistently** aligns neighboring faces. Neither option closes open plan loops.

- Where available, set **Hatch → None** to skip dense hatch linework. After import use `T` to measure a known span. A factor of 25.4 points to an inch/millimeter mismatch.

- Isolate the imported geometry in a group before tracing. If only that drawing is mis-scaled, reimport with corrected units or calibrate inside the group using Tape Measure.
