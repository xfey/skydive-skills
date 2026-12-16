---
name: unreal-engine-color-grading
title: "Color wheels and the filmic tone curve"
description: "Separate white balance, tonal corrections and output highlight compression."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Color Grading", "Film", "Tone Curve Amount"]
sources:
  - title: "Epic Games · Color Grading and the Filmic Tonemapper in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Post Process Effects in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.6"
---

# Color wheels and the filmic tone curve

**Post Process Volume → Details → Color Grading**

Separate white balance, tonal corrections and output highlight compression.

- Set an exposure baseline before grading. Adjust **Temperature** and **Tint** to balance the neutral axis.

- Use **Global** Saturation for color intensity and Contrast for separation. Gamma bends midtones, Gain multiplies and Offset adds.

- Expand **Shadows**, **Midtones** or **Highlights** for range-specific wheels. Shadows Max and Highlights Min set transition boundaries.

![Wheels / Balance · Toe + shoulder / Film · Amount / Influence](./assets/controls.svg)

- Under **Film** tune Slope for overall contrast, Toe for dark roll-off and Shoulder for bright roll-off. Preserve consistency across shots with shared film settings.

- Under **Misc** set both **Tone Curve Amount** and **Expand Gamut** to 0 to remove those contributions. An OCIO delivery transform still requires explicit render configuration.
