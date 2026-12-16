---
name: inkscape-svg-formats
title: "Inkscape, Plain and Optimized SVG"
description: "Preserve an editable master and select how much SVG metadata to retain for delivery."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Inkscape SVG", "Plain SVG", "Optimized SVG", "Scour"]
sources:
  - title: "Inkscape · Guide · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 source · svg.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/svg.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Inkscape, Plain and Optimized SVG

Preserve an editable master and select how much SVG metadata to retain for delivery.

1. Use **File → Save As** (**⇧⌘S**, **Ctrl+Shift+S**) for an Inkscape SVG master. It retains editor data such as guides, page definitions and live effect parameters.

2. Use **File → Save a Copy** (**⇧⌥⌘S**, **Ctrl+Shift+Alt+S**) for **Plain SVG**. This strips editor-specific data while retaining standard SVG artwork.

![Inkscape, Plain and Optimized SVG · Inkscape SVG · Plain SVG · Optimized SVG](./assets/controls.svg)

3. Choose **Optimized SVG** to run the Scour options. Higher numeric precision preserves geometry. ID shortening or removal can break external CSS and scripted references.

4. Retain the viewBox for scalable placement. Check linked images and fonts separately because stripping metadata does not package these dependencies.
