---
name: affinity-photo-astrophotography-stack
title: "Astrophotography frame calibration and background removal"
description: "Group light and calibration frames by session, reject outliers and subtract a sampled sky gradient."
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: en
os: [macos, windows]
tags: ["Astrophotography", "Calibration frames", "Files", "Sigma clipping", "Remove Background"]
sources:
  - title: "Affinity Photo 2 · About astrophotography stacking"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Astrophotography/astro_about.html"
  - title: "Affinity Photo 2 · Creating an astrophotography stack"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Astrophotography/astro_creating.html"
  - title: "Affinity Photo 2 · Stacking Options panel (Astrophotography Stack Persona only)"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Astrophotography/astro_panelStackingOptions.html"
  - title: "Affinity Photo 2 · Remove Background"
    url: "https://affinity.help/photo2/en-US.lproj/pages/Filters/filter_removeBackground.html"
---

# Astrophotography frame calibration and background removal

Group light and calibration frames by session, reject outliers and subtract a sampled sky gradient.

1. Choose **File > New Astrophotography Stack**. In **Files**, set **Type** before each **Add Files**. Start with Light frames. Add a file group per session to keep calibration sets separate.

2. **Dark** frames capture thermal signal and hot pixels. **Flat** frames record uneven illumination and dust. **Bias** measures the electronic offset. Match dark exposure to the light frames.

![Astrophotography frame calibration and background removal · Files · Sigma clipping · Remove Background](./assets/controls.svg)

3. Under **Stacking Options**, pair **Background calibration** with **Sigma clipping**. Lower **Threshold** toward 2 standard deviations for residual hot pixels. Too low can cause banding. Click **Stack**, then **Apply**.

4. After stretching tones, run **Filters > Astrophotography > Remove Background** on a merged pixel copy. Drag the handle onto empty sky, add handles across a gradient and adjust **Output black level** to protect faint detail.
