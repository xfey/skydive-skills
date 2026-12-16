---
name: notion-database-access
title: "Database page rules and property access"
description: "On Business and Enterprise, page rules grant access to records and property rules control individual columns."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Page-level access", "Property access", "Preview"]
sources:
  - title: "Sharing & permissions settings"
    url: "https://www.notion.com/help/sharing-and-permissions"
  - title: "Manage database property access"
    url: "https://www.notion.com/help/database-property-access"
---

# Database page rules and property access

On Business and Enterprise, page rules grant access to records and property rules control individual columns.

1. With full access open the source database → `Share → Page-level access → Add a new rule`. Select the source first if several are present.

2. Choose a person or creator property, set the access level and select `Create rule`. Matching users gain access to those pages. Broader database access still applies.

3. Users with only row access can open matching pages from notifications or a shared linked view. A rule alone does not grant database-wide creation rights.

![Page-level access — Which rows open · Property access — Which fields show · Preview — Effective rights](./assets/diagram.svg)

4. In the original table open a column header → `Property access`. Choose `Inherit from database`, `Can edit values only` or another default. Configure up to 20 properties.

5. Add individual or group exceptions and use `Preview` for a person. A column rule cannot open an inaccessible row. Hiding a column in a view only changes presentation.
