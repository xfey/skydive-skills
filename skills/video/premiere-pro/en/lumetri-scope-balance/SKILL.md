---
name: premiere-pro-lumetri-scope-balance
title: "Balance an interview with waveform and RGB parade"
description: "Read spatial traces, neutralize a gray card and protect bright detail in an SDR interview."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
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

# Balance an interview with waveform and RGB parade

Use a frame with a gray card on the left and a sunlit shirt on the right. Scopes preserve that horizontal order.

1. Open **Window > Lumetri Scopes**. Right-click inside and enable **Waveform** with type **Luma**, plus **Parade (RGB)**. Clear **Clamp Signal** to see excursions.
2. In **Lumetri Color > Basic Correction** click the white balance eyedropper on the matte gray patch. Avoid specular highlights and clipped white fabric.

![Gray card traces across RGB channels](./assets/parade.svg)

3. Compare the same patch in each parade column. If blue sits above red, warm **Temperature**. If green remains high, move **Tint** toward magenta until the three traces align.
4. Use **Exposure** for the midtones, then **Whites** and **Blacks** for the extremes. For this SDR shot keep textured whites near 90–95 IRE and dark folds just above 0.
5. Lower **Highlights** if the shirt turns into a shelf. A flat line that merely moves down suggests clipped source detail. Clamping the scope changes only its display.

![Preserve texture near white](./assets/before-after.png)
