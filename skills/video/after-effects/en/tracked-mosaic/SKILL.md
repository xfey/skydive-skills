---
name: after-effects-tracked-mosaic
title: "Mask tracking for localized effects"
description: "Choose a tracking method, correct Mask Path keys and confine Mosaic to the tracked area."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Track Mask", "Mosaic", "Mask Path", "pixelation"]
sources:
  - title: "Using the After Effects Mask Tracker"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-mask/rigid-mask-tracking.html"
  - title: "Stylize effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/stylize-effects.html"
---

# Mask tracking for localized effects

The lower copy supplies the untouched frame. Track the upper copy while it still has sharp detail.

1. Duplicate the footage with **Cmd+D** (Windows **Ctrl+D**). Use **Pen Tool (G)** to draw a closed mask around the target region on the upper layer. Start on a frame with clear edges.

2. Select the mask and choose `Animation > Track Mask`. Under **Tracker > Method**, select **Position** for translation, **Position, Scale & Rotation** for rigid motion or **Perspective** for changing planar angles.

![Moving patch · Mask · Track · Mosaic](./assets/diagram.svg)

3. Track the selected mask forward, return to the starting frame and track backward. Press **M** and correct **Mask Path** at occlusions one frame at a time.

4. Apply `Effect > Stylize > Mosaic` to the top copy. For 1920 × 1080 start at **Horizontal Blocks 96**, **Vertical Blocks 54** for 20 px squares. Fewer blocks give larger tiles.

5. Press **MM** and adjust **Mask Expansion** to cover exposed edges. For Mosaic, allow at least one tile of margin before feathering so the transition stays outside the target.

![Source region  /  Tracked mosaic](./assets/preview.png)
