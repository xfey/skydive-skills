---
name: lightroom-classic-guided-upright
title: "Guided Upright, projection and crop constraints"
description: "Transform straightens perspective using automatic analysis or two to four reference lines."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Transform", "Guided Upright", "Projection", "Constrain Crop"]
sources:
  - title: "How to correct distorted horizontal and vertical perspective in photos using Lightroom CC 2015.6"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/guided-upright-perspective-correction.html"
  - title: "How to retouch photos in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "Keyboard shortcuts for Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/keyboard-shortcuts.html"
---

# Guided Upright, projection and crop constraints

**Develop > Transform** corrects perspective after lens correction. Enable the lens profile first. If changing it later click **Update** in Transform to analyze the corrected geometry again.

1. **Level** addresses tilt, **Vertical** adds vertical perspective, **Full** corrects both axes and **Auto** balances the result. Hold **Option** (Windows **Alt**) while choosing a mode to retain prior crop and transform settings.
2. Press **Shift+T** for **Guided Upright**. Trace two long edges that should be vertical. The second line triggers correction. Add one or two true horizontals if needed.

![Converging edges · Two guides · Constrained crop](./assets/controls.svg)

3. Drag endpoints to refine alignment. **Aspect** restores proportions and **Projection** reduces stretched subjects near wide-angle edges. Use **X/Y Offset** to reframe.
4. Enable **Constrain Crop** to remove empty borders. If too much is lost, reduce the correction or reposition before using **Scale** to cover the final gaps.

![Converging verticals · Corrected verticals](./assets/comparison.png)
