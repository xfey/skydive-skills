---
name: indesign-print-pdf
title: "Print PDF presets, PDF/X color and transparency"
description: "Choose between flattened and live transparency, carry bleed and set a destination and output intent."
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: ["Adobe PDF (Print)", "PDF/X-1a", "PDF/X-4", "Marks and Bleeds", "Transparency Flattener"]
sources:
  - title: "Export PDFs for printing"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/export-pdfs-for-printing.html"
  - title: "Manage PDF presets"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/manage-pdf-presets.html"
  - title: "Adobe PDF export options in InDesign"
    url: "https://helpx.adobe.com/indesign/desktop/save-export-and-publish/save-and-export/adobe-pdf-export-options.html"
  - title: "Produce print-ready PDF files"
    url: "https://helpx.adobe.com/indesign/desktop/print/print-production-and-file-creation/produce-print-ready-pdf-files.html"
  - title: "Apply flattener presets for output"
    url: "https://helpx.adobe.com/indesign/desktop/apply-color/advanced-color-techniques/apply-flattener-presets-for-output.html"
---

# Print PDF presets, PDF/X color and transparency

The PDF/X standard constrains color and transparency. Marks, bleed and page range still depend on the delivery specification.

1. **Export.** Press `⌘E` (`Ctrl+E`) for `File > Export`, choose Adobe PDF (Print) and a PDF/X preset. In General choose Pages for individual trim boxes or Spreads when a spread must form one PDF page.

2. **Standard.** PDF/X-1a:2001 requires CMYK or spot print colors and flattened transparency. At Acrobat 4 compatibility (PDF 1.3), choose the Transparency Flattener preset in Advanced. PDF/X-4 preserves live transparency and supports color-managed RGB.

![PDF/X-1a:2001 · Flattened regions · CMYK and spots · PDF/X-4 · Live transparency · managed color](./assets/print-pdf.svg)

3. **Marks and Bleeds.** Enable Use Document Bleed Settings. Include only requested marks, with Offset at least the bleed depth for crop marks. Include Slug Area adds the production notes separately.

4. **Output.** Choose the specified Destination ICC profile. Convert to Destination (Preserve Numbers) keeps native and untagged same-space values while converting other spaces and mismatched tagged colors. No Color Conversion keeps source values when permitted. Set the PDF/X output intent to the intended printing condition.
