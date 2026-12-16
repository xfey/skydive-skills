---
name: after-effects-lumetri-adjustment-grade
title: "Adjustment layers and Lumetri color curves"
description: "Separate per-layer corrections from shared grading and isolate hue ranges with curve controls."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Lumetri Color", "Adjustment Layer", "Hue vs Sat", "grading"]
sources:
  - title: "Using Color Correction effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/adjust-colors/work-with-color-correction-effects/color-correction-effects.html"
  - title: "Creating layers in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/create-layers/creating-layers.html"
---

# Adjustment layers and Lumetri color curves

Adjustment layers process the composite of visible layers below them. Layers above the adjustment bypass its effects.

1. Apply `Effect > Color Correction > Lumetri Color` directly to each mismatched clip. In **Basic Correction** match exposure and white balance at the cut.

2. Choose `Layer > New > Adjustment Layer` with **Option+Cmd+Y** (Windows **Ctrl+Alt+Y**). Position it above the layers to grade. Use **Option+[** and **Option+]** (Windows **Alt+[** and **Alt+]**) to trim its in and out points to the playhead.

![Layer order · Unaffected layers · Adjustment · Footage](./assets/diagram.svg)

3. Apply **Lumetri Color** to the adjustment layer. In **Curves > Hue Saturation Curves > Hue vs Sat**, sample a target hue with the eyedropper to create three control points.

4. Drag the center point vertically to increase or decrease saturation. Adjust the outer points to widen or narrow the affected range. Use **Hue vs Hue** to shift hue instead.

5. For a spatial limit draw a mask on the adjustment layer and feather with **F**. Lower layer **Opacity (T)** to mix the whole correction back toward the original.
