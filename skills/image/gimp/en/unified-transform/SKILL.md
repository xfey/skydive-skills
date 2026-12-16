---
name: gimp-unified-transform
title: "Unified Transform handles and pivot"
description: "Combine scale, rotation, shear and perspective in one resampling pass."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Unified Transform", "Pivot", "Shear", "Perspective", "Scale"]
sources:
  - title: "GIMP 3.0 — Unified Transform"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-unified-transform.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# Unified Transform handles and pivot

The pointer position chooses the operation. A single confirmation applies the combined transform.

`Tools > Transform Tools > Unified Transform` · **Shift+T**

1. Choose the layer, selection, path or image target first. Drag inside the grid to translate and outside it to rotate.
2. Drag square handles to scale. Use the scale constraint to preserve the ratio and the rotation constraint for 15° increments.
3. Drag an edge diamond for shear or the small diamond inside a corner square for perspective.

![Scale handles · Shear · Pivot](./assets/diagram.svg)

4. Move the central crosshair to position the pivot. Enable the corresponding from-pivot option to expand around that point.
5. Inspect clipping and interpolation before **Enter**. **Esc** cancels the preview without committing a partial transform.
