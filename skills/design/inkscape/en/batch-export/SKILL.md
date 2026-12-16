---
name: inkscape-batch-export
title: "Batch export targets and filename rules"
description: "Export separate objects, layers or pages with multiple formats and resolutions."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Batch Export", "Layers", "Pages", "Suffix"]
sources:
  - title: "Inkscape · Guide · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 source · export-batch.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/export-batch.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Batch export targets and filename rules

Export separate objects, layers or pages with multiple formats and resolutions.

1. Open **File → Export → Batch Export** (**⇧⌘E**, **Ctrl+Shift+E**). Choose objects from the selection, layers or pages as the batch source.

2. Check the target thumbnails. Assign meaningful object labels or page names because they contribute to filenames. Uncheck unwanted entries.

![Batch export targets and filename rules · Target pages · Format rows · Separate files](./assets/controls.svg)

3. Add a row per format or scale and set raster DPI where applicable. Give each variation a distinct suffix so different resolutions do not share a name.

4. Choose directory and prefix, then review overwrite behavior. With n checked items and m output rows, expect up to **n × m** files.
