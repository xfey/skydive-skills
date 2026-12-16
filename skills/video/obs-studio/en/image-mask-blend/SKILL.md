---
name: obs-studio-image-mask-blend
title: "Image masks, alpha and blend modes"
description: "Select the mask channel, preserve image proportions and distinguish masking from RGB blending."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Image Mask/Blend", "Alpha Mask (Color Channel)", "Alpha Mask (Alpha Channel)"]
sources:
  - title: "Image Mask/Blend Filter"
    url: "https://obsproject.com/kb/image-mask-blend-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Image masks, alpha and blend modes

A mask controls which parts of a source reach the composite. Blend modes combine the mask image’s colors with the source.

1. Right-click the source, open `Filters` and add `Image Mask/Blend` under `Effect Filters`. Set `Path` to a still image and choose `Type`.

2. For a transparent PNG choose `Alpha Mask (Alpha Channel)`. Opaque areas preserve the source, transparent areas remove it and partial alpha makes a soft edge.

3. For an opaque grayscale mask choose `Alpha Mask (Color Channel)` with white as `Color`. White retains the image and black conceals it. Reading alpha from this file would retain the entire rectangle.

![A circular alpha mask reveals a disc of the underlying picture](./assets/diagram.svg)

4. Match the mask dimensions to the incoming frame. `Stretch Image (discard image aspect ratio)` fills the frame but can turn a circle into an ellipse when aspect ratios differ.

5. `Blend (Multiply)` darkens with values below white. `Blend (Addition)` brightens and `Blend (Subtraction)` darkens by subtraction. Use `Opacity` to adjust the contribution.
