---
name: fl-studio-patcher-surface
title: "Control Surface macro knobs in Patcher"
description: "Expose parameter ports, fan out a macro and invert one branch with a formula."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Patcher", "Control Surface", "Macro"]
sources:
  - title: "Image-Line · Patcher"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Patcher.htm"
  - title: "Image-Line · Fruity Formula Controller - Generator"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Fruity%20Formula%20Controller.htm"
---

# Control Surface macro knobs in Patcher

1. In Patcher open Surface, enable Edit, click **+ > Knob** and choose a style. Right-click the control to rename it. Exit Edit to turn it.

2. In a hosted native plugin right-click the destination knob > `Activate`. For a VST use Map > right-click module > `Inputs > Parameters` and choose the exposed parameter.

3. In Map drag the Surface control’s red output to the red parameter input. Drag again from that output to a second input to move both together.

![Surface → Two red links · Direct → a · Formula → 1 − a](./assets/diagram.svg)

4. For opposite motion add Fruity Formula Controller. Activate input a and its controller output, feed a from Surface and compile 1-a. Route the result to the second destination in place of its direct link.

5. Use `0.2+0.6*a` for a 20–80% range. Return to Surface and right-click the macro outside Edit mode to create a single host Automation Clip.
