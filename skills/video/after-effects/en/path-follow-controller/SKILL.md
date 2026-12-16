---
name: after-effects-path-follow-controller
title: "Path tracing with nulls and tangent orientation"
description: "Link layer position and rotation to a live path and drive Trim Paths from the same progress control."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Create Nulls From Paths", "Trace Path", "orientation", "progress"]
sources:
  - title: "Create Nulls for Positional Properties and Paths"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/null-controllers/create-nulls-for-positional-properties-and-paths.html"
  - title: "Managing and animating shape paths and masks"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animate-shape-paths-and-masks/animating-shape-paths-masks.html"
---

# Path tracing with nulls and tangent orientation

A tracing null follows the path’s current geometry. Path point controllers instead let nulls drive individual vertices.

1. Select a Bézier **Path** or **Mask Path** property with a stopwatch in the Timeline. For shape paths keep group transforms at defaults where possible.

2. Open `Window > Create Nulls From Paths.jsx` and click **Trace Path**. In builds with native commands, **Control-click** the path property (Windows **right-click**) and choose **Null Tracing Along Path**.

![Tangent orientation · 0% · 50% · 100%](./assets/diagram.svg)

3. On the generated null open **Effect Controls**. Turn **Loop** off for a one-way trip and retime the generated **Progress** keys from **0%** to **100%** over two seconds.

4. Use **Pan Behind (Anchor Point) Tool (Y)** to set the child’s attachment point. Parent the layer to the null. Zero its local **Position** and adjust local **Rotation** to align its forward axis with the tangent.

5. Edit path handles to redirect motion without moving progress keys. To synchronize a drawn stroke, add **Trim Paths** to the same path and link **End** to **Progress** with the expression pick whip.
