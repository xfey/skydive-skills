---
name: acrobat-mark-redactions
title: "Mark redactions by region, word or pattern"
description: "Separate editable marks from permanent removal and recognize the limits of pattern searches."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Redact a PDF", "Find text and redact", "Patterns", "Apply"]
sources:
  - title: "Redact sensitive content in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redact.html"
  - title: "Search and redact text in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redact-text.html"
  - title: "Redact images in PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redact-images.html"
---

# Mark redactions by region, word or pattern

Separate editable marks from permanent removal and recognize the limits of pattern searches.

1. Choose `All tools > Redact a PDF > Redact text and images`. Drag across selectable text, draw around a region or double-click a whole image. In the classic **Redact** tool this stage is **Mark for Redaction**. Delete incorrect marks before applying.

2. Use **Find text and redact** for searchable content. Choose a single phrase, multiple terms or **Patterns** for predefined formats. This picker has no general regex input. A regular expression entered as a phrase is treated as search text.

![Search results → 4 matches · Mark checked → 3 selected · Apply → 3 removed](./assets/mark-redactions.svg)

3. Select the current PDF or a folder, then **Search & Remove Text**. Check occurrences, set complete or partial words under **Redaction Mark Options** and click **Mark Checked Results for Redaction**. Search can miss unrecognized image text.

4. Return to the tool and select **Apply**. Enable sanitization for hidden data, click **Continue** and save a new file. Pending marks leave the underlying content recoverable. Search the saved copy and inspect image regions separately.
