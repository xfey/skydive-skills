---
name: logic-pro-snap-drag-modes
title: "Snap offsets and region drag modes"
description: "Preserve timing offsets, trim overlaps or move adjacent regions as a block when closing gaps."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Snap", "Drag", "Shuffle", "X-Fade"]
sources:
  - title: "Apple · Logic Pro · Snap items to the grid"
    url: "https://support.apple.com/guide/logicpro/snap-items-to-the-grid-lgcpf7c0f66a/mac"
  - title: "Apple · Logic Pro · Control positioning with drag modes"
    url: "https://support.apple.com/guide/logicpro/control-positioning-with-drag-modes-lgcpf7c0a2ec/mac"
---

# Snap offsets and region drag modes

Snap determines where an edit lands. Drag determines what happens to its neighbors.

1. In the Tracks area `Snap` menu choose `Smart` for zoom-dependent steps or `Bar` or `Beat` for a fixed musical unit.

2. `Snap Regions to Absolute Value` puts starts on grid lines. Relative snapping moves a region starting 12 ticks late to another position 12 ticks late.

3. Under `Drag`, `Overlap` retains both boundaries. `No Overlap` shortens the earlier region where the later one starts.

![Same drop, different boundaries](./assets/diagram.svg)

4. `X-Fade` adds a crossfade over the shared audio interval. Drag farther across the boundary for a longer transition.

5. `Shuffle L` closes toward the previous region, `Shuffle R` toward the next. Dropping one region onto another in shuffle mode exchanges their positions.
