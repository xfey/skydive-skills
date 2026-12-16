---
name: after-effects-radial-trim-paths
title: "Animate a radial burst with Trim Paths and Repeater"
description: "Trim one open stroke from both ends and rotate twelve copies around a common center."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [shape layers, Trim Paths, Repeater, radial burst, stroke]
sources:
  - title: "Paint and path operations, Shape attributes for shape layers"
    url: "https://helpx.adobe.com/after-effects/desktop/drawing-painting-and-paths/shapes-and-shape-attributes/shape-attributes-paint-operations-path.html"
---

# Animate a radial burst with Trim Paths and Repeater

A four-frame delay between the two trim controls turns a growing spoke into a traveling dash.

1. Choose `Layer > New > Shape Layer`. With the empty layer selected, use the **Pen Tool (G)** with **Fill** set to **None** and an **8 px Stroke**. Click just above the layer anchor, then **Shift-click** farther up to draw an open vertical line.
2. Expand **Contents**. Select the shape group and use **Add > Trim Paths**. With **Offset 0°**, key **End** from **0% at frame 0** to **100% at 8**. Key **Start** from **0% at 4** to **100% at 12**. Keep the keys linear.

![The two trim keys leave a half-length dash traveling outwards](./assets/trim.svg)

3. Select **Contents** and choose **Add > Repeater**. Drag **Repeater 1** below the entire shape group at the same indentation. The trimmed stroke now feeds the repeater.
4. Set **Copies 12**. Under **Transform: Repeater 1** set **Anchor Point** and **Position** to **0, 0**, **Rotation** to **30°** (360° ÷ 12). A nonzero Position adds translation to every copy.
5. For a wider empty center, move both path vertices farther from the layer anchor. Move the whole burst with the layer’s **Position (P)**.

![Shape group above the repeater and twelve spokes spaced by thirty degrees](./assets/repeater.svg)
