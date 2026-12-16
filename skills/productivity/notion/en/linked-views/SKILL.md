---
name: notion-linked-views
title: "Linked database views and source switching"
description: "Views keep their own filters, sorts and groups. Linked pages and property definitions still belong to the source."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Linked view", "Data sources", "Filter", "Sort"]
sources:
  - title: "Data sources"
    url: "https://www.notion.com/help/data-sources-and-linked-databases"
  - title: "Views, filters, sorts & groups"
    url: "https://www.notion.com/help/views-filters-and-sorts"
  - title: "Sharing & permissions settings"
    url: "https://www.notion.com/help/sharing-and-permissions"
---

# Linked database views and source switching

Views keep their own filters, sorts and groups. Linked pages and property definitions still belong to the source.

1. Use `/linked → Linked view of data source` or `/database → Link to existing data source`. Search for the source, then copy an existing view or start a new one.

2. On an existing database open the sliders → `Manage data sources → Link existing data source`. `Add data source` creates a fresh set of pages.

3. To switch datasets without disturbing a working view, use `+` beside the views, choose the other source for the new view and switch tabs.

![Source pages — Shared edits · Table — Filter by date · Board — Group by status](./assets/diagram.svg)

4. Set `Filter` and `Sort` separately on each view. Editing a record, property or source title propagates to the original. Viewers need access there.

5. In `Manage data sources` use `X` beside a linked source to detach it. `Move to Trash` on a native source affects the underlying data.
