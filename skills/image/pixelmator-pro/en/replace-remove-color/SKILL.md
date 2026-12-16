---
name: pixelmator-pro-replace-remove-color
title: "Replace Color and Remove Color on images or video"
description: "Control hue substitution or transparency with color range, luminance and intensity."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Replace Color", "Remove Color", "keying"]
sources:
  - title: "Remove and replace colors from an image or video in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixc649f3ead/mac"
  - title: "Apply a color adjustment in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/hd2gpemy5qre/mac"
---

# Replace Color and Remove Color on images or video

1. Select the image or video layer, press `A` and turn on **Replace Color**. Sample the source with the left color well or eyedropper.

2. Click the right well for the destination. Widen **Range** until shaded variants change, then back off if nearby unrelated hues begin to move.

3. **Intensity** mixes the replacement with the original. Lower it to preserve the original color variation without narrowing the set of matched pixels.

![Source range / Replace / Transparent key](./assets/diagram.svg)

4. For transparency turn on **Remove Color** and sample the unwanted color. **Color Range** controls how similar adjacent hues must be to qualify.

5. Adjust **Luminance Range** to protect bright and dark variants. At 100% Intensity the matched color is fully removed. Lower values leave partial transparency.

6. Place a contrasting layer underneath to expose residual edges. With video scrub multiple frames because lighting changes can move a color out of range.
