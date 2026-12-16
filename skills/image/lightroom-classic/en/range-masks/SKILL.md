---
name: lightroom-classic-range-masks
title: "Color, Luminance and Depth Range masks"
description: "Range masks filter pixels by sampled color, brightness or distance and can intersect a spatial selection."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Range Mask", "Color Range", "Luminance Range", "Depth Range"]
sources:
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "What's new in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/introduction-to-lightroom-classic/whats-new.html"
  - title: "How do I change a color using a Color Range selection? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/change-color-using-color-range/"
---

# Color, Luminance and Depth Range masks

**Masking** (**Shift+W**) opens the tools. Choose **Create New Mask > Range** for a standalone selection. For a restricted area first select a mask, then choose **… > Intersect Mask With** and the range tool.

1. **Color Range** samples a point or dragged patch. **Shift**-click for up to five samples. **Option**-click (Windows **Alt**-click) removes a sample. Adjust **Refine** to narrow or widen acceptance.
2. **Luminance Range** accepts a dragged sample or manual endpoints. On its 0–100 scale, 0 is black. Place the inner limits around the desired tones and spread the outer handles for softer transitions.

![Fade in · Full selection · Fade out](./assets/controls.svg)

3. Enable **Show Luminance Mask**. Red over the grayscale view indicates included pixels. Narrow the bright end to protect specular highlights.
4. **Depth Range** isolates a distance band. In 16.0 Lightroom can generate a depth map or use embedded depth. Sample the intended plane, move both limits, then brush out depth errors.

![Source tones · Luminance selection](./assets/comparison.png)
