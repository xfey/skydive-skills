---
name: zotero-epub-snapshots
title: "EPUB annotations and snapshot Reading Mode"
description: "Read reflowable books, import external ebook marks and simplify a saved web page in Zotero 8."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["EPUB", "Import Ebook Annotations", "Reading Mode", "Snapshot"]
sources:
  - title: "Zotero 7 · Release overview"
    url: "https://www.zotero.org/blog/zotero-7/"
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero 8 · en-US · reader.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/reader.ftl"
---

# EPUB annotations and snapshot Reading Mode

Expand a library record and double-click the EPUB or snapshot attachment. With a snapshot, opening the parent URL instead takes you to the live site and bypasses the saved page.

1. Use **Appearance** in a reflowable EPUB to change line height or page width. In both EPUBs and snapshots select text to highlight or underline. Ink and on-page text boxes are PDF tools.

2. With the EPUB active, choose **File > Import Ebook Annotations…** for Calibre or KOReader marks. The dialog reports the detected source and annotation count.

![EPUB → Reflowable text · Calibre / KOReader → Imported marks · Snapshot → Reading Mode](./assets/epub-snapshots.svg)

3. If KOReader marks are missing, use **Select Other File…** and choose the matching `metadata.epub.lua`. Reimporting updates annotations previously imported from that ebook.

4. On a supported snapshot in 8, enable **Reading Mode** in the reader to remove navigation and page clutter. Adjust spacing in **Appearance**. Switch back to see the saved layout or inspect omitted content.
