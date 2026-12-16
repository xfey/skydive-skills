---
name: macos-preview-scanner
title: "Flatbed scans, duplex feeding and PDF insertion"
description: "Control scanner modes and place a scan directly after a selected PDF page."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Import from Scanner", "Document Feeder", "Duplex", "Page from Scanner"]
sources:
  - title: "Scan a document or image · Apple Support"
    url: "https://support.apple.com/guide/preview/scan-a-document-or-image-prvw28034/11.0/mac/15.0"
  - title: "Add, delete, or move PDF pages · Apple Support"
    url: "https://support.apple.com/guide/preview/add-delete-or-move-pdf-pages-prvw11793/mac"
---

# Flatbed scans, duplex feeding and PDF insertion

Control scanner modes and place a scan directly after a selected PDF page.

1. `File > Import from Scanner` → choose the scanner → **Show Details**. Missing devices must first be added in **Printers & Scanners** settings.

2. Under **Scan Mode** choose **Flatbed** to scan several items separately. Leave space between them and adjust the detected borders in the overview.

3. Choose **Document Feeder** for a stack sharing the same settings. Enable **Duplex** under **Orientation** on supported scanners for both sides.

![Flatbed · Separate  /  Feeder · Duplex  /  Insert · After page 1](./assets/diagram.svg)

4. Under **Kind**, **Text** gives high-contrast black and white, **Black & White** retains grayscale, and **Color** captures color. Text mode alone does not add searchable characters.

5. Use `Image Correction > Manual` for exposure or color. Choose **Scan To** when offered and click **Scan**. Available options vary with the scanner.

6. For an existing PDF, first select the preceding thumbnail. Use `Edit > Insert > Page from Scanner` to insert the scan directly after that page.
