---
name: gimp-cage-transform
title: "Cage Transform boundary and deformation"
description: "Redistribute pixels inside a closed polygon with movable control points."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Cage Transform", "Outline", "Vertices", "Deformed cage", "Transform"]
sources:
  - title: "GIMP 3.0 — Cage Transform"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-cage.html"
  - title: "GIMP 3.0 — Transform Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-transform.html"
---

# Cage Transform boundary and deformation

Editing the cage defines its footprint. Deforming it redistributes the enclosed pixels.

`Tools > Transform Tools > Cage Transform` · **Shift+G**

1. Place points just outside the affected area. Space them closely where the contour must bend sharply.
2. Click the starting point to close. GIMP calculates the mapping and switches to deformation mode.
3. Drag a vertex to deform the region. Box-select adjacent points to move a boundary segment together.

![Outline · Vertices · Deformed cage](./assets/diagram.svg)

4. Switch back to cage editing to revise the original outline. Avoid crossing segments when reshaping it.
5. Inspect areas vacated by the cage and compare the option to fill its original position with color. Press **Enter** to commit.
