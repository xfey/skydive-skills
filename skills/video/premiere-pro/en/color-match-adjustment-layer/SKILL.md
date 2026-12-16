---
name: premiere-pro-color-match-adjustment-layer
title: "Match camera angles under a shared adjustment layer"
description: "Match a reverse shot to a reference frame and keep the shared look independent of local corrections and titles."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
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

# Match camera angles under a shared adjustment layer

Use A as the balanced reference. Match B before adding a common contrast treatment across both angles.

1. Park on B and select it. In **Window > Lumetri Color**, choose **Add Lumetri Color Effect** from the instance menu. Open **Comparison View** from the **Program Monitor**.
2. Scrub the left reference control to A under similar lighting. Keep B on the right. Drag a vertical split across a shared gray wall or face.

![Match a cool reverse angle](./assets/before-after.png)

3. In **Color Wheels & Match**, enable **Face Detection** for portraits and click **Apply Match**. Inspect wheels and saturation. A new match overwrites previous matching adjustments.
4. Choose **File > New > Adjustment Layer**, accept sequence dimensions and span A and B on V2. Put titles on V3 so their colors stay independent.
5. Apply **Lumetri Color** to V2 and try **Contrast +10**. If B alone looks dark, change B’s clip correction. Trim the layer at the scene change.

![Keep titles above the shared look](./assets/stack.svg)
