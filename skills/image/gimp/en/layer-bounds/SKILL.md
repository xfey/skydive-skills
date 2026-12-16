---
name: gimp-layer-bounds
title: "Layer boundaries and automatic paint expansion"
description: "Add room around existing pixels or let a paint tool enlarge the layer on contact."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Layer Boundary Size", "Expand Layers", "Layers to Image Size", "Offsets", "Layers"]
sources:
  - title: "GIMP 3.0 — Layer Boundary Size"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-resize.html"
  - title: "GIMP 3.0 — Layers to Image Size"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-resize-to-image.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# Layer boundaries and automatic paint expansion

A layer can be smaller than the canvas. Changing its boundary adds or removes workspace without scaling the existing pixels.

`Layer > Layer Boundary Size`

1. Enable `View > Show Layer Boundary`. Compare the layer rectangle with the active selection when brush marks stop at an edge.
2. Enter the new width and height. Use the position preview or center control to distribute the extra space around existing pixels.
3. Choose transparency for new space on an alpha layer. Shrinking past existing content can discard pixels on the affected side.

![Layer extent · Expand · Canvas size](./assets/diagram.svg)

4. Use `Layer > Layers to Image Size` to match selected layer boundaries to the canvas. Off-canvas pixels can be clipped by this command.
5. In 3.0 enable **Expand Layers** in supported paint tool options to grow the layer while painting. In 2.10 enlarge the boundary first.
