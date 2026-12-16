---
name: macos-preview-redaction
title: "Permanent redaction and hidden PDF content"
description: "Remove sensitive page content and check what remains elsewhere in the document."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Redact", "Redaction Selection", "Table of Contents"]
sources:
  - title: "Annotate a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/annotate-a-pdf-prvw11580/mac"
  - title: "Find text in PDFs · Apple Support"
    url: "https://support.apple.com/guide/preview/find-text-in-pdfs-prvw2014/mac"
  - title: "Crop or rotate a PDF · Apple Support"
    url: "https://support.apple.com/guide/preview/crop-or-rotate-a-pdf-prvw11567/mac"
---

# Permanent redaction and hidden PDF content

Remove sensitive page content and check what remains elsewhere in the document.

1. Start with `File > Duplicate`. Choose `Tools > Redact` or **Redaction Selection** in the Markup toolbar (`⇧⌘A`). Read the permanent removal warning.

2. Drag across the text to remove. For vector artwork, drag a rectangle over the whole object with the redaction tool where area selection is available.

3. A black rectangle only covers the text or vector artwork beneath it. Cropping hides margins. Neither operation removes the underlying page objects reliably.

![Rectangle · Overlay  /  Crop · Hidden  /  Redact · Removed](./assets/diagram.svg)

4. Inspect the marked areas while editing and use `⌘Z` to correct a selection. Save (`⌘S`) and close the copy to remove the selected content from the saved page. Apple treats redactions as permanent once closed.

5. Reopen the output. Search with `⌘F`, try copying across the boundary and inspect graphics at high zoom. Search alone cannot test a scanned image.

6. `View > Table of Contents` may still display entries linking to removed text. Check repeated headers, comments and metadata separately before sharing.
