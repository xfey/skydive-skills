---
name: premiere-pro-lumetri-hue-curves
title: "Lumetri Hue Saturation Curves: Sampling and Range Controls"
description: "Select a color, brightness or saturation range and reshape its output using three sampled points."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["Lumetri Color", "Hue vs Hue", "Hue vs Sat", "Luma vs Sat", "Sat vs Sat"]
sources:
  - title: "Use Hue and Saturation curves in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/correct-color-using-hue-and-saturation-curves.html"
---

# Lumetri Hue Saturation Curves: Sampling and Range Controls

The first term names the selection axis. The second names the property that changes.

1. Open **Window > Lumetri Color > Curves > Hue Saturation Curves**. Choose **Hue vs Sat** for intensity, **Hue vs Hue** for hue shifts or **Hue vs Luma** for brightness by color.

2. Sample in **Program Monitor** with the curve’s eyedropper. It averages 5 × 5 pixels. Hold **Cmd** (Windows **Ctrl**) while sampling for 10 × 10.

3. Move the center point vertically to change output. Hold **Shift** while dragging to lock its input coordinate. Spread the outer points to broaden the affected range.

![Three-point selection and falloff](./assets/controls.svg)

4. **Luma vs Sat** can desaturate shadows without changing bright colors. **Sat vs Sat** can restrain highly saturated pixels while leaving muted colors alone.

5. The five curves sample the same input after RGB Curves. A hue shift on one curve leaves the sample position on the other four unchanged. Add a second Lumetri instance to sample the shifted result.
