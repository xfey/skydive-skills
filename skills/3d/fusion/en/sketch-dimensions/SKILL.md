---
name: fusion-sketch-dimensions
title: "Driving and driven sketch dimensions"
description: "Constrain a length or angle, report a dependent value and reference it in another expression."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Sketch Dimension", "Driving", "Driven"]
sources:
  - title: "Autodesk Fusion · Dimensions in sketches"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-SKETCH-CREATE-DIMENSIONS.htm"
  - title: "Autodesk Fusion · Dimension sketch geometry"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CREATE-DIMENSIONS.htm"
  - title: "Autodesk Fusion · Expressions and parameters in dimensions"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-715E7B9F-453B-4660-BC8B-E0C7B0E2ED80.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Driving and driven sketch dimensions

Press **D** in a sketch for **Create → Sketch Dimension**. Pick geometry, move the pointer to set the measurement direction and click to place the value.

- Select one segment for length, two nonparallel lines for angle or two points for distance. Move outside the points horizontally or vertically to switch the projected dimension.

- A **Driving** dimension solves geometry from a number or expression. Enter a user parameter or click another dimension in the active input field to reference its parameter.

![Dimension dependencies](./assets/controls.svg)

- If another driving dimension would overconstrain the sketch, use **Driven**. Parentheses mark a measured result, such as the diagonal of a 30 × 40 rectangle.

- Right-click a dimension for **Toggle Driven** or **Toggle Driving**. Release competing constraints before driving it. A downstream feature can read a driven value even though that value is read-only.
