---
name: gws-version-history
title: "Version history and cell edit history"
description: "Trace a single value or inspect a whole spreadsheet revision before copying or restoring it."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Sheets", "Version history", "Show edit history"]
sources:
  - title: "Find what's changed in a file"
    url: "https://support.google.com/docs/answer/190843?hl=en"
---

# Version history and cell edit history

**Sheets → right-click cell → Show edit history**

- Use the arrows to move between recorded edits. Check the editor, timestamp and values for that cell.

- Inserted or deleted rows and columns, formatting changes and results changed by formulas may be absent. Inspect a file version for broader context.

- With edit access open **File → Version history → See version history** or click **Last edit**. Expand grouped timestamps and choose **Show unmodified rows** for context.

![Show edit history → One cell · Make a copy → Separate file · Restore this version → Entire workbook](./assets/diagram.svg)

- Use **More → Name this version** to preserve a checkpoint against merging. Sheets supports up to 15 named versions per spreadsheet.

- Choose **More → Make a copy** beside an older version to inspect it separately or recover a few cells while keeping the original history.

- **Restore this version → Restore** rolls back the entire spreadsheet and clears per-cell edit history for changes preceding the restore.
