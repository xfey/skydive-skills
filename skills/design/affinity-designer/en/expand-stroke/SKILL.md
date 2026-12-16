---
name: affinity-designer-expand-stroke
title: "Expand Stroke and editable boundaries"
description: "Turn a vector stroke into filled geometry for edge editing and SVG output."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Centerline", "Expand Stroke", "Edit boundary", "Convert to Curves"]
sources:
  - title: "Affinity Designer 2 · Expand stroke"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/expandStroke.html"
  - title: "Affinity Designer 2 · Converting objects to curves"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/converttocurves.html"
  - title: "Affinity Designer 2 · Stroke panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/strokePanel.html"
---

# Expand Stroke and editable boundaries

Turn a vector stroke into filled geometry for edge editing and SVG output.

1. Select a stroked path with **Move Tool (V)**. In **Window > Stroke**, finalize width, joins, caps and pressure. Keep a duplicate if the centerline will need future adjustment.

2. Choose **Layer > Expand Stroke**. The stroke’s visible boundaries form closed filled paths. On a filled shape the outline separates from the original fill.

![Expand Stroke and editable boundaries · Centerline · Expand Stroke · Edit boundary](./assets/controls.svg)

3. With **Node Tool (A)** move a node on one edge independently of the opposite edge. The expanded thickness is geometry. Changing stroke width now applies a stroke to the resulting outline.

4. Use **Layer > Convert to Curves** to expose a live shape’s path while keeping its stroke editable. Expand for fixed edges before SVG export. Pixel brush marks cannot be expanded into paths.
