---
name: affinity-designer-gradient-transparency
title: "Transparency paths and opacity stops"
description: "Fade a whole object independently of its gradient colors."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Linear", "Elliptical", "Reverse gradient", "Transparency Tool"]
sources:
  - title: "Affinity Designer 2 · Transparency Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_transparency.html"
  - title: "Affinity Designer 2 · Transparency editing"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/transparencyEditor.html"
  - title: "Affinity Designer 2 · Transparency"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Clr/transparency.html"
  - title: "Affinity Designer 2 · Keyboard shortcuts"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/shortcuts.html"
---

# Transparency paths and opacity stops

Fade a whole object independently of its gradient colors.

1. Select an object in Designer Persona and drag **Transparency Tool (Y)** across it. The solid-to-checkerboard path controls both fill and stroke. Their color stops stay editable with **Gradient Tool (G)**.

2. Choose **Type** for the fade geometry. **Linear** follows one axis. **Elliptical** offers independent radii unless **Maintain fill aspect ratio** is enabled. **Radial** and **Conical** vary by distance and angle.

![Transparency paths and opacity stops · Linear · Elliptical · Reverse gradient](./assets/controls.svg)

3. Click the transparency swatch. Set each stop’s **Position** and **Opacity**. At 0% the object disappears, at 100% it retains full opacity there. **Mid Point** biases the interval to the next stop.

4. Use **Reverse gradient** to switch the fade direction. For uniform opacity choose **Type > None**, then change **Opacity** in **Color** or **Swatches**.
