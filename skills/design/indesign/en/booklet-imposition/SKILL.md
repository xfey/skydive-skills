---
name: indesign-booklet-imposition
title: "Print Booklet, saddle stitch and creep"
description: "Calculate sheet counts, read imposed page pairs and distribute creep across nested sheets."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Print Booklet", "2-up Saddle Stitch", "Imposition", "Creep"]
sources:
  - title: "Impose documents for booklet printing"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-booklets/impose-documents-for-booklet-printing.html"
  - title: "Booklet types"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-booklets/booklet-types.html"
  - title: "Adjust creep settings in booklets"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-booklets/adjust-creep-settings-in-booklets.html"
  - title: "Preview booklet printing"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-booklets/preview-booklet-printing.html"
---

# Print Booklet, saddle stitch and creep

Print Booklet makes printer spreads at output. The Pages panel keeps the original reading order.

1. **Setup.** Choose `File > Print Booklet > Setup` and select **2-up Saddle Stitch**. Set the range and use Print Settings for sheet size, orientation and marks. A sheet needs space for two pages side by side plus production areas.

2. **Count.** Each folded sheet carries four pages. Round the page count up to a multiple of four and divide by four. Ten pages need three sheets including two blanks.

![Outer sheet · Front and back · left binding · Inner sheet · Center spread is 4–5](./assets/booklet-imposition.svg)

3. **Pairs.** In Preview, an eight-page left-bound booklet starts with 8 beside 1, backed by 2 beside 7. The inner sheet pairs 6 with 3 and 4 with 5. Binding direction affects left and right placement.

4. **Creep.** Negative values hold the cover fixed and shift inner content toward the spine. Positive values hold the center fixed. For more than one sheet the step is total creep ÷ (sheets − 1), split equally between the two pages.
