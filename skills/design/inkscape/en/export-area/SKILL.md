---
name: inkscape-export-area
title: "Page, drawing, selection and custom export"
description: "Set file bounds independently of which overlapping objects are rendered."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Export", "Page", "Document", "Selection", "Custom"]
sources:
  - title: "Inkscape · Guide · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 source · export-single.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/export-single.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Page, drawing, selection and custom export

Set file bounds independently of which overlapping objects are rendered.

1. Use **File → Export** (**⇧⌘E**, **Ctrl+Shift+E**) and **Single File**. Choose **Page** for fixed page bounds, including intentional whitespace.

2. **Document** (the Drawing area) fits the visible artwork, including off-page material. **Selection** uses the combined bounds of selected objects.

![Page, drawing, selection and custom export · Page area · Selection bounds · Custom crop](./assets/controls.svg)

3. Enable **Export Selected Only** when other objects crossing that rectangle should be excluded. An area choice alone can include overlapping artwork.

4. Use **Custom** for exact limits. Enter coordinates or width and height in the chosen unit. Inspect the preview before choosing format and filename.
