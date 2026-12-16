---
name: zotero-reference-export
title: "Export RIS, BibLaTeX, CSL JSON and Zotero RDF"
description: "Match a receiving application’s format and package notes, stored files or annotated PDFs when supported."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Export Collection", "Zotero RDF", "Export Notes", "Export Files"]
sources:
  - title: "Zotero · How do I import BibTeX or other standardized formats?"
    url: "https://www.zotero.org/support/kb/importing_standardized_formats"
  - title: "Zotero · Why does Zotero store PDF annotations in its database instead of in the PDF file?"
    url: "https://www.zotero.org/support/kb/annotations_in_database"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Export RIS, BibLaTeX, CSL JSON and Zotero RDF

Choose **File > Export Library…** for the library, right-click a collection for **Export Collection…**, or select several rows and use **Export Items…**.

1. Use RIS for common reference managers. Choose BibTeX or BibLaTeX to match the receiving TeX toolchain. Check citation keys before replacing an existing bibliography file.

2. CSL JSON carries structured citation data for compatible processors. Select Zotero RDF for a richer Zotero exchange with collections and child content where supported.

![RIS / BibTeX → Reference exchange · CSL JSON → Citation processor · Zotero RDF → Records + files](./assets/reference-export.svg)

3. Enable **Export Notes** and **Export Files** as needed. **Include Annotations** embeds Zotero marks in exported PDFs. Deliver the entire output folder so relative file references resolve.

4. Options vary by translator. Reimport creates new records and may lose links to existing word processor citations. For migration copy the closed data directory with its database and storage.
