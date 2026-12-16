---
name: gimp-text-along-path
title: "Text along a path and rendered lettering"
description: "Bend glyph outlines along a selected Bézier guide and fill the generated path."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Text along Path", "Bézier", "Fill Paths", "Typography", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Text along Path"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-text-along-path.html"
  - title: "GIMP 3.0 — Paths and Text"
    url: "https://docs.gimp.org/3.0/en/gimp-using-paths-and-text.html"
---

# Text along a path and rendered lettering

The command produces a new path. Neither the guide nor the source text becomes a painted curved layer automatically.

`Layer > Text along Path`

1. First draw an open guide with **B**. Select it in Paths and select one text layer in Layers before invoking the command.
2. Inspect the new letter-shaped path. If it runs backward, redraw the guide from the opposite endpoint and regenerate.
3. Adjust source tracking or font size when glyphs bunch on tight bends. Smooth the guide handles to prevent abrupt rotations.

![Bézier guide · Source type · Curved glyphs](./assets/diagram.svg)

4. Select the generated outline, target a new transparent layer and choose `Edit > Fill Paths`. Hide the straight text layer.
5. Retain the original guide and text in XCF. A later change to either requires a fresh conversion and fill.
