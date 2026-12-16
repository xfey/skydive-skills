---
name: lightroom-classic-profiles-presets
title: "Profiles, preset strength and adaptive masks"
description: "Profiles change the rendering baseline, while presets write saved settings and can regenerate selections for each photo."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Profiles", "Presets", "Amount", "Adaptive"]
sources:
  - title: "How to adjust image tone and color, and work in grayscale in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/image-tone-color.html"
  - title: "Apply Presets in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/apply-presets.html"
  - title: "Lightroom Classic Masking tool"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/masking.html"
  - title: "How do I import Profiles and Presets into Classic? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/classic-import-profiles-presets/"
---

# Profiles, preset strength and adaptive masks

**Develop > Basic > Profile > Browse** opens the grid. Hover to preview Adobe Raw, Camera Matching or creative looks. Applying a profile leaves adjustment slider values in place.

1. Use **Amount** on profiles that support it. A camera-specific profile may disappear for JPEGs or a different camera. Click the star for Favorites. To add XMP or ZIP packages, use **Presets > + > Import Presets**.
2. Click **Presets > + > Create Preset**. Start with no fields checked. Add only reusable settings, leaving Exposure and White Balance out to retain individual corrections.

![Profile · Saved settings · AI mask per photo](./assets/controls.svg)

3. Enable **Support Amount Slider** when available. **100** applies the saved strength. Lower values temper it and values above 100 amplify compatible settings.
4. Include an AI Subject or Sky mask for an adaptive preset. Selection is recalculated on application. Fixed brush strokes retain their image coordinates.
