---
name: zotero-identifier-lookup
title: "Add items by identifier in batches"
description: "Resolve DOI, ISBN, PMID and arXiv IDs into records and attach existing PDFs without duplicating entries."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Add Item(s) by Identifier", "DOI", "ISBN", "PMID", "arXiv"]
sources:
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero 8 · en-US · zotero.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.dtd"
---

# Add items by identifier in batches

Select the destination collection and click the wand **Add Item(s) by Identifier** above the item list. The menu equivalent is **File > Add by Identifier…**.

1. Paste a DOI, ISBN, PubMed ID (PMID), arXiv ID or ADS Bibcode. Press `Return` (`Enter`) to look up the publication.

2. Separate multiple identifiers with spaces, commas or line breaks. One per line makes a failed lookup easier to isolate. Use **Search** in the expanded box.

![DOI → Crossref / registry · ISBN → Library catalog · PMID → PubMed](./assets/identifier-lookup.svg)

3. A successful lookup creates a bibliographic item. Check the edition for ISBNs and the version for preprints. PDF access depends on availability.

4. For a PDF already in the library, right-click it and use **Create Parent Item…** with a single identifier. If the record exists, drag the PDF onto it.
