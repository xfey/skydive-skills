---
name: affinity-photo-blur-denoise
title: "Gaussian Blur, Bilateral Blur and Denoise"
description: "Balance sampling radius, tonal tolerance and independent luminance and color noise reduction."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Denoise", "Live Filters", "Input", "Gaussian Blur", "Bilateral Blur"]
sources:
  - title: "Affinity Photo 2 · Gaussian Blur"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_gaussianBlur.html"
  - title: "Affinity Photo 2 · Bilateral Blur"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_bilateralBlur.html"
  - title: "Affinity Photo 2 · Denoise"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_denoise.html"
---

# Gaussian Blur, Bilateral Blur and Denoise

Balance sampling radius, tonal tolerance and independent luminance and color noise reduction.

1. Choose **Layers > Live Filters > Gaussian Blur**. **Radius** sets the spatial scale of averaging. A larger radius spreads values further across both texture and edges.

2. For **Bilateral Blur**, set **Radius** for neighborhood size. Low **Tolerance** excludes unlike tones. Increase it to smooth broader differences at the cost of edge separation.

![Gaussian Blur, Bilateral Blur and Denoise · Input · Gaussian Blur · Bilateral Blur](./assets/controls.svg)

3. In **Denoise**, use **Colors** for chroma speckles and **Luminance** for brightness grain. Raise **Luminance Detail** to retain fine boundaries or lower it to suppress more texture.

4. At 100% zoom, vary **Luminance Contribution** and **Colors Contribution** to mix each processed result independently. Nest the filter on one layer to exclude detail added above.
