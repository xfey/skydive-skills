---
name: indesign-bleed-slug
title: "Trim size, margins, bleed and slug geometry"
description: "Define inside and outside production boundaries and pass document bleed to a print PDF."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Document Setup", "Margins and Columns", "Bleed", "Slug"]
sources:
  - title: "Change document setup, margins, and columns"
    url: "https://helpx.adobe.com/indesign/desktop/create-and-organize-pages/create-documents/change-document-setup.html"
  - title: "Print bleed and slug areas"
    url: "https://helpx.adobe.com/indesign/desktop/print/page-set-up-and-printer-marks/print-bleed-and-slug-areas.html"
  - title: "Adobe PDF export options in InDesign"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/adobe-pdf-export-options.html"
---

# Trim size, margins, bleed and slug geometry

Page width and height describe the finished trim. Margins sit inside it. Bleed and slug distances both start at the trim edge.

1. **Geometry.** Choose `File > Document Setup` and expand **Bleed and Slug**. Link the four fields for equal offsets or unlink to specify inside and outside separately on facing pages.

2. **Bleed.** Extend the frame and its visible image to the red line. With 3 mm on every edge a 210 × 297 mm page covers 216 × 303 mm before trimming. Use the printer’s actual allowance.

![Trim and margin · White edge · inner margin guides · Bleed and slug · Red bleed · blue production boundary](./assets/bleed-slug.svg)

3. **Interior.** Use `Layout > Margins and Columns` on selected pages or a parent. Margin guides position live text without clipping objects. Put production notes beyond the bleed but within the slug.

4. **Output.** In `Adobe PDF (Print) > Marks and Bleeds` enable **Use Document Bleed Settings**. **Include Slug Area** adds the notes separately. Set mark offset at least as large as bleed to keep marks clear.
