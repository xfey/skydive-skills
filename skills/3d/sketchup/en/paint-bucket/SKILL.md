---
name: sketchup-paint-bucket
title: "Paint Bucket sampling and replacement scope"
description: "Replace matching finishes on a connected patch, one object or across a model."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Paint Bucket", "Sample", "All Connected", "All Matching"]
sources:
  - title: "SketchUp · Applying Materials"
    url: "https://help.sketchup.com/en/sketchup/applying-materials"
  - title: "SketchUp · Replacing a Material"
    url: "https://help.sketchup.com/en/sketchup/replacing-material"
  - title: "SketchUp · Calculating Material Area"
    url: "https://help.sketchup.com/en/sketchup/calculating-material-area"
---

# Paint Bucket sampling and replacement scope

**Tools → Paint Bucket** (`B`) opens Materials. Choose a swatch and click a face, or select the receiving faces first to paint them together.

- Use **⌘** (Windows **Alt**) with the bucket to sample an existing material. Return to painting and click the destination. Sampling a textured face also picks up its mapping.

- **⌥** (Windows **Ctrl**) activates **All Connected**. Click a face to replace matching material on the connected patch. Disconnected islands keep their previous material.

![All Connected · All Matching](./assets/controls.svg)

- **Shift** activates **All Matching** for matching uses across the model. **⇧⌥** (Windows **Shift+Ctrl**) limits matching to the same object, including disconnected patches in it.

- Painting a closed group or component supplies a finish to faces still using **Default**. Direct face materials take priority. Edit the object and apply Default to restore inheritance.

- For a quantity check, right-click a directly painted face → **Area → Material** to total faces using that material. **Entity Info** reports the selected faces’ area.
