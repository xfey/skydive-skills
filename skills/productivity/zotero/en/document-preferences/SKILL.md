---
name: zotero-document-preferences
title: "Document styles, live updates and field storage"
description: "Change CSL style for one document, defer costly refreshes and distinguish fields, reference marks and bookmarks."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Document Preferences", "Automatically update citations", "Bookmarks"]
sources:
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using the Zotero LibreOffice Plugin"
    url: "https://www.zotero.org/support/libreoffice_writer_plugin_usage"
  - title: "Zotero 8 · en-US · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/integration.ftl"
---

# Document styles, live updates and field storage

Open **Zotero > Document Preferences** in Word or the corresponding Writer toolbar control. Set **Citation Style** and **Language** to reformat citations and the bibliography together.

1. For a note style, choose **Footnotes** or **Endnotes**. The word processor controls note numbering, separators and paragraph styles.

2. For a long manuscript, clear **Automatically update citations** to defer recalculation during insertion. Use **Refresh** to resolve numbering, disambiguation and bibliography changes before output.

![Word → Fields · LibreOffice → ReferenceMarks · Shared workflow → Bookmarks](./assets/document-preferences.svg)

3. Use Word fields by default or Writer’s ReferenceMarks for an ODT document. **Store citation as bookmarks** is for Word–LibreOffice exchange, is more vulnerable to edits and cannot be used in footnotes.

4. For styles using journal abbreviations, **Use MEDLINE journal abbreviations** overrides the library abbreviation. Disable it to use the value saved with the item.
