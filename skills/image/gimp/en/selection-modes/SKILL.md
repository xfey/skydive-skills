---
name: gimp-selection-modes
title: "Selection arithmetic and fixed geometry"
description: "Combine rectangles and ellipses while controlling size, origin and proportions."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Rectangle Select", "Ellipse Select", "Fixed ratio", "Intersection", "Selections"]
sources:
  - title: "GIMP 3.0 — Rectangle Selection"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-rect-select.html"
  - title: "GIMP 3.0 — Ellipse Selection"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-ellipse-select.html"
  - title: "GIMP 3.0 — Selection Tools"
    url: "https://docs.gimp.org/3.0/en/gimp-tools-selection.html"
---

# Selection arithmetic and fixed geometry

Modifiers held before pressing the mouse choose the selection operation. Those pressed after the drag starts change geometry.

`Tools > Selection Tools > Rectangle Select` · **R**

1. Use **E** for an ellipse. In Tool Options set a fixed ratio such as **3:2** or a fixed size in pixels.
2. Start with Replace. Hold **Shift** before the next drag to add another area.
3. Use **Cmd** (Windows/Linux **Ctrl**) before dragging to subtract. Add **Shift** to keep only the intersection.

![Add · Subtract · Intersect](./assets/diagram.svg)

4. After starting a fresh drag, hold **Shift** to constrain proportions or **Cmd** (Windows/Linux **Ctrl**) to expand from the center.
5. Refine position and size numerically before pressing **Enter**. Use the mode buttons when keyboard timing gets in the way.
