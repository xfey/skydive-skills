---
name: final-cut-pro-hue-saturation-curves
title: "Hue/Saturation Curves and sampled ranges"
description: "Change a sampled hue, its saturation or its brightness without shifting unrelated colors."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Hue vs Hue", "Hue vs Sat", "Luma vs Sat"]
sources:
  - title: "Apple · Use the Hue/Saturation Curves effect"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-huesaturation-curves-effect-ver463347c6b/mac"
  - title: "Apple · Display video scopes"
    url: "https://support.apple.com/guide/final-cut-pro/display-video-scopes-ver761cad58/mac"
---

# Hue/Saturation Curves and sampled ranges

The first quantity selects pixels along the horizontal axis. The second is the adjustment.

1. In the Color inspector (**⌘6**) choose `Add Correction > Hue/Saturation Curves`. Use the eyedropper on Hue vs Sat to sample in the viewer.

2. Move the middle point up for stronger chroma or down to mute the selected hue. Widen the outer points to soften the transition to adjacent hues.

![Hue vs Sat · Lower saturation / Wider falloff](./assets/diagram.svg)

3. Use Hue vs Hue to rotate the sample toward another hue. Use Hue vs Luma to brighten or darken it. Eyedroppers in this correction sample the original hue. Add a second correction to sample the changed hue.

4. Luma vs Sat can desaturate shadows by lowering the left end. Sat vs Sat compresses intense colors when its right end is lowered.

5. The last curve starts as Orange vs Sat. Sample a new color to retarget it, then adjust that color’s saturation across its brightness range.
