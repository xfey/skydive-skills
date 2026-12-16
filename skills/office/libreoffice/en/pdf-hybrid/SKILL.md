---
name: libreoffice-pdf-hybrid
title: "Hybrid PDF and embedded ODF source"
description: "Publish a readable PDF that reopens with native document structure."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "Hybrid PDF", "Embedded ODF", "Editable PDF"]
sources:
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
  - title: "Export as PDF"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export.html"
---

# Hybrid PDF and embedded ODF source

Open `File > Export As > Export as PDF` and select the general tab.

1. Enable **Hybrid PDF (embed ODF file)**. The PDF contains the rendered pages and an editable OpenDocument payload.

2. A PDF reader displays the rendered pages. LibreOffice can open the embedded Writer, Calc, Impress or Draw document in its native module.

![Hybrid PDF · PDF reader · LibreOffice](./assets/pdf-hybrid.svg)

3. Edits to the reopened document require a new export to update the visible PDF. Embedding generally increases file size.

4. The embedded source can include material outside the visible page range. Clear the option for a page-only publication.
