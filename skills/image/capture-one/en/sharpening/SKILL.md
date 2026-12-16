---
name: capture-one-sharpening
title: "Edge sharpening, threshold and halo suppression"
description: "Sharpening increases local contrast on each side of an edge. Inspect at 100% to separate edge detail from noise."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Sharpening", "Amount", "Radius", "Threshold", "Halo Suppression"]
sources:
  - title: "Adjusting sharpening in the Sharpening tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002606917-Adjusting-sharpening-in-the-Sharpening-tool"
  - title: "Overview of sharpening workflow"
    url: "https://support.captureone.com/hc/en-us/articles/360002606817-Overview-of-sharpening-workflow"
  - title: "Overview of output sharpening"
    url: "https://support.captureone.com/hc/en-us/articles/360002636397-Overview-of-output-sharpening"
---

# Edge sharpening, threshold and halo suppression

Sharpening increases local contrast on each side of an edge. Inspect at 100% to separate edge detail from noise.

1. Open **Refine > Sharpening**. Set **Amount** for edge contrast while watching the Viewer or Focus tool. Camera defaults vary with the source file.

2. Use a smaller **Radius** for fine texture and increase it for broader edges. Rebalance Amount as the light and dark bands widen.

![Amount (Edge contrast) · Radius (Edge width) · Halo Suppression (Limit overshoot)](./assets/controls.svg)

3. Start **Threshold** around 0–1. Raise it to exclude small brightness differences in smooth regions while keeping larger transitions sharp.

4. Increase **Halo Suppression** when bright or dark outlines appear. If outlines remain, reduce Radius. Reserve final-size sharpening for the export recipe.
