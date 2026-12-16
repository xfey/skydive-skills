---
name: inkscape-pdf-import
title: "PDF pages, font substitution and import modes"
description: "Choose the page box, text strategy and level of editability for imported PDFs."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["PDF Import Settings", "Internal import", "Cairo", "Font substitution"]
sources:
  - title: "Inkscape · Guide · Importing other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-other-formats.html"
  - title: "Inkscape · 1.4.2 source · pdf-input.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/pdfinput/pdf-input.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# PDF pages, font substitution and import modes

Choose the page box, text strategy and level of editability for imported PDFs.

1. Open a PDF with **File → Open** (**⌘O**, **Ctrl+O**). In **PDF Import Settings** choose the pages and clipping box. A crop box can omit printable content beyond it.

2. Choose **Internal import** for editable objects. Inspect the font list and decide whether to retain names, substitute installed fonts or draw text as shapes.

![PDF pages, font substitution and import modes · Page range · Editable text · Glyph outlines](./assets/controls.svg)

3. Embed imported images for portability. Higher precision for gradient mesh approximation can produce more geometry.

4. Compare the Cairo import option for appearance fidelity. Text can arrive as reusable glyph outlines and complex content can become rasterized, limiting text editing.
