---
name: zotero-related-items
title: "Bidirectional links between related items"
description: "Link versions, chapters or standalone notes while retaining separate metadata and citation identities."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Related", "Standalone Note", "Libraries and Collections"]
sources:
  - title: "Zotero · Related Items"
    url: "https://www.zotero.org/support/related"
  - title: "Zotero · Notes"
    url: "https://www.zotero.org/support/notes"
  - title: "Zotero 8 · en-US · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.ftl"
---

# Bidirectional links between related items

Select an item, open **Related** in the right pane and click **+**. The picker contains targets from the same library, including items outside the current collection.

1. Hold `⌘` (`Ctrl`) to select nonadjacent rows or `Shift` for a range. Confirm with **OK** to connect each selected item to the starting record.

2. Click a related title to jump to it. Its own **Related** section includes the original record. Linking A to B and B to C creates no direct A–C link.

![A links B → A ↔ B · B links C → B ↔ C · A and C → No inferred link](./assets/related-items.svg)

3. Relate a standalone note to several works to keep it independently filed. For distinct editions, each record keeps its own year, identifier and attachments.

4. Use the remove control beside a related row to break the link in both directions. The two library records and their collection memberships remain.
