---
name: macos-shortcuts-pdf-text-size
title: "PDF text extraction and image compression"
description: "Read the document’s text layer separately from reducing the size of embedded images."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Get Text from PDF", "Extract Text from Image", "Optimize File Size of PDF"]
sources:
  - title: "What’s new in Shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/101583"
  - title: "Transform actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/transform-actions-apd1d9413cfb/7.0/mac/26"
  - title: "Adjust variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/adjust-variables-apda36b9018b/7.0/mac/26"
---

# PDF text extraction and image compression

Read the document’s text layer separately from reducing the size of embedded images.

1. Add **Get Text from PDF** and bind the PDF file itself. Use the plain text result for searching or **Match Text**.

2. For separate page results, place the extraction inside **Repeat with Each** after **Split PDF into Pages**. Select **Repeat Item** as the PDF.

3. An image-only scan may yield no text. Use **Make Image from PDF Page**, then **Extract Text from Image** for recognition.

![Get Text from PDF — Text layer · Extract Text from Image — Scanned page · Optimize File Size of PDF — Embedded images](./assets/diagram.svg)

4. For a smaller document, point **Optimize File Size of PDF** at the original PDF token. It compresses embedded images, so text-heavy documents may shrink very little.

5. Read **File Size** on the original and optimized file tokens. Save the optimized result under a separate name to retain full-resolution artwork.
