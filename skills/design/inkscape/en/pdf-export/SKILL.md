---
name: inkscape-pdf-export
title: "PDF pages, fonts and rasterized effects"
description: "Preserve searchable text or freeze glyph shapes while controlling filter resolution."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["PDF", "Embed fonts", "Convert text to paths", "Rasterize filter effects"]
sources:
  - title: "Inkscape · Guide · Exporting a PDF File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-pdf.html"
  - title: "Inkscape · 1.4.2 source · cairo-renderer-pdf-out.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/cairo-renderer-pdf-out.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# PDF pages, fonts and rasterized effects

Preserve searchable text or freeze glyph shapes while controlling filter resolution.

1. Use **File → Save a Copy** (**⇧⌥⌘S**, **Ctrl+Shift+Alt+S**) and choose PDF. Set page order and bleed with the Pages Tool beforehand for multipage output.

2. Choose **Embed fonts** to retain text where font embedding is supported. **Convert text to paths** preserves outlines without requiring the font but removes normal text search.

![PDF pages, fonts and rasterized effects · PDF pages · Embed fonts · Text outlines](./assets/controls.svg)

3. The LaTeX option omits text from the PDF and writes a companion file for typesetting. Keep both outputs together for inclusion in a LaTeX document.

4. Enable **Rasterize filter effects** for SVG effects unsupported by PDF. Set rasterization DPI for those regions, for example 300 for print at final size. Vector paths remain scalable.
