---
name: indesign-separations-preview
title: "Separations Preview and total area coverage"
description: "Isolate individual plates, sample ink percentages and locate areas exceeding the press limit."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Separations Preview", "Ink Limit", "TAC", "Overprint Preview"]
sources:
  - title: "Preview color separations and ink coverage"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/preview-color-separations-and-ink-coverage.html"
  - title: "Overprint strokes and fills"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/overprint-strokes-and-fills.html"
  - title: "Change the black overprint setting"
    url: "https://helpx.adobe.com/indesign/desktop/print/color-output-and-separations/change-the-black-overprint-setting.html"
---

# Separations Preview and total area coverage

Total area coverage (TAC) adds the ink percentages at one location. A CMYK pixel can total up to 400%.

1. **Plates.** Open `Window > Output > Separations Preview` and set View to Separations. Inspect CMYK and named spot rows. Toggle eyes to combine plates or `⌘`‑click (`Ctrl`‑click) a name to isolate it.

2. **Read.** Move the pointer over artwork to read channel values. A single plate appears black by default. Deselect Show Single Plates In Black to see its assigned color. Hide K to check whether fine black text knocks out beneath it.

![CMYK plates · 80 + 75 + 70 + 90 = 315% · Ink Limit · 300% · Red marks 15 points over the limit](./assets/separations-preview.svg)

3. **Threshold.** Choose Ink Limit and enter the paper and press limit. At 300%, C80 + M75 + Y70 + K90 = 315% exceeds the limit by 15 points. Excess appears red against grayscale, with deeper red for larger excess.

4. **Correction.** Reduce process components in a swatch or correct the source image separation. Check the overlap with Overprint Preview on. Preview covers visible layers and cannot show physical trapping or halftone dots.
