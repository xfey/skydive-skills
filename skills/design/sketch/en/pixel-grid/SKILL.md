---
name: sketch-pixel-grid
title: "Pixel preview, grid and rounding"
description: "Distinguish raster preview from the pixel grid and choose whole, half or quarter pixel snapping."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Pixel Grid", "Pixel Fitting", "Round to Pixel", "vector snapping"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Pixel preview, grid and rounding

**View → Canvas → Show Pixels on Zoom** (⌃P) shows rendered pixels above 100%. **Show Pixel Grid on Zoom** (⌃X) draws cell boundaries above 600%.

- Zoom past 600% and enable both. Compare each visible edge with the grid, including the outer edge of a centered border.

- For a centered 1 px stroke at 1×, an axis at x = 10 covers 9.5–10.5. Move that axis to 10.5 to cover a full pixel from 10 to 11.

![A one-pixel centered stroke straddles two cells at an integer coordinate](./assets/pixel-grid.svg)

- **Arrange → Fit Layers to Pixel Bounds** (⌃⌘X) toggles pixel fitting globally. Preview and grid visibility are independent of this setting.

- Use **Round to Pixel** (⇧⌘P) for the selection’s position and size. The Inspector button appears when fitting is active and rounding is possible.

- Press **Return** on a shape to edit points. Use **⌥1** for free placement, **⌥2** for whole pixels, **⌥3** for halves or **⌥4** for quarters.
