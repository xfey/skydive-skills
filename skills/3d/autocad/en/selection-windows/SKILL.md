---
name: autocad-selection-windows
title: "Window, crossing, polygon and lasso selection"
description: "Control whether a selection must contain an object or only touch it."
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Crossing Polygon", "SELECT", "PICKAUTO", "WP", "CP", "W", "C", "Lasso"]
sources:
  - title: "AutoCAD · SELECT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-0DD5DA73-9DC5-4424-8FED-7BBE3BE52A4D.htm"
  - title: "AutoCAD · PICKAUTO (System Variable)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-7BAAA374-8409-4296-B520-C5355941C836.htm"
  - title: "AutoCAD · About Selecting Multiple Objects"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Core/files/GUID-531FB60D-833B-4813-927A-42275CF6777D.htm"
  - title: "AutoCAD for Mac · About Selecting Multiple Objects"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-531FB60D-833B-4813-927A-42275CF6777D.htm"
---

# Window, crossing, polygon and lasso selection

At **Select objects**, click empty space then a second corner. Left to right gives **Window** (solid blue). Right to left gives **Crossing** (dashed green) with default colors.

- Type `W` to require complete enclosure or `C` to include anything crossed, independent of direction. Both include objects wholly inside.

- `WP` draws a Window Polygon and `CP` a Crossing Polygon. Click successive corners, avoid self-intersection and press **Enter** to close.

![Contained / W · Crossed too / C · Path only / F](./assets/controls.svg)

- `F` draws an open **Fence**. It selects only objects crossed by its segments, even when the path loops around other objects.

- With `PICKAUTO` bit 4 enabled, press and drag in empty space for a lasso. **Space** cycles Window, Crossing and Fence during the drag.

- `R` switches to Remove and `A` to Add. Finish with **Enter**. `P` retrieves the previous set at a later selection prompt.
