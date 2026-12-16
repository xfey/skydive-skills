---
name: inkscape-shape-builder
title: "Shape Builder region editing"
description: "Preview merged or erased regions before committing the result."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Shape Builder Tool", "X", "Add to the Shape", "Remove from Shape"]
sources:
  - title: "Inkscape · Guide · Boolean Operations"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/boolean-operations.html"
  - title: "Inkscape · 1.4.2 source · booleans-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/booleans-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Shape Builder region editing

Preview merged or erased regions before committing the result.

1. Select overlapping objects and press **X** for **Shape Builder**. Hover to highlight one bounded region at a time.

2. Choose **Add to the Shape**. Click a region to keep it or drag continuously across adjacent regions to join them. Start a separate gesture for a separate piece.

![Shape Builder region editing · Input regions · Add regions · Erase regions](./assets/controls.svg)

3. Use **Remove from Shape** to erase regions. Hold **Shift** to reverse the current mode temporarily. Once regions are explicitly kept, untouched pieces can be omitted.

4. Release the drag, then press **Enter** or **Accept** to finish. **Esc** cancels an active gesture first, then exits an idle session without applying it.
