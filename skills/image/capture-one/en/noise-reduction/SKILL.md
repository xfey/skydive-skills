---
name: capture-one-noise-reduction
title: "Noise reduction, Single Pixel and Enhanced Denoise"
description: "Separate random brightness variation, chroma blotches and isolated hot pixels before setting reduction strength."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Noise Reduction", "Luminance", "Single Pixel", "Enhanced Denoise"]
sources:
  - title: "The Noise Reduction tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002615758-The-Noise-Reduction-tool"
  - title: "Enhanced Denoise"
    url: "https://support.captureone.com/hc/en-us/articles/35840235353117-Enhanced-Denoise"
---

# Noise reduction, Single Pixel and Enhanced Denoise

Separate random brightness variation, chroma blotches and isolated hot pixels before setting reduction strength.

1. At 100% open **Refine > Noise Reduction**. Increase **Luminance** for grain in shadows. Lower **Details** for a smoother surface or raise it to retain fine texture.

2. Increase **Color** until green or magenta flecks recede. Inspect small colored details separately from the darker neutral areas.

![Luminance (Brightness variation) · Color (Chroma flecks) · Single Pixel (Isolated hot pixels)](./assets/controls.svg)

3. Use small amounts of **Single Pixel** for isolated bright pixels in long exposures. High values can suppress genuine pinpoints. Reduced-size exports may omit this filter.

4. For supported Bayer RAWs in 16.8+, turn on **Apply Enhanced Denoise**. Variants reuse one background calculation. **Impact** controls luminance noise, while color and hot pixels are handled automatically. DNG export omits this result.
