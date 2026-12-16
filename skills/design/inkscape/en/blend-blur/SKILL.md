---
name: inkscape-blend-blur
title: "Blend modes, group opacity and blur"
description: "Control overlap compositing and the extent of soft edges."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Blend mode", "Multiply", "Screen", "Blur", "Opacity"]
sources:
  - title: "Inkscape · Guide · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 source · fill-and-stroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/fill-and-stroke.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Blend modes, group opacity and blur

Control overlap compositing and the extent of soft edges.

1. Open **Object → Fill and Stroke** (**⇧⌘F**, **Ctrl+Shift+F**). Select the upper item and compare blend modes over a colored backdrop.

2. For opaque normalized channels, Multiply gives **a × b** and Screen gives **1 − (1 − a)(1 − b)**. White is neutral for Multiply and black for Screen.

![Blend modes, group opacity and blur · Multiply · Screen · Blur](./assets/controls.svg)

3. Group with **⌘G** (**Ctrl+G**) and lower group opacity to fade the composite once. Lowering each object separately builds opacity at overlaps.

4. Increase **Blur** for softer edges. If the halo ends abruptly, inspect the filter region in **Filters → Filter Editor** and expand its bounds.
