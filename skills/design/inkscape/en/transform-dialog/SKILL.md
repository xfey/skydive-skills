---
name: inkscape-transform-dialog
title: "Numeric transforms and matrices"
description: "Apply a measured displacement, scale each item or edit affine transform coefficients."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Transform", "Relative move", "Scale", "Matrix"]
sources:
  - title: "Inkscape · Guide · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 source · transformation.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/transformation.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Numeric transforms and matrices

Apply a measured displacement, scale each item or edit affine transform coefficients.

1. Open **Object → Transform** with **⇧⌘M** (**Ctrl+Shift+M**). In **Move**, enable **Relative move** for offsets or disable it for coordinates.

2. In **Scale**, choose a length unit or percent. Enable proportional scaling and enter 125% for a factor of 1.25.

![Numeric transforms and matrices · Relative move · 125% scale · Affine matrix](./assets/controls.svg)

3. Use **Apply to each object separately** to scale or rotate about individual centers. Disable it to transform the selection as one layout.

4. Under **Matrix**, SVG coefficients give **x′ = ax + cy + e**, **y′ = bx + dy + f**. **Edit current matrix** edits the existing transform instead of composing another.
