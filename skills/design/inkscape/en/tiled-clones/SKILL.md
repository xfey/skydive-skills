---
name: inkscape-tiled-clones
title: "Tiled clone symmetry and shifts"
description: "Generate linked arrays with per-row and per-column transformations."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Create Tiled Clones", "Symmetry", "Shift", "Trace"]
sources:
  - title: "Inkscape · Guide · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 source · clonetiler.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/clonetiler.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Tiled clone symmetry and shifts

Generate linked arrays with per-row and per-column transformations.

1. Select one original or group. Open **Edit → Clone → Create Tiled Clones**. Choose **P1** for simple translation or a symmetry group with rotations or reflections.

2. Set rows and columns or the physical area to fill. In **Shift**, values are additional percentages of tile width or height. X shift of 50% per row staggers rows.

![Tiled clone symmetry and shifts · P1 translation · Shift by row · Scale by column](./assets/controls.svg)

3. Set scale and rotation increments separately for rows and columns. Use **Trace** to vary clone properties from the image beneath the array.

4. Press **Create**. The first clone may cover the original. Use **Shift+D** to reselect the source and **Remove** to clear sibling tiles. **Reset** clears settings.
