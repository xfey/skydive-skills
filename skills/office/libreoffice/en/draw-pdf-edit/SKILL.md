---
name: libreoffice-draw-pdf-edit
title: "PDF import and text consolidation in Draw"
description: "Edit imported page objects, join fragmented lines and preserve an ODG source."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "PDF", "Consolidate Text", "ODG"]
sources:
  - title: "Consolidate Text Boxes"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/01/consolidatetext.html"
  - title: "Opening Documents"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/doc_open.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/01/ref_pdf_export_general.html"
---

# PDF import and text consolidation in Draw

Open a standard PDF with `File > Open` in Draw. A hybrid PDF may instead open its embedded editable document.

1. Choose the page in the page pane. Double-click imported text to edit a fragment or select a graphic to reposition it.

2. Select related text boxes and choose `Shape > Consolidate Text`. Punctuation influences how paragraphs are inferred. Adjust breaks and spacing afterwards.

![PDF page · Consolidate · Export](./assets/draw-pdf-edit.svg)

3. Font substitution can change line lengths. A scanned page may be just one bitmap with no text objects to consolidate.

4. Save the editable drawing as `.odg`. Generate a new PDF through `File > Export As > Export as PDF`.
