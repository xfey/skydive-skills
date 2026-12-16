---
name: logic-pro-live-loops
title: "Live Loops launch timing and performance recording"
description: "Quantize cell and scene launches, hand tracks back to the timeline and capture a performance as regions."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Live Loops", "Quantize Start", "Cells", "Scenes"]
sources:
  - title: "Apple · Logic Pro · Start and stop cells"
    url: "https://support.apple.com/guide/logicpro/start-and-stop-cells-lgcpb461e752/mac"
  - title: "Apple · Logic Pro · How the Live Loops grid and Tracks area interact"
    url: "https://support.apple.com/guide/logicpro/live-loops-grid-tracks-area-interact-lgcp0952ea48/mac"
  - title: "Apple · Logic Pro · Record a Live Loops performance"
    url: "https://support.apple.com/guide/logicpro/record-a-live-loops-performance-lgcp1bc339cf/mac"
---

# Live Loops launch timing and performance recording

Each horizontal row shares one track and channel strip. A vertical scene can trigger several tracks together.

1. Click the Live Loops Grid and Tracks Area buttons above the headers to show both views. Drag a region into an empty cell on a compatible track.

2. Set `Quantize Start` at the upper right of the grid. With one bar selected, a queued cell flashes until the next bar. Off launches immediately.

3. Control-click a cell and choose `Playback > Quantize Start` to override the grid. A scene launch uses the scene trigger’s quantization instead of individual cell settings.

![Queued scene on the next bar](./assets/diagram.svg)

4. Starting a cell takes over that track. Use the divider arrow pointing toward the Tracks area to return that row to timeline playback.

5. Enable `Enable Performance Recording` (**⌃P**), turn Cycle off and press **R**. Trigger scenes or cells, then stop. The Tracks area contains editable regions for the performance.
