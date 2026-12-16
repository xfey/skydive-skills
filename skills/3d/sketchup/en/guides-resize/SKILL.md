---
name: sketchup-guides-resize
title: "Tape Measure guides and model resizing"
description: "Separate construction guides from calibration by a known distance in the current editing context."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Tape Measure", "Guides", "Protractor", "Resize"]
sources:
  - title: "SketchUp · Measuring Distance"
    url: "https://help.sketchup.com/en/measuring-distance"
  - title: "SketchUp · Using Guides"
    url: "https://help.sketchup.com/en/using-guides"
  - title: "SketchUp · Scaling Your Model or Parts of Your Model"
    url: "https://help.sketchup.com/en/sketchup/scaling-your-model-or-parts-your-model"
---

# Tape Measure guides and model resizing

**Tools → Tape Measure** (`T`) shows the active mode at the cursor. Cycle with **⌥** (Windows **Ctrl**) and watch for a guide line, a guide point or measurement alone.

- For a parallel guide, start on the body of an edge, move perpendicular and enter `150mm`. For a point, start at an endpoint in guide point mode and specify direction and distance.

- **Tools → Protractor** creates angled guides. Click the vertex and baseline, swing the ray, type `30` and confirm. **View → Guides** toggles visibility. **Edit → Delete Guides** removes guides.

![Parallel guide  ·  150 mm · 2 m → 3 m  ·  ×1.5](./assets/controls.svg)

- To calibrate the whole model, close all groups. In Measure mode click both ends of a known edge. After the second click type its true length, such as `3m`, press Return and accept the resize prompt.

- Every affected length scales by **target ÷ measured**. A 2 m reading corrected to 3 m multiplies all three dimensions by 1.5.

- To resize a subset, open its group first and measure inside it. Editing a component definition changes its linked instances. Use **Make Unique** first to isolate one.
