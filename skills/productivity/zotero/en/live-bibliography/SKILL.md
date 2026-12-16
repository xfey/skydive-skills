---
name: zotero-live-bibliography
title: "Live bibliographies and unlinked submission copies"
description: "Include uncited works, refresh library changes and freeze only the copy intended for delivery."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Add/Edit Bibliography", "Refresh", "Unlink Citations"]
sources:
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero 8 · en-US · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/integration.ftl"
---

# Live bibliographies and unlinked submission copies

Place the caret at the bibliography position. Use **Zotero > Add/Edit Bibliography** in Word or Google Docs, or the matching LibreOffice button. Zotero builds the list from document citations.

1. Invoke the command again to open **Edit Bibliography**. Add an uncited work from the library or remove an entry from the list while keeping its in-text citation.

2. Correct metadata in the library, then use **Refresh**. Direct edits to the generated list can be overwritten. A manual override in the editor can block automatic updates to that entry.

![Live citations → Live bibliography · Refresh + copy → Two documents · Unlink copy → Static text](./assets/live-bibliography.svg)

3. After the final refresh, save a separate document copy. Keep the linked master for revisions. In Google Docs use **File > Make a copy…** before downloading.

4. In the copy only, choose **Zotero > Unlink Citations** and confirm. This irreversibly converts live citations and the bibliography to ordinary text. Make final typographic edits in that copy.
