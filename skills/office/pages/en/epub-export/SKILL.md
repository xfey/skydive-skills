---
name: pages-epub-export
title: "EPUB layouts, cover and navigation metadata"
description: "Choose reflow or fixed pages and set reading order, fonts and book metadata."
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: en
os: [macos]
tags: ["EPUB", "Reflowable", "Fixed layout", "Cover", "Embed fonts"]
sources:
  - title: "Convert to Word, PDF, or another file format in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/export-to-word-pdf-or-another-file-format-tance1161f26/14.4/mac/1.0"
  - title: "Create a table of contents in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/table-of-contents-tan5b8c588d6/mac"
  - title: "Publish a book to Apple Books in Pages on Mac · Apple Support"
    url: "https://support.apple.com/guide/pages/publish-a-book-to-apple-books-tan229f2ef0c/15.3/mac/1.0"
---

# EPUB layouts, cover and navigation metadata

Choose reflow or fixed pages and set reading order, fonts and book metadata.

1. Choose `File > Export To > EPUB`. Enter the publication **Title** and **Author**. For **Cover**, use the first page, choose a separate PDF or image, or omit the cover.

2. For word processing, **Reflowable** lets readers change type size and line wrapping. **Fixed layout** preserves object positions and columns. Page layout documents support only fixed layout.

3. In **Advanced Options**, set **Category** and **Language**. For fixed layout, **View As** offers **Single Page** or **Two Pages** to show a spread.

![Reflowable — Adapts to display · Fixed layout — Preserves positions · Navigation — Heading styles](./assets/diagram.svg)

4. Use `View > Table of Contents > Edit` to include the heading styles and set their levels. Enable **Use table of contents** for generated navigation. Manually typed page numbers become unreliable after reflow.

5. Enable **Embed fonts** to include TrueType and OpenType fonts. Click **Save**, choose a location and **Export**. Open the resulting `.epub` in Books to inspect navigation and the chosen layout.
