---
name: acrobat-optimizer-cleanup
title: "Font unembedding, discarded data and cleanup"
description: "Reduce structural overhead while retaining necessary fonts, tags and external link targets."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["PDF Optimizer", "Font Unembedding", "Discard Objects", "Clean Up"]
sources:
  - title: "Reduce PDF file size with advanced options"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/advance-size-reduction.html"
  - title: "Reduce PDF file size by unembedding fonts"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/compress-without-fonts.html"
  - title: "PDF optimizer settings"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
---

# Font unembedding, discarded data and cleanup

Reduce structural overhead while retaining necessary fonts, tags and external link targets.

1. Open `File > Save as Other > Optimized PDF` (Windows start in **Menu**). Under **Fonts**, **Do not unembed any font** protects embedded copies. Clear it to move selected faces to the unembed list. Missing local faces may be substituted.

2. Keep required fonts for PDF/A and PDF/X. In **Discard Objects**, distinguish embedded thumbnails and search indexes from document tags, bookmarks and form actions. Discarding tags destroys logical structure.

![Fonts → Substitution risk · Discard Objects → Tags / forms · Clean Up → External targets?](./assets/optimizer-cleanup.svg)

3. **Discard User Data** can remove metadata, attachments, comments and entire form fields. **Flatten form fields** in Discard Objects preserves their visible values as page content. Deleting fields can erase those values.

4. In **Clean Up**, **Discard unreferenced named destinations** checks only internal links. Preserve targets called from websites or other PDFs. Fast web view reorganizes page delivery for incremental loading. Save the result separately.
