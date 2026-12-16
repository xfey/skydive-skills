---
name: zotero-full-text-search
title: "Quick Search modes and full-text indexing"
description: "Scope a search to metadata, notes or attachment text and diagnose missing matches in an indexed file."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Quick Search", "Everything", "Attachment Content", "Reindex Item"]
sources:
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero · Search"
    url: "https://www.zotero.org/support/preferences/search"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Quick Search modes and full-text indexing

Select a collection or the library root and press `⇧⌘K` (`Ctrl+Shift+K`) to focus **Quick Search**. The menu at the search icon selects the scope.

1. **Title, Creator, Year** narrows bibliographic matches. **All Fields & Tags** includes notes. **Everything** adds indexed attachment text. Enclose a phrase in double quotes and press `Return` (`Enter`).

2. For full text alone, open **Edit > Advanced Search** and use **Attachment Content**. PDF, EPUB, HTML and plain text can be indexed. An image-only scan needs a text layer.

![Title / Creator / Year → Bibliographic fields · All Fields & Tags → Also notes · Everything → Also indexed text](./assets/full-text-search.svg)

3. Select the attachment and inspect **Indexed**. Try selecting text on the missing page. If it copies correctly, right-click the file and choose **Reindex Item**.

4. Check character and page limits in **Settings > Search** if late pages are missing. Rebuild affected indexes after increasing the limits. Indexing runs in the background.
