---
name: after-effects-clone-clean-frame
title: "Clone Stamp source time, alignment and stroke duration"
description: "Choose a fixed or advancing source frame and limit paint strokes to a time range."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Clone Stamp", "Lock Source Time", "Paint", "clean plate"]
sources:
  - title: "Use After Effects Brush, Clone Stamp, and Eraser Paint tools"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/paint-tools-and-paint-strokes/paint-tools-brush-clone-stamp.html"
---

# Clone Stamp source time, alignment and stroke duration

For a locked camera and stationary background, borrow the same patch from just before the obstruction.

1. Double-click the footage to open the **Layer** panel. Open `Window > Paint` and `Window > Brushes`. Choose the **Clone Stamp Tool**.

2. Set **Duration > Custom** to the length of the obstruction, for example **8 frames**. Enable **Aligned** and **Lock Source Time**. Select the same footage layer as the source.

![Fixed sample time · Clean source · Obstruction · Patch](./assets/diagram.svg)

3. Move to the last clean frame. **Option-click** (Windows **Alt-click**) the patch center to sample it. Check **Source Time** in Paint.

4. Go to the first damaged frame. Place the brush at the same coordinates, using the clone source overlay to line up edges. Paint short strokes with a soft rim.

5. Expand **Paint** on the layer to trim individual stroke bars if the obstruction ends early. Unlock source time only for a patch that should advance with the video, then adjust **Source Time Shift**.
