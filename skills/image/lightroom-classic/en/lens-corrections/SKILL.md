---
name: lightroom-classic-lens-corrections
title: "Lens profiles, chromatic aberration and Defringe"
description: "Lens Corrections compensates for optical distortion, corner shading and color fringes with independent controls."
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: en
os: [macos, windows]
tags: ["Lens Corrections", "Profile", "Chromatic Aberration", "Defringe"]
sources:
  - title: "How to retouch photos in Lightroom Classic"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "How to correct distorted horizontal and vertical perspective in photos using Lightroom CC 2015.6"
    url: "https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/guided-upright-perspective-correction.html"
---

# Lens profiles, chromatic aberration and Defringe

**Develop > Lens Corrections > Profile** offers **Enable Profile Corrections**. Verify Make, Model and Profile against the lens metadata before using Transform.

1. **Distortion** and **Vignetting** at 100 apply the profile’s normal compensation. Reduce either independently. Some raw files include built-in corrections that cannot be disabled.

2. Enable **Remove Chromatic Aberration** for lateral red/green or blue/yellow edges. Inspect contrast boundaries near the corners at 100% or closer.

![Distortion · Vignetting · Purple fringe](./assets/controls.svg)

3. For residual purple or green, open **Manual > Defringe**. Use the eyedropper directly on the colored rim. Increase the corresponding Amount only until the rim disappears.

4. Drag the hue range endpoints to protect legitimate colors. Hold **Option** (Windows **Alt**) while adjusting Amount to isolate affected edges. Narrow the range if surrounding texture loses color.
