---
name: zotero-reference-import
title: "Import reference files, clipboard data and PDF folders"
description: "Bring in structured references, reconstruct folder hierarchies and choose whether to copy or link originals."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Import from Clipboard", "RIS", "BibLaTeX", "CSL JSON"]
sources:
  - title: "Zotero 8.0 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero · How do I import BibTeX or other standardized formats?"
    url: "https://www.zotero.org/support/kb/importing_standardized_formats"
  - title: "Zotero · Importing from Other Reference Managers"
    url: "https://www.zotero.org/support/moving_to_zotero"
  - title: "Zotero 8 · en-US · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.ftl"
---

# Import reference files, clipboard data and PDF folders

Press `⇧⌘I` (`Ctrl+Shift+I`) or choose **File > Import… > A file (BibTeX, RIS, Zotero RDF, etc.)**. Select a structured export such as RIS, BibTeX, BibLaTeX, CSL JSON or Zotero RDF.

1. Keep **Place imported collections and items into new collection** enabled to isolate the batch. For an RDF package keep its associated files beside the RDF in their exported layout.

2. For copied RIS or BibTeX records use **File > Import from Clipboard** with `⌥⇧⌘I` (`Ctrl+Shift+Alt+I`). Formatted bibliography paragraphs lack the field markers expected by these importers.

![RIS / BibTeX → Structured records · PDF directory → Collections · Clipboard → Parsed references](./assets/reference-import.svg)

3. For a directory use **A folder of PDFs or other files**. Select file types and **Recreate folder structure as collections** to reflect the directory tree in the library.

4. Under **File Handling** choose copies for Zotero-managed files or **Link to files in original location** for external paths. Check **Duplicate Items** before importing an overlapping batch again.
