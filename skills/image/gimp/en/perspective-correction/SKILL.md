---
name: gimp-perspective-correction
title: "Forward and corrective perspective grids"
description: "Map a rectangle into a quadrilateral or rectify converging lines."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Perspective", "Source plane", "Guide grid", "Rectified", "Transform"]
sources:
  - title: "GIMP 3.0 — Perspective"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-perspective.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# Forward and corrective perspective grids

Direction decides whether the grid describes the intended result or the distorted input.

`Tools > Transform Tools > Perspective` · **Shift+P**

1. Choose the layer target and enable enough grid lines to follow both sets of edges.
2. In the normal forward direction, drag each corner onto its intended destination. Inside drags move the grid.
3. For correction choose the backward direction. Fit the grid to the distorted quadrilateral in the source so the inverse transform straightens it.

![Source plane · Guide grid · Rectified](./assets/diagram.svg)

4. Keep corners in order. Crossing opposite sides creates a singular or folded mapping.
5. Allow expansion to retain outer pixels and confirm. Crop empty corners afterward or adjust the final aspect ratio separately.
