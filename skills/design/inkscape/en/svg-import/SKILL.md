---
name: inkscape-svg-import
title: "SVG placement and new pages"
description: "Import editable nodes, a separate page or an encapsulated SVG image."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["SVG import", "Editable objects", "Pages", "Image element"]
sources:
  - title: "Inkscape · Guide · Importing other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-other-formats.html"
  - title: "Inkscape · 1.4.2 source · svg.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/svg.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# SVG placement and new pages

Import editable nodes, a separate page or an encapsulated SVG image.

1. Use **File → Import** (**⌘I**, **Ctrl+I**) and select an SVG. Choose editable objects to bring its geometry into the current document tree.

2. Use the new-page option to retain a separate page rectangle. Inspect it with the **Pages Tool** because the two pages share document resources.

![SVG placement and new pages · Editable objects · New page · Image element](./assets/controls.svg)

3. Embed the SVG in an image element for self-contained placement. Link it to keep the content in an external file. Neither exposes its internal nodes on this canvas.

4. Choose a separate document to edit the source independently. Copy selected geometry from there when only part of the file is needed.
