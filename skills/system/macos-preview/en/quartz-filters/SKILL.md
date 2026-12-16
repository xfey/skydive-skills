---
name: macos-preview-quartz-filters
title: "Quartz filters and PDF compression"
description: "Balance scan detail, grayscale, file size and web loading at export."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Reduce File Size", "Gray Tone", "Create Linearized PDF"]
sources:
  - title: "Add effects to a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/add-effects-to-a-pdf-prvw1510/mac"
  - title: "Reduce the size of a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/reduce-the-size-of-a-pdf-prvw1509/mac"
  - title: "Add or modify Quartz filters · Apple Support"
    url: "https://support.apple.com/guide/colorsync-utility/add-or-modify-quartz-filters-csync006/mac"
---

# Quartz filters and PDF compression

Balance scan detail, grayscale, file size and web loading at export.

1. `File > Export` → **Format** → **PDF** exposes **Quartz Filter**. Choose **Reduce File Size** and save under a new name to compare with the source.

2. Compression can soften fine lettering in scans. Compare both at the same scale and check file size in `⌘I`. Already compressed files may barely shrink.

3. Where offered, **Optimize images for screen** targets display size. **Save images as JPEG** favors photographs and can add artifacts around fine lines.

![Original · Color  /  Gray Tone · Shades  /  Black & White · 2 tones](./assets/diagram.svg)

4. **Create Linearized PDF** rearranges data so a browser can start showing pages early. It does not guarantee a smaller file.

5. **Gray Tone** retains intermediate grays. **Black & White** reduces tones to two extremes. **Create Generic PDFX-3 Document** targets print exchange and still needs the printer’s preflight checks.

6. In `ColorSync Utility > Filters`, copy a locked filter or click **+**. Use **Add Image Effects Component** for sampling and compression. Under **Add Domain Information** allow use in apps so Preview can list the filter.
