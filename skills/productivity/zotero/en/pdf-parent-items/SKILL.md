---
name: zotero-pdf-parent-items
title: "Retrieve PDF metadata and repair parent items"
description: "Turn standalone attachments into citable records and reverse an incorrect automatic match."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Retrieve Metadata", "Create Parent Item", "PDF"]
sources:
  - title: "Zotero · Retrieve PDF Metadata"
    url: "https://www.zotero.org/support/retrieve_pdf_metadata"
  - title: "Zotero · Adding Items to Zotero"
    url: "https://www.zotero.org/support/adding_items_to_zotero"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Retrieve PDF metadata and repair parent items

Right-click a standalone PDF in the items list and choose **Retrieve Metadata**. Dropping files on empty list space also starts lookup when **Settings > General > Automatically retrieve metadata for PDFs and ebooks** is enabled.

1. Zotero sends text from the first few PDF pages to its lookup service. Image-only scans may supply too little text to identify a work.

2. A match creates a regular parent with the file underneath. If the match is wrong, immediately right-click the new parent and choose **Undo Retrieve Metadata** while available.

![Standalone PDF → Retrieve Metadata · DOI or ISBN → Create Parent Item · Existing record → Drop PDF on row](./assets/pdf-parent-items.svg)

3. For an unmatched file, choose **Create Parent Item…** and enter its DOI or ISBN. **Manual Entry** lets you choose an item type and supply the fields yourself.

4. If the correct parent already exists, drag the standalone file directly onto its row. Cite the parent and expand its disclosure arrow to open the attachment.
