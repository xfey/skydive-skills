---
name: premiere-pro-log-rec709-color-management
title: "Color Management: Source Overrides, Tone Mapping and Rec.709 Output"
description: "Interpret Log and SDR sources and separate input conversion from sequence output mapping."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "26.x"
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

# Color Management: Source Overrides, Tone Mapping and Rec.709 Output

Source metadata defines how values enter the working space. The sequence output determines the display and export reference space.

1. Select the Log clip and open **Window > Lumetri Color**. Expand **Settings > Source Clip**. Read **Media Color Space** against the camera report, including both gamut and gamma.

2. For a mistagged non-RAW file use **Override Media Color Space** and select its actual pair, e.g. S-Gamut3.Cine/S-Log3. Leave correctly tagged Rec.709 alone.

![A single managed conversion](./assets/transform.svg)

3. In **Sequence > Sequence Settings > Color** choose **Wide Gamut (Tone Mapped)** and set **Output Color Space** to **Rec.709**. Leave **Preserve RGB** off on managed clips.

4. For automatic conversion leave **Input LUT** empty. A second Log-to-Rec.709 transform can crush shadows and clip highlights. **Preserve RGB** bypasses input conversion for the selected source.

5. Open **Window > Lumetri Scopes** and view the Luma waveform. Flat highlight plateaus can indicate clipping. Compare the source interpretation and tone mapping before adjusting **Basic Correction > Highlights**.

![Contrast after Log conversion](./assets/before-after.png)
