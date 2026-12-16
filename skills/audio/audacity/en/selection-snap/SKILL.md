---
name: audacity-selection-snap
title: "Selection times and snap grids"
description: "Enter exact endpoints, center a duration or snap clip edges to a time grid."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Selection Toolbar", "Snapping Toolbar", "Snap"]
sources:
  - title: "Audacity Manual · Selection Toolbar"
    url: "https://manual.audacityteam.org/man/selection_toolbar.html"
  - title: "Audacity Manual · Snapping Toolbar"
    url: "https://manual.audacityteam.org/man/snapping_toolbar.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Selection times and snap grids

The selection readout and the drag grid have separate resolutions. At 48 kHz, 1 ms spans 48 samples.

1. In `View > Toolbars > Selection Toolbar`, open the gear and choose `Start and End of Selection` to enter both boundaries.

2. Use `Start and Length of Selection` to build forward or `Length and End of Selection` to work backward from a fixed end.

3. In `Length and Center of Selection`, a 2 s span centered at 5 s selects 4–6 s. Use the field’s drop-down to display samples for exact counts.

![Endpoints 4 → 6 s · Center and span 5 s ± 1 s · Nearest second 5.8 → 6 s](./assets/diagram.svg)

4. Edit individual digits with ↑/↓. Typed boundaries use the field’s resolution even with snapping disabled.

5. On `Snapping Toolbar`, enable `Snap` and pick a grid. Both dragged boundaries snap. Grab the left or right half of a clip header to snap that edge.
