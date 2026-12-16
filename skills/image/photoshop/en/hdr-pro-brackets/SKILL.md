---
name: photoshop-hdr-pro-brackets
title: "Merge to HDR Pro, ghost removal and tone mapping"
description: "Merge exposure brackets into a 32-bit master and control highlight and shadow compression for lower bit depths."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [HDR Pro, bracketing, deghost, tone mapping]
sources:
  - title: "Merge photos into HDR images in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/hdr-and-channel-manipulation/merge-photos-into-an-hdr-image.html"
  - title: "Convert HDR images to lower bit depths in Photoshop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/hdr-and-channel-manipulation/convert-an-hdr-image-to-a-lower-bit-depth.html"
---

# Merge to HDR Pro, ghost removal and tone mapping

Bracket at **1–2 EV** intervals by varying shutter speed. Keep aperture and ISO fixed so depth of field and noise stay consistent.

1. Choose `File > Automate > Merge to HDR Pro`. Add the bracket and check **Attempt to Automatically Align Source Images** for small shifts.
2. Enable **Remove Ghosts** for moving regions. Click the thumbnail with the clearest detail there to change the reference. The green border marks the active frame.
3. For a master choose **32 Bit**. Leave **Complete Toning in Adobe Camera Raw** off to keep the merge untoned. The white point slider changes the preview.

![Exposure bracket · −2 EV · Highlights, 0 EV · Midtones, +2 EV · Shadows](./assets/diagram.svg)

4. On a duplicate choose `Image > Mode > 16 Bits/Channel`. **Local Adaptation** adjusts contrast by region. Use **Highlight** and **Shadow** to recover detail at the tonal extremes.
5. Under **Edge Glow**, **Radius** sets the size of the local region. Lower **Strength** to reduce halos at contrast boundaries.

![Merge to HDR Pro · Moving detail, Master, Output](./assets/settings.svg)
