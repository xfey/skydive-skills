---
name: notion-version-history
title: "Version history and database restore scope"
description: "Restore an entire snapshot or copy selected content from an earlier revision."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Version history", "Preview", "Restore"]
sources:
  - title: "Delete & restore content"
    url: "https://www.notion.com/help/duplicate-delete-and-restore-content"
---

# Version history and database restore scope

Restore an entire snapshot or copy selected content from an earlier revision.

1. With edit access open `••• → Version history` and choose a timestamp. Standard windows are 7 days on Free, 30 on Plus, 90 on Business and unlimited on Enterprise.

2. Copy individual blocks from the preview into the current page for a partial recovery. Select `Restore` to make the full revision current.

3. To reverse a restore, reopen history and restore the version from just before that operation.

![Version history — Choose timestamp · Preview — Inspect changes · Restore — Make current](./assets/diagram.svg)

4. A database restore brings back pages and properties and may change views. Restore each row page separately for body text. Current column access rules remain in force.

5. For a page containing an inline database, choose whether to include its pages and properties. Recover deleted pages separately from `Trash`.
