---
name: gimp-gegl-operation
title: "GEGL operation browser and filter presets"
description: "Access installed operations outside the Filters menu and reuse parameters."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["GEGL Operation", "Find operation", "Parameters", "Layer effect", "Filters"]
sources:
  - title: "GIMP 3.0 — GEGL Operation"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-gegl.html"
  - title: "GIMP 3.0 — Common Features"
    url: "https://docs.gimp.org/3.0/en/gimp-filters-common.html"
  - title: "GIMP 3.0 — Layer Effects"
    url: "https://docs.gimp.org/3.0/en/gimp-using-layer-effects.html"
---

# GEGL operation browser and filter presets

The available list depends on the installed GEGL operations. Different operations expose different controls.

`Tools > GEGL Operation`

1. Select a drawable and choose an operation from the selector. In 3.0 search **/** can also locate GEGL actions directly.
2. Limit the input with a selection when needed. Check the preview around the boundary because a neighborhood filter can sample nearby pixels.
3. Use split view when offered and move the divider over an important transition. Adjust the operation’s own controls before changing blending opacity.

![Find operation · Parameters · Layer effect](./assets/diagram.svg)

4. Where presets are offered, use the plus beside the preset selector to save named settings. Recall them for another layer and adapt pixel-based radii.
5. Leave Merge Filter unchecked for an editable fx entry when supported. Operations with additional input images may require a merged result.
