---
name: inkscape-bitmap-import
title: "Embedded and linked bitmap images"
description: "Control image storage, initial physical size and pixel interpolation."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Import", "Embed", "Link", "Image DPI"]
sources:
  - title: "Inkscape · Guide · Importing Pictures into a Document"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-pictures.html"
  - title: "Inkscape · 1.4.2 source · gdkpixbuf-input.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/gdkpixbuf-input.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Embedded and linked bitmap images

Control image storage, initial physical size and pixel interpolation.

1. Use **File → Import** (**⌘I**, **Ctrl+I**) to place a bitmap. Choose **Embed** to include its bytes in the SVG, increasing document size.

2. Choose **Link** to retain an external reference. Keep the referenced path accessible when moving the SVG. A missing link cannot supply pixels for tracing.

![Embedded and linked bitmap images · Source pixels · Embed · Link](./assets/controls.svg)

3. For **Image DPI**, choose file metadata or default import resolution. Initial width in inches equals pixel width divided by DPI. Scaling afterward changes effective resolution.

4. Choose smooth rendering for interpolated edges or blocky rendering to preserve visible pixel steps. Both keep the original raster dimensions.
