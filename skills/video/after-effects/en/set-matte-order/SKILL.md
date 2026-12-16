---
name: after-effects-set-matte-order
title: "Set Matte, Track Matte and effect order"
description: "Align matte and target layers and choose whether an effect processes the resulting alpha."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Set Matte", "Track Matte", "layer space", "effect order"]
sources:
  - title: "Apply Channel effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/channel-effects.html"
  - title: "Track Mattes and Traveling Mattes"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "Precomposing, nesting, and pre-rendering After Effects compositions"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
---

# Set Matte, Track Matte and effect order

Use **Set Matte** when another effect must process the new alpha on the same layer. A moving cutout alone is simpler with **Track Matte**.

1. If source and target dimensions or transforms differ, precompose each separately with **Shift+Cmd+C** (Windows **Shift+Ctrl+C**). Move all attributes inside and use matching precomp dimensions.

2. Keep the outer layers centered at **100%** and disable **Collapse Transformations**. Hide the matte source. Apply `Effect > Channel > Set Matte` to the target.

![Effect order · Blur → matte · Matte → blur · Aligned sources](./assets/diagram.svg)

3. Select the source in **Take Matte From Layer**. In **Use For Matte**, choose **Alpha Channel** or **Luminance**. Disable **Stretch Matte to Fit** for matched dimensions. **Composite Matte with Original** retains existing transparency.

4. Place **Gaussian Blur** below Set Matte to blur the new alpha edge along with the image. Drag it above Set Matte to blur the image before the matte cuts it.

5. To use a transformed source directly in the master, remove Set Matte, press **F4** to show **Modes** and select the source in the target’s **Track Matte** column. Animate the source’s outer transforms.

![Blur before matte  /  Blur after matte](./assets/preview.png)
