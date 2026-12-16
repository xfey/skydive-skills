---
name: libreoffice-pdf-export
title: "PDF page ranges, images and outlines"
description: "Choose pages, compress images and preserve document navigation."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "Export as PDF", "Image Compression", "Bookmarks"]
sources:
  - title: "Export as PDF"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
  - title: "PDF Export Links"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_links.html"
---

# PDF page ranges, images and outlines

Choose `File > Export As > Export as PDF` to open **PDF Options**. Direct export bypasses this dialog.

1. On the general tab choose all pages, a range such as `2-5;8` or the current selection where supported.

2. Use lossless compression for diagrams or JPEG quality for photographs. Reducing image resolution downscales raster data.

![Range · Images · Outline](./assets/pdf-export.svg)

3. Enable outline export for PDF bookmarks generated from Writer outline levels. Bold text alone supplies no level.

4. Review external link handling on the links tab, then export. Relative file links depend on the destination folder structure.
