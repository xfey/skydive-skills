---
name: gimp-warp-liquify
title: "Warp Transform and liquid deformation"
description: "Push, inflate and smooth local pixels with reversible strokes before applying."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Warp Transform", "Liquify", "Liquid Rescale", "Move pixels", "Smooth warping"]
sources:
  - title: "GIMP 3.0 — Warp Transform"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-warp.html"
  - title: "GIMP 3.0 — Search and Run a Command"
    url: "https://docs.gimp.org/3.0/en/gimp-help-search-and-run.html"
---

# Warp Transform and liquid deformation

Warp is the built-in brush-based liquify tool. Liquid Rescale is a separate optional seam-carving plug-in whose availability depends on the build.

`Tools > Transform Tools > Warp Transform` · **W**

1. Select one pixel layer. Start with a brush wider than the feature and low strength for incremental displacement.
2. Use **Move pixels** with short strokes. Grow and Shrink expand or contract around the brush center. Swirl changes angular position.
3. Use motion-based strokes for drag control. Periodic application builds displacement even while stationary.

![Push · Inflate · Smooth](./assets/diagram.svg)

4. Smooth warping relaxes abrupt transitions. Erase warping returns painted areas toward their initial positions within this operation.
5. Press **Enter** to render or **Esc** to cancel. Search **/** for Liquid Rescale only if a compatible plug-in is installed.
