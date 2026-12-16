---
name: premiere-pro-color-match-adjustment-layer
title: "Lumetri Color Match: Comparison View and Adjustment Layers"
description: "Match an individual clip to a reference frame and control which tracks receive a shared grade."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["Color Match", "Comparison View", "adjustment layer", "Lumetri"]
sources:
  - title: "Match color between shots in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/match-color-between-shots.html"
  - title: "Color correction workflow in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/color-correction-workflow.html"
  - title: "Create and edit multiple Lumetri Color effects in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/create-and-edit-multiple-lumetri-color-effects.html"
  - title: "Create adjustment layers in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/create-adjustment-layers.html"
  - title: "How to Edit and Color Grade Multi-Camera Video Edits in Adobe Premiere Pro — Premiere Gal"
    url: "https://premieregal.com/blog/2020/1/28/how-to-color-grade-multi-camera-video-edits-in-adobe-premiere-pro"
---

# Lumetri Color Match: Comparison View and Adjustment Layers

In Premiere 26.x, **Apply Match** changes the selected clip’s Lumetri settings. An adjustment layer processes the composite below it for its duration.

1. Select the target clip at the playhead. In **Window > Lumetri Color** open **Color Wheels & Match > Comparison View**. Use the instance menu > **Add Lumetri Color Effect** to isolate matching.

2. In shot comparison, scrub the reference slider independently of the current playhead. Use side-by-side view for the whole frame or drag a horizontal or vertical split to compare regions.

![Reference and current frame before and after matching](./assets/before-after.png)

3. In **Color Wheels & Match**, enable **Face Detection** for portraits and click **Apply Match**. Inspect wheels and saturation. A new match overwrites previous matching adjustments.

4. Choose **File > New > Adjustment Layer**. Match the sequence dimensions, place the layer above the clips to grade and trim it to the intended interval.

5. Apply **Lumetri Color** to the layer for shared contrast or saturation. Place graphics that must retain their colors above it. Correct individual exposure differences on the clips below.

![Keep titles above the shared look](./assets/stack.svg)
