---
name: notion-database-automations
title: "Database automation triggers and action scope"
description: "An automation evaluates database events and applies one or more actions to the trigger page or other records."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Page added", "Edit property", "Send notification to"]
sources:
  - title: "Database automations"
    url: "https://www.notion.com/help/database-automations"
  - title: "Database buttons"
    url: "https://www.notion.com/help/database-buttons"
---

# Database automation triggers and action scope

An automation evaluates database events and applies one or more actions to the trigger page or other records.

1. On a paid plan with full access choose `⚡ → New automation → New trigger`. Use `Page added` for creation or pick a property and a change such as `is set to`.

2. Choose `When any triggers occur` for alternatives. With `When all triggers occur`, multiple `is edited` events must occur within about three seconds.

3. Use `New action → Edit property` for the trigger page, `Add page to` for a new record or `Edit pages in` to update filtered targets.

![Page added — Trigger page · Edit property — Current record · Send notification to — Recipient](./assets/diagram.svg)

4. Append `Send notification to` and insert trigger-page properties into the message with `@`. Choose `Create`. A recurring `Every…` trigger runs alone and excludes `Edit property`.

5. Button changes can start an automation. Pages created by another automation or a repeating template cannot start one. Keep dependent steps together.
