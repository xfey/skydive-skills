---
name: obs-studio-color-correction-lut
title: "Color correction and LUT strength"
description: "Order SDR tonal adjustments and a lookup table, then blend the transformed colors with the input."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Color Correction", "Apply LUT", "Amount"]
sources:
  - title: "Color Correction Filter"
    url: "https://obsproject.com/kb/color-correction-filter"
  - title: "Apply LUT Filter"
    url: "https://obsproject.com/kb/apply-lut-filter"
  - title: "OBS Studio · obs-filters · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/en-US.ini"
---

# Color correction and LUT strength

Source effects process the image in sequence. Feeding corrected pixels into a nonlinear lookup table generally differs from correcting its output.

1. Right-click an SDR source and open `Filters`. Add `Color Correction` in `Effect Filters`. Place it above the LUT for input matching.

2. Use `Brightness` for an overall offset, `Contrast` for tonal separation and `Gamma` to redistribute midtones. Preserve highlight detail before the lookup.

3. `Saturation` changes color intensity and `Hue Shift` rotates hues. `Opacity` instead changes how much of the lower layer shows through.

![Input and mapped swatches mixed at strengths 0, 0.5 and 1](./assets/diagram.svg)

4. Add `Apply LUT` and set `Path` to a compatible .cube or formatted LUT PNG. Match the table’s expected input space. A regular photograph cannot serve as the lookup grid.

5. `Amount` ranges from 0 to 1. At 0 the input passes through, 1 applies the full mapping and 0.5 mixes the two equally. Move correction below the LUT for a final trim.
