---
name: capture-one-lens-corrections
title: "Lens profiles, falloff and color fringes"
description: "The Lens Correction > Profile choice controls which optical corrections are available for a RAW file."
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: en
os: [macos, windows]
tags: ["Lens Correction", "Manufacturer Profile", "Chromatic Aberration", "Purple Fringing", "Diffraction Correction"]
sources:
  - title: "Applying a specific lens profile"
    url: "https://support.captureone.com/hc/en-us/articles/360002582378-Applying-a-specific-lens-profile"
  - title: "Distortion correction"
    url: "https://support.captureone.com/hc/en-us/articles/360002583378-Distortion-correction"
  - title: "Reducing light falloff"
    url: "https://support.captureone.com/hc/en-us/articles/360002583458-Reducing-light-falloff"
  - title: "Diffraction correction"
    url: "https://support.captureone.com/hc/en-us/articles/360002583198-Diffraction-correction"
  - title: "Removing purple fringing"
    url: "https://support.captureone.com/hc/en-us/articles/360002583158-Removing-purple-fringing"
---

# Lens profiles, falloff and color fringes

The **Lens Correction > Profile** choice controls which optical corrections are available for a RAW file.

1. Compare **Manufacturer Profile** with a matching Capture One lens profile. **Sharpness Falloff** requires profile data supplied by Capture One and is disabled with Manufacturer Profile.

2. Set **Distortion** before cropping. For unlisted lenses try **Generic** for barrel distortion or **Generic Pincushion** for inward bowing.

![Distortion (Straighten lines) · Light Falloff (100% · even field) · Chromatic Aberration (Align channels)](./assets/controls.svg)

3. Raise **Light Falloff** toward 100% for even illumination. For small apertures enable **Diffraction Correction** and examine fine texture at 100% before sharpening.

4. Enable **Chromatic Aberration** and click **…** to analyze residual color separation. For purple edges around highlights use the separate **Purple Fringing** amount, locally if needed.
