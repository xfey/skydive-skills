---
name: unity-animation-curves
title: "Animation curves, broken tangents and overshoot"
description: "Read slope as speed and set independent arrival and departure rates at a key."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Animation", "Curves", "Clamped Auto", "Tangents"]
sources:
  - title: "Unity 6 · Use Animation curves"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/animeditor-AnimationCurves.html"
  - title: "Unity 6 · Key manipulation in Curves mode"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/animeditor-KeyManipulationInCurvesMode.html"
---

# Animation curves, broken tangents and overshoot

**Window → Animation → Animation → Curves**

Read slope as speed and set independent arrival and departure rates at a key.

- Select an editable clip and a property channel. Select keys and press **F** over the curve view to frame them.

- Time runs horizontally and value vertically. A horizontal tangent gives zero instantaneous rate. A steeper segment changes value faster.

- Right-click a key and choose **Clamped Auto** to smooth adjoining segments while limiting overshoot near extrema.

![Linear Fixed rate · Clamped Auto Ease · Constant Hold then jump](./assets/controls.svg)

- **Free Smooth** keeps handles aligned as you drag. **Broken** lets incoming and outgoing slopes differ for an abrupt reversal.

- Set both facing tangents to **Linear** for constant speed between two keys. **Constant** on the outgoing side holds a value until the next key.

- Enable **Weighted** on a tangent to adjust influence by handle length as well as angle. Scrub around the key for unintended peaks.
