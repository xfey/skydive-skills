---
name: final-cut-pro-log-camera-lut
title: "Camera LUTs and a Log to Rec. 709 grade"
description: "Normalize Log at source and grade the converted image in an SDR project."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Camera LUT", "Log", "Rec. 709"]
sources:
  - title: "Apple · Apply LUTs"
    url: "https://support.apple.com/guide/final-cut-pro/apply-luts-ver24f966423/mac"
  - title: "Apple · Use wide-gamut HDR color processing"
    url: "https://support.apple.com/guide/final-cut-pro/use-wide-gamut-hdr-color-processing-ver1cd9629a5/mac"
  - title: "Apple · Change clip effect order"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-effect-order-ver761c7810/mac"
---

# Camera LUTs and a Log to Rec. 709 grade

A camera LUT is an input conversion applied before clip effects. Final Cut Pro may have selected one from metadata on import.

1. Select the project and press **⌘J**. In `Modify` confirm `Standard – Rec. 709` as the project color space for this SDR workflow.

2. Select the browser source. In `Info inspector > Settings > Camera LUT` inspect the detected conversion before applying any effect.

![One technical conversion · Log source / Camera LUT / Color Wheels / Rec. 709](./assets/diagram.svg)

3. Choose the recording profile matching the source gamma and gamut. A camera LUT change affects uses of that source. Choose `None` if a separate technical LUT will do the conversion.

4. Open scopes (**⌘7**). In the Color inspector (**⌘6**) choose `Add Correction > Color Wheels` and adjust balance, black level and highlights. Detail clipped by an input transform may require a different transform.

5. For a subsequent look choose a LUT expecting Rec. 709 input. A second Log conversion compounds contrast and saturation.
