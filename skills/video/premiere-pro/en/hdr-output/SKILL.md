---
name: premiere-pro-hdr-output
title: "HDR Output: Rec.2100 HLG, PQ and HEVC Metadata"
description: "Align sequence output, monitoring and 10-bit HEVC encoding with the required HDR transfer function."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["HDR", "Rec.2100", "HLG", "PQ", "HEVC"]
sources:
  - title: "Configure sequence output color space in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/configure-sequence-output-color-space.html"
  - title: "Create and export HDR videos for YouTube on Mac"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/create-and-export-hdr-videos-for-youtube-on-mac.html"
  - title: "Video encoding settings reference for Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/export-files/video-encoding-settings.html"
---

# HDR Output: Rec.2100 HLG, PQ and HEVC Metadata

HLG uses a relative signal. PQ represents absolute display luminance. Changing tags alone cannot convert between them.

1. Open **Sequence > Sequence Settings** and expand the color management controls. In **Output Color Space** choose **Rec.2100 HLG** or **Rec.2100 PQ** to match the delivery specification.

2. Check source color interpretation before grading. Use an HDR-capable display and enable **Display Color Management** and supported extended dynamic range monitoring. Read HDR scopes for peak levels.

3. Press **Cmd+M** (Windows **Ctrl+M**). For PQ, open the **Preset** menu > **More presets** and search for **HEVC - Match Source - PQ**. For HLG choose matching HLG output.

![HDR transfer and mastering metadata](./assets/controls.svg)

4. Under **Video** check **Profile > Main 10**, export color space and dimensions. Ten-bit precision alone does not specify the transfer function.

5. For HDR10 PQ metadata use the mastering display’s actual primaries and luminance. **MaxCLL** reports the brightest content level. **MaxFALL** reports the highest frame-average light level.
