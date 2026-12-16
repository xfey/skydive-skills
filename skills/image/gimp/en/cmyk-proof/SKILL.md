---
name: gimp-cmyk-proof
title: "CMYK soft proofing and gamut warnings"
description: "Simulate an ink and paper profile while keeping the editing document in RGB."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Soft-Proof Profile", "CMYK", "Proof Colors", "ICC", "Rendering intent"]
sources:
  - title: "GIMP 3.0 — Soft-Proof Profile"
    url: "https://docs.gimp.org/3.0/en/gimp-image-soft-proof-profile-assign.html"
  - title: "GIMP 3.0 — Proof Colors"
    url: "https://docs.gimp.org/3.0/en/gimp-view-soft-proof-view.html"
  - title: "GIMP 3.0 — Mark Out Of Gamut Colors"
    url: "https://docs.gimp.org/3.0/en/gimp-view-soft-mark-out-of-gamut.html"
---

# CMYK soft proofing and gamut warnings

Soft proofing changes the preview. A CMYK file requires separate support in the chosen exporter.

`Image > Color Management > Soft-Proof Profile`

1. Load the printer’s ICC profile for the specified ink, paper and press conditions. Leave the image RGB profile assigned.
2. Choose the soft-proof rendering intent under Image color management. Compare relative colorimetric with black point compensation against perceptual.
3. Enable `View > Color Management > Proof Colors`. Open a second view with proofing off for a side-by-side comparison.

![RGB gamut · Press proof · Out of gamut](./assets/diagram.svg)

4. Enable `View > Color Management > Mark Out Of Gamut Colors`. The warning overlay identifies problem colors and does not become image pixels.
5. Reduce chroma selectively and recheck with warnings off. For unexpected results with linear encoding compare a non-linear copy as recommended by the manual.
