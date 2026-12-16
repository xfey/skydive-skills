---
name: photoshop-print-soft-proof
title: "CMYK soft proofing, gamut warnings and profile conversion"
description: "Preview the press profile, isolate out-of-gamut colors and convert a delivery copy with the same rendering intent."
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: en
os: [macos, windows]
tags: [soft proof, gamut warning, CMYK, ICC profile]
sources:
  - title: "Identify and correct out-of-gamut colors in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-modes/identify-and-correct-out-of-gamut-colors.html"
  - title: "Change color profiles in Photoshop on desktop | Photoshop"
    url: "https://helpx.adobe.com/photoshop/desktop/adjust-color/color-profiles/change-a-documents-color-profile.html"
  - title: "Basic Color Management in Photoshop for beginners - PhotoshopCAFE"
    url: "https://photoshopcafe.com/basic-color-management-in-photoshop-for-beginners/"
---

# CMYK soft proofing, gamut warnings and profile conversion

Use the ICC profile for the actual press and stock. Keep the tagged RGB master for other output conditions.

1. Choose `View > Proof Setup > Custom`. Set **Device to Simulate** to the press ICC. Leave **Preserve Numbers** off when simulating a conversion.
2. Compare **Relative Colorimetric** with **Black Point Compensation** against **Perceptual**. Toggle **Simulate Paper Color** to judge paper white when the profile supports it.
3. Toggle **Proof Colors** with **Cmd+Y** (Windows **Ctrl+Y**). Use **Shift+Cmd+Y** (Windows **Shift+Ctrl+Y**) for **Gamut Warning**. Note where warning patches break up detail, then turn the overlay off.

![Gamut preview · RGB colors, Warning areas, Press preview](./assets/diagram.svg)

4. On a masked **Hue/Saturation** layer reduce the affected hue’s saturation by **5–15** and recheck the proof. Group these print-only edits.
5. For CMYK delivery flatten a duplicate and use `Edit > Convert to Profile` with the same ICC and intent. Embed the profile when saving TIFF. **Assign Profile** would reinterpret existing numbers.

![Profile handling · Proof Colors, Gamut Warning, Convert to Profile](./assets/settings.svg)
