---
name: zotero-duplicate-merge
title: "Duplicate sets, master records and field choices"
description: "Adjust a candidate set and keep the best version of each conflicting field without breaking citations."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Duplicate Items", "Merge Items", "DOI", "ISBN"]
sources:
  - title: "Zotero · Duplicate Detection"
    url: "https://www.zotero.org/support/duplicate_detection"
  - title: "Zotero 8 · en-US · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.ftl"
---

# Duplicate sets, master records and field choices

Open **Duplicate Items** under the library, or right-click its root and select **Show Duplicates**. Detection compares metadata such as title, DOI and ISBN within one library.

1. Click one result to select its candidate set. Use `⌘`-click (`Ctrl`-click) to exclude a false match or `⌥`-click (`Alt`-click) to isolate one row. Keep different editions separate.

2. Choose the master item at the top of the right pane. Its values become the starting point. Use the selector beside each differing field to substitute another version.

![Record A → Base fields · Record B → Correct DOI · Merged record → Tags A ∪ B](./assets/duplicate-merge.svg)

3. Review the selected count, then click **Merge 2 items** for a pair. The merged entry retains collection memberships and tags. Word processor integrations recognize the merge.

4. For missed matches, select two or more regular top-level records of the same item type in the library, right-click and choose **Merge Items…**.
