---
name: capcut-lut-adjustment-layer
title: "LUT conversion and shared adjustment layers"
description: "Apply a camera-specific conversion LUT only to Log footage, then span mixed cameras with a custom adjustment."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [LUT, adjustment layer, Log, Rec.709, color grading]
sources:
  - title: "How to Add a LUT to CapCut on Desktop · Gamut"
    url: "https://www.youtube.com/watch?v=mBwSbWQRWJ0"
  - title: "剪映电脑版调色教程｜S-Log3灰片还原到Rec.709与调节层顺序 · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=TD08FXOqYtI"
  - title: "Master Capcut Color Grading in 30 Minutes · Content Creators"
    url: "https://www.youtube.com/watch?v=6ZQLtduEbZ4"
---

# LUT conversion and shared adjustment layers

A conversion LUT expects a particular input gamma and color gamut. A shared adjustment affects all underlying footage within the strip’s time range.

1. Select the flat shot. In `Adjust > Basic > LUT` import a **.cube** matching both its gamma and gamut, for example S-Log3/S-Gamut3.Cine to Rec.709. Some builds put **Import** under the top `Adjustment > LUT` tab.

2. Apply the conversion once at its intended strength. If importing makes a timeline strip, trim it to the Log shot. Correct white balance and exposure on each source individually.

![Clip-specific conversion below a shared grade](./assets/tracks.svg)

3. Drag `Adjustment > Custom adjustment` above the target clips and below titles. Set its in and out points to define the shared range. Try **Contrast +8** and **Saturation −5** as a starting point.

4. Toggle the layer’s visibility. Correct isolated exposure errors on the source clip. For independent settings after a cut, select the adjustment strip and press **Cmd+B** (Windows **Ctrl+B**).

![Flat image and corrected contrast](./assets/before-after.png)
