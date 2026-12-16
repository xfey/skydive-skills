---
name: zotero-saved-searches
title: "Saved searches and nested Boolean conditions"
description: "Combine all and any across saved searches and control matches that span parent items and attachments."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Advanced Search", "Match", "Saved Search", "Collection"]
sources:
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero 8 · en-US · searchbox.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/searchbox.dtd"
---

# Saved searches and nested Boolean conditions

Open **Edit > Advanced Search** with `⇧⌘F` (`Ctrl+Shift+F`). Choose a library, set field, comparison and value, then add rows with **+**.

1. Set **Match** to **all** for AND or **any** for OR. **Search subcollections** expands a collection test. **Show only top-level items** excludes child rows.

2. Enable **Include parent and child items of matching items** to connect a parent’s metadata with its children. With **all**, a parent title and a child’s attachment content can satisfy separate rows.

![S1 · any → A OR B · S2 · any → C OR D · S3 · all → S1 AND S2](./assets/saved-searches.svg)

3. Run **Search**, then **Save Search** and name it. Results update as records change. Right-click the saved entry and use **Edit Saved Search** to revise the conditions.

4. For `(A OR B) AND (C OR D)`, save each pair with **any**. In a third search use **all** with two **Collection > is** rows pointing to those saved searches.
