---
name: after-effects-route-stroke-styling
title: "Shape strokes — dashes, offset loops and taper"
description: "Calculate a seamless dash cycle and adjust stroke width along a shared path."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Dashes", "Taper", "Offset", "stroke width"]
sources:
  - title: "Paint and path operations, Shape attributes for shape layers"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
  - title: "How to taper shape strokes"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/taper-shape-strokes/taper-shape-strokes.html"
---

# Shape strokes — dashes, offset loops and taper

A dash cycle is the sum of all Dash and Gap lengths in the pattern. Taper changes width along the path independently of this spacing.

1. Expand **Contents** on a shape layer. Select a path group and use **Add > Stroke** if needed. For an open path disable **Fill**.

2. Expand `Contents > Shape 1 > Stroke 1 > Dashes`. Click **+** until both **Dash** and **Gap** appear. Set them to **18** and **12**. Choose **Round Cap** under **Line Cap**.

![One period = 18 + 12 · Offset 0 · Offset 15 · Offset 30](./assets/diagram.svg)

3. Key **Offset** linearly from **0** to **30** over 12 frames. **Option-click** (Windows **Alt-click**) its stopwatch and enter `loopOut("cycle")`. Use −30 to reverse.

4. To vary the width of a separate solid stroke, choose **Add > Stroke** in the same group. Put it below the dashed stroke and increase **Stroke Width** so both remain visible.

5. Expand **Taper** on the base stroke. Use percentage units, **Start Length 40%** and **Start Width 0%**. A zero length disables the taper even when width is zero.
