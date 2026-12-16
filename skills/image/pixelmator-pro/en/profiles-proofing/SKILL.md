---
name: pixelmator-pro-profiles-proofing
title: "Assign, match and soft-proof color profiles"
description: "Preview a printer profile, preserve appearance when converting to sRGB and distinguish CMYK output from RGB editing."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Color Profile", "Soft Proof", "Display P3", "CMYK"]
sources:
  - title: "About color management in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-hk/guide/pixelmator-pro/pix91010c515/mac"
  - title: "Change the color profile of an image in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixb20fc44a5/mac"
  - title: "Export photos, videos, and documents in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pixa7f02d291/mac"
---

# Assign, match and soft-proof color profiles

1. Open `Image > Color Profile` (⇧⌘K). Select **Advanced** and choose an installed RGB profile such as Display P3 or sRGB. Click **Show Details** if Method is hidden.

2. **Assign Profile** reinterprets the same RGB numbers. Use it for a missing or wrong tag when you know the source space. Reassign the original to reverse the interpretation.

3. **Match to Profile** changes values to preserve appearance as closely as possible. Moving P3 colors outside sRGB into sRGB can lose distinctions. Reassigning P3 cannot restore them.

![Same numbers / Matched color / Print simulation](./assets/diagram.svg)

4. Choose `View > Soft Proof Colors > Enable Soft Proof Colors` (⌘Y), then choose the output profile in the same submenu. This changes the preview only.

5. For print, install the printer and paper ICC profile in `/Library/ColorSync/Profiles` at the system root. Toggle proofing to locate gamut losses before editing a copy.

6. Pixelmator Pro edits in RGB. Use `File > Export` and a format offering the destination CMYK or grayscale profile for conversion. A proof alone leaves the file in RGB.
