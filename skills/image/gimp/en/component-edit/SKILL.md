---
name: gimp-component-edit
title: "Decompose, edit and recompose components"
description: "Isolate a color-model component for filtering and return it to the original image."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Decompose", "Compose", "Recompose", "LAB", "HSV"]
sources:
  - title: "GIMP 3.0 — Decompose"
    url: "https://docs.gimp.org/3.0/en/plug-in-decompose.html"
  - title: "GIMP 3.0 — Recompose"
    url: "https://docs.gimp.org/3.0/en/plug-in-recompose.html"
  - title: "GIMP 3.0 — Compose"
    url: "https://docs.gimp.org/3.0/en/plug-in-compose.html"
---

# Decompose, edit and recompose components

Decompose creates grayscale components. Recompose uses their stored connection to the source.

`Colors > Components > Decompose`

1. Select RGB, HSV or LAB and request components as layers. Keep the original image open.
2. In LAB select L for lightness. In HSV, Value describes the maximum color component and behaves differently from L.
3. Edit only the intended component. Preserve dimensions, layer order and all other components so reconstruction remains aligned.

![Color model · Components · Recombine](./assets/diagram.svg)

4. From the decomposed image use `Colors > Components > Recompose` to update the original drawable. Duplicate the source beforehand for comparison.
5. Use `Colors > Components > Compose` instead to explicitly assign compatible grayscale sources and build a new color result.
