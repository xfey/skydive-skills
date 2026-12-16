---
name: gimp-text-outlines
title: "Text outlines and independent strokes"
description: "Convert glyph contours into a reusable path and paint an outline on its own layer."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Text to Path", "Stroke Paths", "Text layer", "Outline", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Text to Path"
    url: "https://docs.gimp.org/3.0/en/gimp-layer-text-to-path.html"
  - title: "GIMP 3.0 — Stroke Paths"
    url: "https://docs.gimp.org/3.0/en/gimp-path-stroke.html"
---

# Text outlines and independent strokes

Text to Path makes a snapshot of glyph geometry. The original text remains editable.

`Layer > Text to Path`

1. First select a single text layer. The command appears in the Layer menu for that layer type.
2. In `Windows > Dockable Dialogs > Paths` select the new contour. Toggle its eye to inspect inner counters and outer edges.
3. Create a transparent layer above the text and clear any selection. Use `Edit > Stroke Paths` for width and join style.

![Live type · Contours · Stroke](./assets/diagram.svg)

4. The stroke straddles the contour. Place it below opaque text to hide its inner half, doubling the width for a desired outside thickness.
5. After editing the wording regenerate the path and repaint the stroke. Hide the path overlay before judging actual edge weight.
