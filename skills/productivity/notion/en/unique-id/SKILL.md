---
name: notion-unique-id
title: "Automatic IDs, prefixes and direct links"
description: "IDs identify pages independently of the current sort order and visible row number."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["ID", "Prefix", "Auto-numbering"]
sources:
  - title: "Unique ID"
    url: "https://www.notion.com/help/unique-id"
  - title: "Database properties"
    url: "https://www.notion.com/help/database-properties"
---

# Automatic IDs, prefixes and direct links

IDs identify pages independently of the current sort order and visible row number.

1. Use the rightmost `+ → ID`. Notion assigns numbers to existing pages and allocates a new one on creation.

2. Numbering begins at 1. Deleting a page leaves a gap. Filtering and sorting preserve each number.

3. Open the ID column → `Edit property → Prefix`. The suggested prefix comes from the teamspace and database names.

![ID — 1 → 2 → 3 · Delete 2 — 1 → 3 · Prefix — TASK-3](./assets/diagram.svg)

4. Changing the prefix changes the displayed identifier while the numeric part remains fixed. Use a separate number property for editable ranks.

5. A prefixed ID such as `TASK-123` opens at `https://notion.so/TASK-123`. The short URL requires a nonempty prefix.
