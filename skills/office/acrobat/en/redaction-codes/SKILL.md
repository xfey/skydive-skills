---
name: acrobat-redaction-codes
title: "Redaction properties, overlay text and code sets"
description: "Configure final fill separately from pending marks and assign consistent removal reasons."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Redaction code", "Overlay text", "Set Properties"]
sources:
  - title: "Change redaction appearance in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redaction-appearance.html"
  - title: "Text redaction properties in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/text-redaction-properties.html"
  - title: "Create redaction codes and code sets in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/create-codes.html"
---

# Redaction properties, overlay text and code sets

Configure final fill separately from pending marks and assign consistent removal reasons.

1. Open `All tools > Redact a PDF > Set Properties`. **Customize redaction mark appearance** controls pending outline, fill and opacity. **Redacted area fill color** determines the appearance after application.

2. Enable **Use overlay text > Custom text** to print a reason. Choose a contrasting font color and **Auto-Size text to fit redaction region** for small boxes. **Repeat Overlay Text** tiles the wording over large areas.

![Pending mark → Outline + tint · Applied area → Solid fill · Overlay → Code A1](./assets/redaction-codes.svg)

3. For reusable reasons select **Redaction code > Edit Codes > Add Set**. Name the set and add entries. Right-click a pending mark and choose entries from its code set. Checks identify assigned codes.

4. Inspect a mark at its final size. **No Color** leaves a transparent area after removal. Neither the overlay nor a colored annotation removes content by itself. Use **Apply > Continue** and save the redacted PDF.
