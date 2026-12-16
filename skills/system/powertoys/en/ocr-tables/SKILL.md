---
name: powertoys-ocr-tables
title: "Copy Text Extractor tables as tab-separated cells"
description: "Choose a table or single-line interpretation before completing an OCR capture."
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: en
os: [windows]
tags: ["Text Extractor", "Table mode", "Single line"]
sources:
  - title: "Text Extractor · Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/windows/powertoys/text-extractor"
  - title: "OverlayPage.xaml.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/PowerOCR/PowerOCR/PowerOCRXAML/Views/OverlayPage.xaml.cs"
  - title: "TableTextFormatter.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/modules/PowerOCR/PowerOCR.Core/Formatting/TableTextFormatter.cs"
---

# Copy Text Extractor tables as tab-separated cells

Choose a table or single-line interpretation before completing an OCR capture.

1. Enable **PowerToys Settings > Text Extractor**, then press **Win+Shift+T**. Select the overlay’s OCR language to match the table.

2. Toggle **Table** on the toolbar or press **T** while the overlay is active. This uses the visual positions of words to infer rows and columns.

3. Drag across complete rows with aligned column gaps. Keep captions out of the rectangle. Hold **Shift** during the drag to move the box.

![Mode — T → Table → Clipboard — Tabs + line breaks → Paste — Ctrl + V](./assets/diagram.svg)

4. Release and press **Ctrl+V** in a spreadsheet cell. Tabs separate columns and line breaks separate rows. Merged headings can shift inferred columns.

5. For wrapped prose switch Table off and toggle **Single line** with **S**. Turn both off to retain ordinary recognized line breaks.
