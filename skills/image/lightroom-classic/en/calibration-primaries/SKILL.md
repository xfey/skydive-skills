---
name: lightroom-classic-calibration-primaries
title: "Calibration primaries, shadow tint and process version"
description: "Calibration changes the RGB primaries used to render mixtures, including colors outside each named hue family."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Calibration", "Red Primary", "Blue Primary", "Process Version"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Develop module options in Photoshop Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/develop-module-options.html"
---

# Calibration primaries, shadow tint and process version

**Develop > Calibration** sits near the bottom of the right panels. Choose the rendering profile in **Basic > Profile** first. Keep the same profile while evaluating primaries.

1. Check **Process** on older photos. Switching versions can change the available tone controls and rendering. Save a snapshot with **Cmd+N** (Windows **Ctrl+N**) before comparing.

2. Use **Shadows > Tint** for residual shadow casts after white balance. Negative shifts toward green, positive toward magenta. Monitor a dark neutral patch.

![Red Primary · Green Primary · Blue Primary](./assets/controls.svg)

3. Move one **Primary > Hue** slider by about ±5 to 10 as a test. Blue Primary toward cyan also shifts mixed colors containing blue. Use **Saturation** to scale that primary’s contribution.

4. Double-click a slider label to reset it. Compare neutrals and mixed colors with the panel eye. For a single narrow hue, finish in **Color Mixer > Point Color**.
