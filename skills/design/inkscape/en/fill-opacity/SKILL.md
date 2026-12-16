---
name: inkscape-fill-opacity
title: "Fill, stroke and alpha channels"
description: "Separate paint transparency from whole-object opacity and unset paint."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Fill and Stroke", "RGBA", "Alpha", "Opacity"]
sources:
  - title: "Inkscape · Guide · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 source · fill-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/fill-style.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Fill, stroke and alpha channels

Separate paint transparency from whole-object opacity and unset paint.

1. Open **Object → Fill and Stroke** with **⇧⌘F** (**Ctrl+Shift+F**). Choose **Fill** for the interior or **Stroke paint** for the outline.

2. Choose flat color and edit **RGBA** as four hexadecimal pairs. The last pair runs from **00** transparent to **ff** opaque. **80** is approximately half opacity.

![Fill, stroke and alpha channels · Fill paint · Stroke paint · Object opacity](./assets/controls.svg)

3. Paint alpha affects only that channel. Object opacity fades the composited fill, stroke and markers together. Two successive 50% factors yield 25% for an isolated paint.

4. Choose the X for no paint. Unsetting a property allows inheritance from a parent. **Shift+X** swaps fill and stroke paint.
