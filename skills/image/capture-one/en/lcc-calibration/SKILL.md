---
name: capture-one-lcc-calibration
title: "LCC reference frames, lens cast and dust maps"
description: "Lens Cast Calibration measures uneven color and illumination across the frame with a translucent plate over the lens."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["LCC", "Lens Cast Calibration", "Uniform Light", "Dust Removal"]
sources:
  - title: "Correct an image with the LCC tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002581397-Correct-an-image-with-the-LCC-tool"
  - title: "Creating an LCC reference image"
    url: "https://support.captureone.com/hc/en-us/articles/360002581657-Creating-an-LCC-reference-image"
  - title: "Removing sensor dust with an LCC profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002584138-Removing-sensor-dust-with-an-LCC-profile"
  - title: "Applying LCC correction adjustments"
    url: "https://support.captureone.com/hc/en-us/articles/360002584518-Applying-LCC-correction-adjustments"
  - title: "Making manual adjustments in the LCC panel"
    url: "https://support.captureone.com/hc/en-us/articles/360002581737-Making-manual-adjustments-in-the-LCC-panel"
---

# LCC reference frames, lens cast and dust maps

Lens Cast Calibration measures uneven color and illumination across the frame with a translucent plate over the lens.

1. Keep aperture, focus, focal length and shift unchanged. Cover the entire front element with the LCC plate. Add about two stops with shutter time or ISO to expose the reference without clipping.

2. Select this RAW and open **LCC > … > Creating LCC Options**. Enable wide-angle optimization where needed and **Include Dust Removal Information** to record sensor spots.

![Reference plate (Fixed aperture) · LCC profile (Counter shading) · Apply LCC (Matched frames)](./assets/controls.svg)

3. Click **Create LCC**. Select the thumbnail marked LCC together with its matching captures and choose **Adjustments > Apply LCC**. A changed lens shift requires another reference.

4. Toggle color cast and dust corrections separately. Adjust **Uniform Light** to retain some natural falloff. A disabled option can indicate missing data in the profile.
