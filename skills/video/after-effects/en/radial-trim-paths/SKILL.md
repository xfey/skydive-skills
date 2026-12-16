---
name: after-effects-radial-trim-paths
title: "Shape layers — Trim Paths and Repeater animation"
description: "Control visible path intervals and distribute copies with incremental translation, rotation and scale."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [shape layers, Trim Paths, Repeater, copy transforms, stroke]
sources:
  - title: "Paint and path operations, Shape attributes for shape layers"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# Shape layers — Trim Paths and Repeater animation

Trim Paths controls which part of a path is visible. Repeater applies a cumulative transform to successive copies of the elements above it.

1. Select a path group in **Contents** on a shape layer and choose **Add > Trim Paths**. For an open path use **Fill > None** and a visible **Stroke**. The operator acts on paths above it in that group.

2. Animate **End** from **0% to 100%** to reveal the path and **Start** in the same direction to retract it. With linear eight-frame ramps and a four-frame delay on Start, half the path stays visible during overlap. **Offset** shifts both boundaries by one path length per **360°**.

![Staggered Start and End values control visible path length](./assets/trim.svg)

3. Under **Trim Multiple Shapes**, choose **Simultaneously** to trim each path in parallel or **Individually** to treat them as a sequence. Add **Repeater** below the group to duplicate the trimmed result.

4. Set **Copies** and open **Transform: Repeater 1**. For linear spacing set **Position** to the per-copy displacement and **Rotation** to **0°**. Set **Scale** below or above **100%** for progressive shrinkage or growth.

5. For circular spacing offset the source path from the repeater anchor, set **Position 0, 0** and use **Rotation = 360° ÷ Copies**. Twelve copies require **30°**. Adjust the anchor to move the rotation center.

![Operator order and a 30° rotation increment across twelve copies](./assets/repeater.svg)
