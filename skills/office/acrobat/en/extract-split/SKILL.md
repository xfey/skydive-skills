---
name: acrobat-extract-split
title: "Extract selected pages and split PDFs"
description: "Choose between a selection, a file per page and automatic boundaries across a document."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Extract pages", "Split", "Top level bookmarks"]
sources:
  - title: "Extract pages from PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/extract-pages.html"
  - title: "Split PDFs"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/split-pdfs.html"
---

# Extract selected pages and split PDFs

Choose between a selection, a file per page and automatic boundaries across a document.

1. Open `All tools > Organize pages`. Select thumbnails with `⌘` (Windows `Ctrl`) or enter a range in **Pages selected**. Choose **Extract pages**. Fields, comments and links travel with the pages. Check links targeting pages outside the selection.

2. With both boxes clear, **Extract** copies the selection to one PDF. **Extract pages as separate files** writes one per page. **Delete pages after extracting** independently removes those pages from the open original.

![Extract 2–4 → 2 · 3 · 4 · Separate files → 2.pdf · 3.pdf · 4.pdf · Split every 2 → 1–2 / 3–4 / 5](./assets/extract-split.svg)

3. For the whole file choose **Split > Split by**. **Number of pages** sets a maximum per part, **File Size** targets a limit in MB. Splitting cannot subdivide a single oversized page.

4. **Top level bookmarks** starts parts at first-level destinations. Nested entries add no cuts. Set folder and naming in **Output options**, then use **Split** or **Split multiple files**.
