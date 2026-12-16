---
name: logic-pro-marquee-selections
title: "Marquee ranges across tracks"
description: "Isolate a time range across lanes, omit individual tracks and split regions at both selection edges."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Marquee Tool", "Marquee Ruler", "Split"]
sources:
  - title: "Apple · Logic Pro · Select parts of regions"
    url: "https://support.apple.com/guide/logicpro/select-parts-of-regions-lgcpf7c0ae21/mac"
  - title: "Apple · Logic Pro · Assign tools"
    url: "https://support.apple.com/guide/logicpro/assign-tools-lgcp5b365bf4/mac"
---

# Marquee ranges across tracks

A marquee can begin and end inside regions and include empty time between them.

1. Assign `Marquee` in the Tracks area Command-click Tool menu. Hold **⌘** and drag horizontally for time and vertically for tracks.

2. For repeated edits enable `Logic Pro > Settings > General > Editing > Marquee Tool Click Zones`. The Pointer becomes a marquee over the lower half of a region.

3. `View > Marquee Ruler` adds a strip below the ruler. Drag there for a range across all tracks. **⇧-click** a track header to exclude or restore it.

![Marquee across nonadjacent tracks](./assets/diagram.svg)

4. Click inside the selection with the Pointer or press **⌥⌘T** to split at both edges. Use **⌥-drag** with the Pointer to copy just the selected material.

5. On a visible automation curve, dragging the selected segment vertically creates boundary points that isolate the level change.
