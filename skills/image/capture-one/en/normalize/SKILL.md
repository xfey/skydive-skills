---
name: capture-one-normalize
title: "Normalize to a sampled or numeric RGB target"
description: "Normalize adjusts exposure and white balance so a corresponding patch approaches a chosen color and brightness."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Normalize", "Pick Target Normalize", "White Balance", "Exposure"]
sources:
  - title: "The Normalize tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002597998-The-Normalize-tool-overview"
  - title: "Achieving equal color and exposure across variants with the Normalize tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002576117-Achieving-equal-color-and-exposure-across-variants-with-the-Normalize-tool"
  - title: "Specifying color values by number in the Normalize tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002594057-Specifying-color-values-by-number-in-the-Normalize-tool"
---

# Normalize to a sampled or numeric RGB target

Normalize adjusts exposure and white balance so a corresponding patch approaches a chosen color and brightness.

1. Add **Normalize** from a tool tab’s **Add Tool** menu. On the reference variant use **Pick Target Normalize** on a matte, evenly lit patch.

2. For a numeric standard, click the color swatch beside the picked values, select its profile and enter RGB or HSB. Identical numbers in different profiles can describe different colors.

![Pick reference (Flat patch) · Target RGB (Defined profile) · Apply (Match the same patch)](./assets/controls.svg)

3. Enable **Exposure** for brightness, **White Balance** for color or both. If brightness should vary across the batch, leave Exposure unchecked.

4. Select the destination and click the equivalent patch with **Apply Normalization**. Repeat on each variant at its own sample position. The correction affects the whole variant.
