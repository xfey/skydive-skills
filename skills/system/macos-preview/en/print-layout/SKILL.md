---
name: macos-preview-print-layout
title: "Print scaling and multiple pages per sheet"
description: "Fit complete images, fill the paper or arrange several originals on one sheet."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Scale to Fit", "Copies per page", "Pages per Sheet"]
sources:
  - title: "Print PDFs and images · Apple Support"
    url: "https://support.apple.com/guide/preview/print-pdfs-and-images-prvw15175/mac"
  - title: "Change Preview settings · Apple Support"
    url: "https://support.apple.com/guide/preview/change-preview-settings-prvw5518ecc0/mac"
---

# Print scaling and multiple pages per sheet

Fit complete images, fill the paper or arrange several originals on one sheet.

1. `File > Print` (`⌘P`) → **Preview** provides **Auto Rotate** to match orientation to paper. Set the paper size before adjusting scale.

2. Set **Scale** to a percentage for a known print size. At 100% the printable area can still exclude the edges.

3. Choose `Scale to Fit > Print Entire Image` to preserve every edge. A mismatch in proportions leaves margins.

![Fit · Full image  /  Fill · Trim edges  /  Layout · 4 per sheet](./assets/diagram.svg)

4. **Fill Entire Paper** enlarges the image until the sheet is covered, trimming overflow along the longer dimension.

5. Use **Copies per page** to repeat one original. To arrange different pages on one sheet, open `Layout > Pages per Sheet` and choose the number of slots.

6. The layout also applies to `PDF > Save as PDF`. Set both counts to one when each source page should remain separate.
