---
name: unity-ui-flex-layout
title: "UI Toolkit flex axes, growth and absolute insets"
description: "Distribute spare space along a row or column and take overlays out of normal flow."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["UI Builder", "Flex Grow", "Align Items", "Justify Content"]
sources:
  - title: "Unity 6 · Position element with the layout engine"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UIE-LayoutEngine.html"
  - title: "Unity 6 · Work with elements"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/UIB-structuring-ui-elements.html"
---

# UI Toolkit flex axes, growth and absolute insets

**UI Builder → Hierarchy → container → Inspector → Flex**

Distribute spare space along a row or column and take overlays out of normal flow.

- Set **Direction** to Column for a vertical main axis or Row for a horizontal one. The cross axis runs perpendicular.

- In **Align** set **Justify Content** for main-axis distribution. **Align Items** controls cross-axis placement. **Align Self** overrides it on one child.

- Set child **Basis** for initial main size. **Grow** shares positive free space. Equal Grow values add equal amounts, even when initial sizes differ.

![Column Vertical main · Row Share width · Absolute Edge insets](./assets/controls.svg)

- For equal columns use zero basis and equal positive Grow. Under pressure **Shrink** allows compression subject to minimum size.

- Set **Position → Absolute** on an overlay to remove it from sibling flow. Specify Left and Right with Width auto to follow the parent span.

- An unset edge is unconstrained. A zero inset pins it flush. Resize the Builder viewport to reveal unintended constraints.
