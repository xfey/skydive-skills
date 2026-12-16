---
name: after-effects-type-3d-flip
title: "Per-character 3D transforms and selector offset"
description: "Set character pivots, rotation and depth, then move the affected range through the text."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Per-character 3D", "Range Selector", "Offset", "rotation"]
sources:
  - title: "Animate text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation-examples/examples-resources-text-animation.html"
  - title: "Animating text in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animating-text/text-animation/animating-text.html"
---

# Per-character 3D transforms and selector offset

Use a traveling window of influence. Characters return to their original pose after the window passes.

1. Select a text layer and choose `Animation > Animate Text > Enable Per-character 3D`. Under **Text > More Options**, set **Anchor Point Grouping > Character** for individual pivots.

2. Choose **Animate > Position** and set **0, 0, −120**. On that animator choose **Add > Property > Rotation**, then set **X Rotation 65°**.

![Range width 20% · Offset −20% · Offset 40% · Offset 100%](./assets/diagram.svg)

3. Under **Range Selector 1** set **Start 0%**, **End 20%**. In **Advanced** choose **Shape > Triangle** so influence increases and falls across the band.

4. Animate **Offset** linearly from **−20%** to **100%** over two seconds. At both ends the active band lies outside the line.

5. Press **R** and rotate the whole text layer **−20°** on Y to show the depth change. Widen End to 40% for more simultaneous letters and move the initial Offset to −40%.
