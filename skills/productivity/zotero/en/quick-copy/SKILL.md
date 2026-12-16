---
name: zotero-quick-copy
title: "Quick Copy shortcuts and site-specific formats"
description: "Copy citations, formatted references or BibTeX and set a separate Markdown format for notes."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Quick Copy", "Item Format", "Note Format", "Site-Specific Settings"]
sources:
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Export"
    url: "https://www.zotero.org/support/preferences/export"
  - title: "Zotero · Creating Bibliographies"
    url: "https://www.zotero.org/support/creating_bibliographies"
  - title: "Zotero 8 · en-US · preferences.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/preferences.dtd"
---

# Quick Copy shortcuts and site-specific formats

In **Settings > Export > Quick Copy**, set the default output in **Item Format**. Choose a CSL style under **Citation Styles** for human-readable references or BibTeX under **Export Formats** for structured records.

1. Select library records and press `⇧⌘C` (`Ctrl+Shift+C`) or drag into a text area. This copies full references with a style or raw data with an exporter.

2. With a CSL style, press `⇧⌘A` (`Ctrl+Shift+A`) or hold `Shift` while dragging for an in-text citation or note. Pasted results are static.

![⇧⌘C / Ctrl+Shift+C → Reference or data · ⇧⌘A / Ctrl+Shift+A → CSL citation · Note drag → Markdown / HTML](./assets/quick-copy.svg)

3. **Note Format** independently controls note rows. Choose Markdown for plain-text workflows or **Rich Text/HTML** for formatted destinations. **Copy as HTML** produces markup for citation output.

4. Under **Site-Specific Settings** click **+**, enter **Domain/Path** and choose **Format**. With the Connector reporting a matching active page, this rule overrides the default.
