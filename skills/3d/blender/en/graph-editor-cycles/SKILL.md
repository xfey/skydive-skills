---
name: blender-graph-editor-cycles
title: "Graph Editor interpolation, handle types and F-curve cycles"
description: "Control overshoot with Bézier handles and repeat an F-curve without duplicating the turnaround frame."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Graph Editor", "F-curve", "Cycles", "Auto Clamped", "animation"]
sources:
  - title: "Blender 4.5 · Editing F-Curves"
    url: "https://docs.blender.org/manual/en/4.5/editors/graph_editor/fcurves/editing.html"
  - title: "Blender 4.5 · F-Curve Modifiers"
    url: "https://docs.blender.org/manual/en/4.5/editors/graph_editor/fcurves/modifiers.html"
---

# Graph Editor interpolation, handle types and F-curve cycles

The period equals the difference between the last and first keyframe numbers. Keys at 1 and 25 define a 24-frame period. Play frames 1–24.

- Hover a numeric property and press **I** to set keys. For a closed cycle match the endpoint values and slopes. An intermediate key at frame **13** sets the mid-cycle extreme.

- Open the **Graph Editor**. Select the channel and press **Home** to frame the keys. Select the keys to edit. Press **T → Bézier**, then **V → Auto Clamped**.

- **Auto Clamped** limits overshoot near extrema. **T → Linear** gives a constant rate between each pair of keys, with an abrupt change at a reversal.

![Interpolation · Linear · Bézier · clamped](./assets/setup-curve.svg)

- With the curve active open `N → Modifiers → Add Modifier → Cycles`. Choose **Repeat Motion** before and after. Keep this modifier first.

- Extend playback to **1–72** for three cycles. The peak should recur on **13, 37, 61**. Stop at 72 because frame 73 repeats the starting pose.

- **Repeat with Offset** adds the last value minus the first on every forward repetition. Use unequal endpoints for accumulating displacement.

![Cycle behavior · Repeat motion · Repeat with offset](./assets/result-repeat.svg)
