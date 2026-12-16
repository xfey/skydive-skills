---
name: reaper-snap-offset
title: "Grid snapping and item snap offsets"
description: "Align an internal transient to the grid without trimming away its lead-in."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Snap", "Grid", "Snap offset"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 141"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=141"
  - title: "REAPER Videos · The Snap Offset"
    url: "https://www.reaper.fm/videos.php#x4Snx3xV-cA"
---

# Grid snapping and item snap offsets

1. Right-click the magnet button or press **⌥L** (**Alt+L**) for `Snap/Grid Settings`. Toggle snap with **⌥S** (**Alt+S**).

2. Set the grid division. At 4/4 a 1/8 grid gives eight equal steps per bar. Enable snapping to grid lines and choose whether grid visibility governs snapping.

3. Adjust snap distance in pixels. Zooming in reduces the time span covered by that distance. Disable competing item-edge targets for grid-only moves.

![Anchor on the attack](./assets/diagram.svg)

4. Select the item and position the edit cursor at the attack. Run `Item: Set snap offset to cursor` from **?** in `Main`.

5. Drag the item body. Its offset marker catches a grid line with the lead-in extending to the left. Hold **Shift** while dragging to bypass snapping temporarily.

6. Press **F2** and set `Snap offset` to zero to restore alignment by the item start. This leaves `Start in source` unchanged.
