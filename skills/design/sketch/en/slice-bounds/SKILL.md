---
name: sketch-slice-bounds
title: "Slice bounds, trimming and isolation"
description: "Export a fixed rectangle, exclude unrelated overlaps and preserve or trim transparent margins."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Slice", "Trim Transparent Pixels", "Export Group Contents Only", "Background Color"]
sources:
  - title: "Importing & exporting"
    url: "https://www.sketch.com/docs/designing/importing-and-exporting/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# Slice bounds, trimming and isolation

Use **Insert → Slice** (E) and drag a rectangle or click a layer to fit its bounds. Slice moved from **S** to **E** in Athens (2025.1). In 2026.4 **S** inserts a Section.

- Move or resize the slice like a layer. It captures visible content within its rectangle, including unrelated layers crossing the edge.

- Place the slice inside the intended group. Enable **Inspector → Export Group Contents Only** to exclude overlapping content outside that group.

![The slice includes an overlapping neighbor until group isolation is enabled](./assets/slice-bounds.svg)

- **Trim Transparent Pixels** crops empty outer rows and columns. Keep it off for equal-size assets that depend on transparent padding.

- Use **Background Color** to render a backdrop into the export. An opaque background fills the formerly transparent margins.

- Rename the slice **Icons/Arrow** in the Layer List to create an Icons folder and an Arrow file. Add export rows for each scale before **Export Selected**.
