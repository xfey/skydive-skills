---
name: premiere-pro-log-rec709-color-management
title: "Normalize mixed Log and Rec.709 footage for SDR"
description: "Correct source color tags, tone-map once and check the Rec.709 output with Lumetri Scopes."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Log", "Rec.709", "color management", "input LUT", "tone mapping"]
sources:
  - title: "Configure clips for Color Management in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/color-management-using-clip-modify.html"
  - title: "Configure sequence color management in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/configuring-sequence-color-management.html"
  - title: "Color Management and Lumetri Color in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/lumetri-enhancements.html"
  - title: "Understand Lumetri Scopes in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/add-color-effects/available-lumetri-scopes.html"
---

# Normalize mixed Log and Rec.709 footage for SDR

A flat S-Log3 take and an in-camera Rec.709 shot should reach the same display space before creative grading.

1. Select the Log clip and open **Window > Lumetri Color**. Expand **Settings > Source Clip**. Read **Media Color Space** against the camera report, including both gamut and gamma.
2. For a mistagged non-RAW file use **Override Media Color Space** and select its actual pair, e.g. S-Gamut3.Cine/S-Log3. Leave correctly tagged Rec.709 alone.

![A single managed conversion](./assets/transform.svg)

3. In **Sequence > Sequence Settings > Color** choose **Wide Gamut (Tone Mapped)** and set **Output Color Space** to **Rec.709**. Leave **Preserve RGB** off on managed clips.
4. Leave **Input LUT** empty for automatic conversion. If a technical LUT already converts Log to 709, remove it before comparing managed output. A second conversion can crush shadows and clip skies.
5. Open **Window > Lumetri Scopes** and inspect the Luma waveform. Check a bright textured cloud for a flat ceiling, then adjust **Basic Correction > Highlights** on the affected shot.

![Contrast after Log conversion](./assets/before-after.png)
