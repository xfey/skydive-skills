---
name: acrobat-sanitize
title: "Sanitize documents and remove hidden information"
description: "Remove hidden layers, metadata, attachments and remnants of cropped or deleted content."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Sanitize document", "Hidden Information", "Metadata"]
sources:
  - title: "Sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/sanitize.html"
  - title: "Types of redactable data"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redactable-data.html"
  - title: "Redact sensitive content in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redact.html"
---

# Sanitize documents and remove hidden information

Remove hidden layers, metadata, attachments and remnants of cropped or deleted content.

1. Open `All tools > Redact a PDF > Sanitize document`. For visible confidential content, use **Redact text and images > Apply** first. The Apply dialog also offers a sanitization switch for the same save operation.

2. Choose **Remove all** to strip detected hidden data in one pass. This can remove useful comments and attachments. Save under a separate name to retain a working version.

![Visible content → Redact + Apply · Hidden information → Select categories · Sanitized PDF → Save a copy](./assets/sanitize.svg)

3. Use **Selectively remove** for the **Hidden Information** panel, the selective workflow called **Remove Hidden Information** in classic Acrobat. Expand results for metadata, hidden text, layers and deleted or cropped content.

4. Check categories, select **Remove**, confirm and save. Reopen the saved PDF and scan it again. Inspect retained attachments separately, as each can contain its own metadata or previous revisions.
