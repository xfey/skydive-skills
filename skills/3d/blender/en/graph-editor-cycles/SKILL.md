---
name: blender-graph-editor-cycles
title: "Loop a mechanical lift in the Graph Editor"
description: "Control overshoot with Bézier handles and repeat an F-curve without duplicating the turnaround frame."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# Loop a mechanical lift in the Graph Editor

At 24 fps a 24-frame lift needs matching keys at frames 1 and 25. Play frames 1–24.

1. In **N → Item** hover **Location Z** and press **I** at frame **1** with **0 m**, frame **13** with **2 m**, and frame **25** with **0 m**.
2. Open the **Graph Editor**. Select **Z Location**, frame the keys with **Home** and select all three keys. Press **T → Bézier**, then **V → Auto Clamped**.
3. Check the peak at frame 13. A horizontal tangent eases the reversal. For a constant-speed piston with an abrupt reversal use **T → Linear** instead.

![Motion profile · Linear · Bézier · clamped](./assets/setup-curve.svg)

4. With the curve active open `N → Modifiers → Add Modifier → Cycles`. Choose **Repeat Motion** before and after. Keep this modifier first.
5. Extend playback to **1–72** for three cycles. The peak should recur on **13, 37, 61**. Stop at 72 because frame 73 repeats the starting pose.
6. For a conveyor moving forward every cycle, use a separate linear travel channel with different endpoints and **Repeat with Offset** so each copy starts where the last ended.

![Cycle behavior · Repeat motion · Repeat with offset](./assets/result-repeat.svg)
