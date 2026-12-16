---
name: gimp-mypaint-brush
title: "MyPaint brush radius and pigment response"
description: "Tune a MyPaint preset without confusing its controls with standard brush dynamics."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["MyPaint Brush", "Footprint", "Pressure", "Erase", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — MyPaint Brush"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-mypaint-brush.html"
  - title: "GIMP 3.0 — MyPaint Brushes Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-mypaint-brush-dialog.html"
---

# MyPaint brush radius and pigment response

MyPaint brushes carry their own response settings. A standard GIMP brush tip uses a different engine.

`Tools > Paint Tools > MyPaint Brush` · **Y**

1. Choose a preset from `Windows > Dockable Dialogs > MyPaint Brushes`. Compare slow and fast strokes at equal pressure.
2. Adjust radius for footprint. Compare against the canvas because the preset can vary stroke width with pressure.
3. Base opacity multiplies the preset’s opacity. **1.0** preserves its base response and **0.5** halves it.

![Footprint · Pressure · Erase](./assets/diagram.svg)

4. Raise hardness for a firmer edge. Choose erasing to use the same stroke character for subtracting paint on an alpha layer.
5. Switch back to **P** for standard GIMP dynamics. Keep experimental strokes on a separate layer to judge accumulated opacity.
