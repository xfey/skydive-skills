---
name: capture-one-hdr-merge
title: "RAW exposure brackets and Merge to HDR"
description: "Merge combines separate sensor exposures into a linear DNG. The High Dynamic Range sliders then adjust the result."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Merge to HDR", "Auto Align", "Auto Adjust", "DNG"]
sources:
  - title: "HDR merging overview"
    url: "https://support.captureone.com/hc/en-us/articles/4410014730257-HDR-merging-overview"
  - title: "HDR Merging Best Practice"
    url: "https://support.captureone.com/hc/en-us/articles/4413050020113-HDR-Merging-Best-Practice"
  - title: "The High Dynamic Range tool overview"
    url: "https://support.captureone.com/hc/en-us/articles/360002610558-The-High-Dynamic-Range-tool-overview"
---

# RAW exposure brackets and Merge to HDR

Merge combines separate sensor exposures into a linear DNG. The High Dynamic Range sliders then adjust the result.

1. Capture a stable frame at fixed aperture, focus and ISO. A starting bracket is three shutter speeds spaced **2 EV** apart. Retain highlights in the darkest file and shadow detail in the brightest.

2. Select distinct, online RAW files of equal dimensions. Right-click **Merge to HDR**. Multiple variants of one RAW cannot supply additional exposure data.

![−2 EV (Highlight detail) · 0 EV (Midtones) · +2 EV (Shadow detail) · HDR (Linear DNG)](./assets/controls.svg)

3. Enable **Auto Align** for small shifts. **Auto Adjust** also sets Exposure, Contrast, Brightness, High Dynamic Range and Levels on the new file. Leave it off for manual tone mapping.

4. Click **Merge**. If moving edges produce artifacts, merge a smaller subset. Use **Image > Merge to HDR with default** to bypass the dialog with both options enabled.
