---
name: premiere-pro-tracked-blur
title: "Effect Mask Tracking: Direction, Expansion and Occlusion Repair"
description: "Assign a shape to an effect, tune its boundary and correct tracking across interrupted motion."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Gaussian Blur", "mask tracking", "feather", "occlusion"]
sources:
  - title: "Create masks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/create-masks-using-shapes.html"
  - title: "Apply effects to existing unassigned masks in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/apply-effects-to-existing-unassigned-masks.html"
  - title: "Adjust mask properties in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/adjust-mask-properties.html"
  - title: "Track masks in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/work-with-masks/track-masks.html"
---

# Effect Mask Tracking: Direction, Expansion and Occlusion Repair

A tracked mask animates the affected region independently of effect strength. Start on a frame with a distinct contour.

1. Press **Shift+7** and apply a maskable effect such as **Gaussian Blur**. In **Effect Controls** (**Shift+5**) select the effect heading.

2. Hold **Object Mask Tool** and choose **Ellipse Mask Tool**. Draw in **Program Monitor**. If the mask appears under **Unassigned Masks**, drag it onto the effect.

![Blur limited to the masked region](./assets/before-after.png)

3. Positive **Expansion** grows the region and negative values shrink it. **Feather** softens the edge. **Opacity** controls coverage. Extend the boundary before feathering to keep the center fully affected.

4. Select **Track selected mask forward and backward** or track in one direction from the current frame. Stop before an occlusion and use the single-frame controls near the boundary.

5. Correct the path on the last clear frame. Reposition on the first visible frame after the gap and resume tracking. Add intermediate path keys wherever interpolation drifts.

![Correct the path on both sides of a gap](./assets/mask-track.svg)
