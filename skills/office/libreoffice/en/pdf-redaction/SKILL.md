---
name: libreoffice-pdf-redaction
title: "Redaction marks and final PDF output"
description: "Mark text or areas, distinguish previews and finalize pixel-based removal."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice PDF", "Redact", "Auto-Redact", "PDF"]
sources:
  - title: "Redaction"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/redaction.html"
  - title: "Automatic Redaction"
    url: "https://help.libreoffice.org/latest/en-US/text/shared/guide/auto_redact.html"
---

# Redaction marks and final PDF output

Choose `Tools > Redact`. LibreOffice transfers the current document to Draw for marking while leaving the source intact.

1. Use rectangular or freeform redaction tools to cover content. The working marks are translucent so their coverage remains visible.

2. For repeated text use `Tools > Auto-Redact`. Add literal terms, regular expressions or built-in patterns as targets and inspect the resulting marks.

![Mark · Review · Final PDF](./assets/pdf-redaction.svg)

3. Preview PDF and editable drawing copies still contain sensitive material. Ordinary filled rectangles also leave underlying objects intact.

4. Choose **Export Redacted PDF (Black)** or **(White)** from the redaction toolbar. This final export rasterizes pages with opaque masks.
