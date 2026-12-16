---
name: notion-status-and-color
title: "Status groups and conditional colors"
description: "Status labels belong to three fixed groups. Conditional colors add a separate display rule per view."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Status", "Conditional color", "Page background"]
sources:
  - title: "Database properties"
    url: "https://www.notion.com/help/database-properties"
  - title: "Board view"
    url: "https://www.notion.com/help/boards"
---

# Status groups and conditional colors

Status labels belong to three fixed groups. Conditional colors add a separate display rule per view.

1. Choose `Edit properties → New property → Status`. The three groups are To-do, In progress and Complete.

2. Open the property to add or rename individual labels within each group. A row holds one label. A board grouped by this property updates when labels change.

3. Under `View settings → Conditional color → New color setting` choose the status property and specify a matching value.

![To-do — Pending · In progress — Active · Complete — Finished](./assets/diagram.svg)

4. Choose `Page background` color. In a table, `Apply to` targets either the matching cell or the entire row.

5. Use `Add another` for another condition. Duplicating a view copies its rules. Existing sibling views retain their own settings.
