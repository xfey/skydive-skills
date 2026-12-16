---
name: capture-one-white-balance-readouts
title: "White balance and anchored color readouts"
description: "Balance from a neutral patch, then pin separate skin and neutral readouts to track how a correction propagates."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["White Balance", "Kelvin", "Tint", "Color Readout", "Lab"]
sources:
  - title: "Setting a custom white balance using a gray card or chart"
    url: "https://support.captureone.com/hc/en-us/articles/360002590737-Setting-a-custom-white-balance-using-a-gray-card-or-chart"
  - title: "Adjusting by mode in the White Balance tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002590757-Adjusting-by-mode-in-the-White-Balance-tool"
  - title: "Setting multiple readouts"
    url: "https://support.captureone.com/hc/en-us/articles/360002604118-Setting-multiple-readouts"
  - title: "Working with color values"
    url: "https://support.captureone.com/hc/en-us/articles/360002597117-Working-with-color-values"
---

# White balance and anchored color readouts

Balance from a neutral patch, then pin separate skin and neutral readouts to track how a correction propagates.

1. In **White Balance**, choose **Mode > Shot** to restore the camera setting. Use **Pick White Balance** on an unclipped neutral gray under the subject light. Sampling skin itself would neutralize its color.

2. Increase **Kelvin** to warm the rendering or decrease it to cool. Use **Tint** for green–magenta compensation.

![Neutral sample (R ≈ G ≈ B) · Kelvin + Tint (Blue ↔ amber) · Readouts (Up to 20 points)](./assets/controls.svg)

3. Long-press the color cursor group and choose **Add Color Readout**. Click to anchor up to 20 points, drag to move and enable **Always Show Color Readouts** to retain them across tools.

4. Use **View > Readout Format** (older **Lab Readout**) for Lab. For RGB values or CMYK ink percentages, select the corresponding **Proof Profile**. Compare skin points under the same profile.
