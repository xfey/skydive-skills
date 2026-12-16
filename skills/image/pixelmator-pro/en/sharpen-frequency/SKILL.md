---
name: pixelmator-pro-sharpen-frequency
title: "Sharpen, luminance and frequency separation"
description: "Set the width and strength of edge contrast or separate fine texture from broad tone."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Sharpen", "Unsharp Mask", "High Pass", "Frequency Separation"]
sources:
  - title: "Sharpen effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix6g0vn51xp/mac"
  - title: "Other effects in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix5p2wyz83g/mac"
  - title: "Sharpen an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix5b2ce3c61/mac"
  - title: "Adjust exposure, brightness, and contrast in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix1033797c9/mac"
---

# Sharpen, luminance and frequency separation

1. Press `F` and choose `Add Effect > Sharpen > Sharpen`. For an unsharp-mask workflow use Radius and Intensity here. To protect flat regions, mask the effects layer instead of looking for a Threshold slider.

2. **Radius** sets the neighborhood around edges. A large radius widens the contrast band. **Intensity** controls the strength of the light and dark rims.

3. At `⌘1` reduce Radius if broad halos form. For subtle detail in `Color Adjustments > Sharpen`, start with a 0.5–2 px radius and 10–30% intensity after resizing.

![Low pass / High pass / Edge contrast](./assets/diagram.svg)

4. Choose **Sharpen Luminance** to preserve color saturation. Its strength slider is **Sharpness**. For broader local contrast use `A > Basic > Clarity`.

5. In `Add Effect > Other`, **High Pass** makes flat areas neutral gray and keeps edges. Set the effect blend mode to Overlay to combine detail with the original. **Low Pass** smooths detail.

6. **Frequency Separation** provides both sliders in one effect. Increase Low Pass to smooth and High Pass to restore edge emphasis. Lower effect opacity to blend back the source.
