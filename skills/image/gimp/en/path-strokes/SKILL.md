---
name: gimp-path-strokes
title: "Path strokes, fills and SVG exchange"
description: "Render an editable path with line styles or a paint tool and exchange its geometry."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Stroke Paths", "Fill Paths", "SVG", "Line styles", "Selections"]
sources:
  - title: "GIMP 3.0 — Stroke Paths"
    url: "https://docs.gimp.org/3.0/en/gimp-path-stroke.html"
  - title: "GIMP 3.0 — Fill Paths"
    url: "https://docs.gimp.org/3.0/en/gimp-path-fill.html"
  - title: "GIMP 3.0 — Paths and SVG files"
    url: "https://docs.gimp.org/3.0/en/gimp-using-paths-and-svg.html"
---

# Path strokes, fills and SVG exchange

The path is separate from the pixels drawn along it. Later node edits leave existing painted strokes in place.

`Edit > Stroke Paths`

1. First select the path in `Windows > Dockable Dialogs > Paths` and target a transparent layer. Clear any limiting selection.
2. For a line stroke set width, caps, joins and a dash pattern. A round join avoids spikes at acute corners.
3. For a brush stroke choose a paint tool and set its brush beforehand. Enable dynamics emulation to vary a simulated stroke.

![Geometry · Dash pattern · Brush stroke](./assets/diagram.svg)

4. Use `Edit > Fill Paths` for a closed interior. The path-to-selection button also converts geometry into a maskable area.
5. Use the Paths context menu to import or export SVG paths. Stroke pixels, colors and layer effects travel separately from path data.
