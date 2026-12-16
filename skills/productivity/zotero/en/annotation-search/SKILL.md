---
name: zotero-annotation-search
title: "Search annotation rows across a library in Zotero 8"
description: "Filter attachment children by quotation or comment, batch-tag matches and collect them into a note."
app: zotero
app_name: "Zotero"
app_version: "8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Annotation Text", "Annotation Comment", "Hide Non-Matching Annotations"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero 8 · en-US · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.ftl"
---

# Search annotation rows across a library in Zotero 8

In Zotero 8 expand a parent and then its PDF, EPUB or snapshot in the library list. Annotations appear as rows beneath the attachment. In 7 use the open reader’s annotation sidebar.

1. Open **Edit > Advanced Search** with `⇧⌘F` (`Ctrl+Shift+F`). Set **Match** to **all** and add **Item Type > is > Annotation**. Leave **Show only top-level items** off.

2. Use **Annotation Text** for the marked passage or **Annotation Comment** for your own remarks. Add a **Tag** condition to restrict results. Save the search to revisit it from the library.

![Item Type → Annotation · Annotation Text → Source wording · Annotation Comment → Your remarks](./assets/annotation-search.svg)

3. In the library use **View > Hide Non-Matching Annotations** to suppress unrelated rows. Select matching annotations and drag them onto a tag in the lower-left selector to apply it in bulk.

4. Select annotations across several works to see them grouped by parent in the item pane. Right-click and choose **Create Note from Annotations** to collect the selection in a standalone note.
