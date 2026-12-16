---
name: wps-office-shared-pdf-output
title: "PDF export range, markup and font embedding"
description: "Control which document content survives conversion and preserve type on other devices."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Office", "Range", "Output Settings", "Scanned PDF"]
sources:
  - title: "WPS Docs Output to PDF Feature Guide"
    url: "https://help.wps.com/c/wps-docs-quick-start/2104741989903355905-wps-docs-output-to-pdf-feature-guide"
  - title: "WPS Sheets Export to PDF Feature User Guide"
    url: "https://help.wps.com/c/wps-sheets-quick-start/2104459911458574338-wps-sheets-export-to-pdf-feature-user-guide"
  - title: "WPS Slides Export to PDF Feature Guide"
    url: "https://help.wps.com/c/wps-slides-quick-start/2104502265842356226-wps-slides-export-to-pdf-feature-guide"
---

# PDF export range, markup and font embedding

In Writer choose `File > Output to PDF` or **File > Export to PDF** in Spreadsheets or Presentation. Use WPS’s export dialog for content options.

1. Set a page range in Writer, the sheet scope in Spreadsheets or the slide range in Presentation. Inspect print layout first with `⌘P` (`Ctrl+P`).

2. In Writer **Output Settings** choose whether to include comments and author information. PDF encryption sets access independently of markup visibility.

![Range · Output Settings · Scanned PDF](./assets/shared-pdf-output.svg)

3. Choose image quality and enable **Embed Fonts** where permitted to preserve the intended glyphs. Restricted fonts can block export or require a substitute.

4. Standard output can retain selectable text. The paid **Scanned PDF** mode renders pages as images. Set the destination and choose **Start Output**.
