---
name: davinci-resolve-temporal-spatial-denoise
title: "Motion Effects temporal and spatial noise reduction"
description: "Separate color speckles from luma grain and inspect removed detail with Highlight Difference in Studio."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [temporal NR, spatial NR, chroma noise, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 153 · Motion Effects"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
---

# Motion Effects temporal and spatial noise reduction

In Studio, **Temporal NR** combines neighboring frames using motion estimates. **Spatial NR** smooths within each frame. Separate luma and chroma thresholds protect fine brightness detail.

1. On `Color` (**Shift+6**), reserve the first node for NR. Press **Option+S** (Windows **Alt+S**) for the grade, then return to node 01. Open `Motion Effects`.
2. In `Temporal NR` start at **2 Frames**, `Mo. Est. Type > Better`, `Motion Range > Medium`. Unlink `Luma` and `Chroma` under `Temporal Threshold`. Try **5 / 15** for colored speckles.

![Neighboring frames contribute to stable pixels around a moving edge](./assets/temporal.svg)

3. Enable `Highlight` and click **A/B** for `Difference`. A recognizable outline means the filter is removing detail. Reduce Luma. If moving edges trail, reduce Frames to **1**.
4. Disable Highlight. For residual flecks use `Spatial NR > Better`, `Radius > Small`. Unlink thresholds and raise Chroma from zero until the flecks fade. Leave Luma near zero to retain skin texture.

![Noise alone versus an outline of lost detail in Difference mode](./assets/difference.svg)
