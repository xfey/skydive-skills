---
name: acrobat-optimizer-images
title: "Audit space usage and downsample images"
description: "Locate dominant PDF objects and choose resolution thresholds and compression by image type."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["PDF Optimizer", "Audit space usage", "Downsample", "JPEG2000", "ZIP"]
sources:
  - title: "View storage space used by different elements in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/audit-space.html"
  - title: "PDF optimizer settings"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
  - title: "Reduce PDF file size with advanced options"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/advance-size-reduction.html"
---

# Audit space usage and downsample images

Locate dominant PDF objects and choose resolution thresholds and compression by image type.

1. Choose `File > Save as Other > Optimized PDF` (Windows start in **Menu**) > **Audit space usage**. Compare bytes and percentages for images, fonts, content streams, forms and comments. The largest category is a good starting point for optimization.

2. In **Images** set color, grayscale and monochrome separately. For example, downsample to 300 ppi only above 450 ppi. A 400 ppi image keeps its resolution but compression can still alter its encoded data.

![Audit → Images 80% · Above 450 ppi → 600 → 300 ppi · Below threshold → 400 → 400 ppi](./assets/optimizer-images.svg)

3. Use **JPEG** for continuous tones, **ZIP** for lossless flat-color graphics, or **JPEG2000** with a compatible reader and suitable quality. For monochrome scans CCITT Group 4 preserves bilevel pixels. Avoid lossy symbol substitution on fine digits.

4. Enable **Optimize images only if there is a reduction in size**. Save the settings as a preset and write a copy. Audit again to distinguish image savings from remaining font or attachment overhead.
