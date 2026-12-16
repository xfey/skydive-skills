---
name: acrobat-ocr-output
title: "OCR output modes and batch recognition"
description: "Choose a searchable scan, preserve original pixels or rebuild editable text and images."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Recognize text", "Searchable Image", "Editable Text & Images", "OCR"]
sources:
  - title: "Recognize text in scanned documents"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
  - title: "Scanned PDF settings"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/scanned-pdf-settings.html"
  - title: "Edit scanned documents"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/edit-scans.html"
---

# OCR output modes and batch recognition

Choose a searchable scan, preserve original pixels or rebuild editable text and images.

1. Open `All tools > Scan & OCR > In this file` under **Recognize text**. Specify pages and open **Settings**. Set **Document Language** to the printed language. Under **Output**, choose the PDF type. Adobe specifies at least 72 dpi input for all three modes.

2. **Searchable Image** retains a visible scan with invisible searchable text and can straighten or downsample the image. **Searchable Image (Exact)** keeps the original image and adds text behind it. Choose Exact for pixel fidelity.

![Searchable Image → Image + text layer · Exact → Original pixels · Editable → Text + objects](./assets/ocr-output.svg)

3. **Editable Text & Images** reconstructs text and graphics for editing. Substituted glyphs and line endings can change. Click **Recognize Text**, then test a distinctive word with `⌘F` (Windows `Ctrl+F`).

4. Choose **In multiple files > Add files** for a batch. Set folder and naming in **Output Options**, then recognition settings. Split batches when the primary language or required output mode differs.
