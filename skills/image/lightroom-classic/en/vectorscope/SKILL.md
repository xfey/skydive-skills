---
name: lightroom-classic-vectorscope
title: "Vectorscope hue, saturation and skin indicator"
description: "Vectorscope plots hue by angle and saturation by radius in a chosen preview color space."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Vectorscope", "Skin", "Preview Color Space", "Histogram"]
sources:
  - title: "Analyze colors and skin tones using Vectorscope"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/analyze-color-tones-using-vectorscope.html"
  - title: "What's new in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/whats-new.html"
---

# Vectorscope hue, saturation and skin indicator

**Develop** (**D**) exposes **Show Vectorscope** on the Histogram’s context menu in 16.0. Right-click the plot to switch back.

1. Set **Preview Color Space** to the target, such as sRGB or Display P3. Use the same space when comparing photos. This menu changes the analysis display only.

2. Black, gray and white cluster at the center. The six perimeter dots identify hue directions. A long arm traces a saturated family, regardless of its brightness.

![Neutral center · Skin indicator · More saturation](./assets/controls.svg)

3. In **Masking** (**Shift+W**), hover over the photo to locate the sampled color. Compare a neutral area with the center or skin samples with the sloping **Skin** band.

4. Change White Balance to shift a cast, or reduce one group’s saturation with Point Color. The skin band is a guide under neutral light. Colored illumination can legitimately move samples away.
