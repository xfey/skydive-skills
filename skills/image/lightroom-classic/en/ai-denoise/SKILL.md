---
name: lightroom-classic-ai-denoise
title: "Denoise, Raw Details and Super Resolution"
description: "Detail offers AI noise removal, raw demosaicing refinement and twofold linear enlargement for different source types."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Denoise", "Super Resolution", "Raw Details", "AI Edit Status"]
sources:
  - title: "Enhance fine details in raw images"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/enhance-details.html"
  - title: "Save metadata to external sidecar files"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/organize-photos-in-lightroom-classic/create-xmp-acr-files.html"
  - title: "What's New in Lightroom Classic 14.4, Mobile & Desktop (June 2025)? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/whats-new-in-lightroom-2025-06/"
---

# Denoise, Raw Details and Super Resolution

**Develop > Detail** (**D**) exposes these controls directly since 14.4. Edits stay on the current photo. Keep **.lrcat-data** beside the catalog for the generated data.

1. Enable **Denoise** on a supported raw or linear DNG. At 100%, try Amount 30–50 and compare grain against narrow edges. Lower it if low-contrast texture disappears.
2. **Raw Details** improves interpolation on Bayer and X-Trans mosaic raws at the same dimensions. Rendered JPEGs and merged linear DNGs lack that mosaic.

![3000 × 2000 · Denoise · 6 MP · Super Res · 24 MP](./assets/controls.svg)

3. **Super Resolution** doubles each dimension, quadrupling pixels. JPEG and TIFF also qualify. It already includes Raw Details where applicable. Use it when crop or print size requires extra samples.
4. Run enhancement before Remove and AI masks. After changing it, open **AI Edit Status** for dependent edits that need updating. **Sync Settings** can queue processing across supported files.

![Color noise · Reduced noise](./assets/comparison.png)
