---
name: premiere-pro-lumetri-scope-balance
title: "Lumetri Scopes: Luma Waveform, RGB Parade and IRE"
description: "Read tonal limits and neutral-channel alignment to separate exposure errors from color casts."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
category: video
lang: en
os: [macos, windows]
tags: ["Lumetri Scopes", "RGB parade", "waveform", "IRE", "white balance"]
sources:
  - title: "Display Lumetri Scopes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/display-lumetri-scopes.html"
  - title: "Understand Lumetri Scopes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
  - title: "Adjust basic color correction in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/color-correction-fundamentals/basic-color-correction-options.html"
  - title: "Pro Tips for Stunning Color Grading — Premiere Gal"
    url: "https://premieregal.com/blog/2024/5/21/pro-tips-for-stunning-color-grading"
---

# Lumetri Scopes: Luma Waveform, RGB Parade and IRE

Each trace preserves horizontal image position. Height represents signal level. Parade displays separate red, green and blue traces side by side.

1. Open **Window > Lumetri Scopes**. Right-click inside and enable **Waveform** with type **Luma**, plus **Parade (RGB)**. Clear **Clamp Signal** to see excursions.

2. In **Window > Lumetri Color > Basic Correction** use the white balance eyedropper on a neutral patch with detail in all three channels. Clipped pixels give unreliable readings.

![Gray card traces across RGB channels](./assets/parade.svg)

3. Compare the same patch in each parade column. If blue sits above red, warm **Temperature**. If green remains high, move **Tint** toward magenta until the three traces align.

4. Set midtones with **Exposure** and endpoints with **Whites** and **Blacks**. For conventional SDR, black is at 0 IRE and reference white at 100 IRE.

5. Lower **Highlights** at a flat ceiling. If the plateau merely moves down, source detail may already be clipped. **Clamp Signal** affects only the scope display.

![Preserve texture near white](./assets/before-after.png)
