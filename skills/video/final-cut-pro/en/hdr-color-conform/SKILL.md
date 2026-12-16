---
name: final-cut-pro-hdr-color-conform
title: "Wide Gamut HDR projects and Color Conform"
description: "Coordinate library processing, project color space and clip tone mapping."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Wide Gamut HDR", "Color Conform", "HLG", "PQ"]
sources:
  - title: "Apple · Use wide-gamut HDR color processing"
    url: "https://support.apple.com/guide/final-cut-pro/use-wide-gamut-hdr-color-processing-ver1cd9629a5/mac"
  - title: "Apple · Use automatic color management and Color Conform"
    url: "https://support.apple.com/guide/final-cut-pro/automatic-color-management-conform-ver808063493/mac"
  - title: "Apple · Export HDR files"
    url: "https://support.apple.com/guide/final-cut-pro/export-hdr-files-ver504d31dd2/mac"
---

# Wide Gamut HDR projects and Color Conform

The library defines the working gamut. Project settings define the rendered output. Color Conform maps mismatched sources.

1. Select the library and press **⌃⌘J**. Click `Modify` and choose `Wide Gamut HDR` for Rec. 2020 working primaries.

2. Select the project and press **⌘J**. Click `Modify` and choose Rec. 2020 HLG or PQ for HDR. A Rec. 709 project can share this library.

![One wide-gamut library · Wide Gamut HDR / Rec. 709 · SDR / Rec. 2020 · HLG / Rec. 2020 · PQ](./assets/diagram.svg)

3. Start with automatic color management. For an override open `Video inspector > Color Conform > Type > Manual` and choose the matching conversion.

4. For SDR in HLG, 75% maps reference white below peak to reserve highlight room. SDR to PQ defaults to 203 nits for reference white.

5. For an SDR trim use a Rec. 709 project and the matching HDR-to-SDR conversion. Avoid stacking an equivalent HDR Tools transform. Export HDR using a compatible 10-bit codec.
