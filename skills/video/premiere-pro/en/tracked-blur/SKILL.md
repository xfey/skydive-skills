---
name: premiere-pro-tracked-blur
title: "Track a local blur through motion and occlusion"
description: "Assign an ellipse to Gaussian Blur, track both ways from a clear frame and repair drift around an obstruction."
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

# Track a local blur through motion and occlusion

A badge crosses the shot and briefly passes behind a hand. Start tracking where the whole badge is visible.

1. Press **Shift+7**, search **Gaussian Blur** and apply it to the clip. Press **Shift+5**, select the effect and increase blur until the letters merge at 100% view.
2. Hold **Object Mask Tool** in the toolbar and choose **Ellipse Mask Tool**. Draw over the badge in **Program Monitor**. If listed under **Unassigned Masks**, drag the mask onto Gaussian Blur.

![Confine the blur to the badge](./assets/before-after.png)

3. For 1080p try **Expansion +10 px** and **Feather 6 px**. Keep opacity at 100%. The soft edge should sit outside the lettering.
4. In **Effect Controls** choose **Track selected mask forward and backward**. Stop before the hand takes over. Use the one-frame tracking buttons to approach the obstruction.
5. On the last clear frame correct the ellipse. Move to the first clear frame after the hand, reposition the mask and resume forward tracking. Step between those two keys to correct the interpolated path.

![Correct the path on both sides of a gap](./assets/mask-track.svg)
