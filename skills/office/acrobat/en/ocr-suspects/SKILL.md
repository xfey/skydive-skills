---
name: acrobat-ocr-suspects
title: "Correct recognized text and OCR suspects"
description: "Repair a hidden OCR word by matching the recognition result to its scanned image."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Correct recognized text", "OCR", "Recognized as"]
sources:
  - title: "Fix text issues in scanned PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/fix-scanned-text.html"
  - title: "Recognize text in scanned documents"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
---

# Correct recognized text and OCR suspects

Repair a hidden OCR word by matching the recognition result to its scanned image.

1. After recognition open `All tools > Scan & OCR > Correct recognized text`. Enable **Review recognized text** to expose uncertain words in boxes. An image-only page needs **In this file > Recognize Text** first.

2. Click a boxed word. Compare the scan with **Recognized as**. Look for letter O versus zero, broken ligatures and decimal marks. Change only the mistaken characters in the field.

![Scan → 10.00 · Recognized as → 1O.OO · Accept → 10.00](./assets/ocr-suspects.svg)

3. Choose **Accept** even for a correct suggestion to advance. With a searchable image the original ink can look identical after repair.

4. Choose **Cancel** to close the completed review, then save. Search for the corrected string with `⌘F` (Windows `Ctrl+F`) or copy it as text. Unflagged words can still contain confident recognition errors.
