---
name: zotero-full-text-lookup
title: "Find full text and configure an OpenURL resolver"
description: "Retrieve missing files, open a publisher page or query an institutional catalog with the selected record."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Find Full Text", "Library Lookup", "OpenURL", "Locate"]
sources:
  - title: "Zotero · Locate Menu"
    url: "https://www.zotero.org/support/locate"
  - title: "Zotero · File Renaming"
    url: "https://www.zotero.org/support/file_renaming"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Find full text and configure an OpenURL resolver

Right-click one or more bibliographic records without a full-text attachment and choose **Find Full Text**. Zotero attempts to download available files and attach them to the matching parents.

1. Check the DOI and URL in **Info** if no file appears. An identifier can lead to a landing page even when full text requires a subscription.

2. For the publisher page select a record and use the **Locate** arrow’s **View Online** option. **Show File** instead reveals an existing attachment on disk.

![Find Full Text → Attached file · View Online → Publisher page · Library Lookup → OpenURL resolver](./assets/full-text-lookup.svg)

3. For institutional access open **Settings > General > Locate**. Choose a **Resolver** or enter the library’s OpenURL endpoint in **Base URL**. A general catalog homepage cannot process a resolver request.

4. Return to the record and use **Locate > Library Lookup**. The catalog receives bibliographic details and can offer subscribed copies, holdings or request options. The available actions depend on the selected item.
