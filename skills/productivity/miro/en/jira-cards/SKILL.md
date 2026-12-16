---
name: miro-jira-cards
title: "Jira Cards, JQL search and bulk conversion"
description: "Import existing issues, create new ones from notes and update the Jira workflow in a browser."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["JQL", "Find issues", "Convert notes", "Two-way sync"]
sources:
  - title: "Jira Cards"
    url: "https://help.miro.com/hc/en-us/articles/360017572434-Jira-Cards"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# Jira Cards, JQL search and bulk conversion

Import existing issues, create new ones from notes and update the Jira workflow in a browser.

1. Open `Tools, Media and Integrations → Jira Cards → Authorize` and connect the account. Paste an issue URL for one card or choose several accessible issues in the picker → `Add`.

2. Toggle `Advanced search` in the search bar for JQL. For example, `assignee = currentUser() AND resolution = Unresolved` narrows the picker to your unresolved issues.

3. To create issues, select up to 50 stickies or cards → `Convert to → Jira`. Set defaults and click `Convert`. Miro card tags and start dates are lost and assignees need reassignment.

![Find issues · Convert notes · Two-way sync](./assets/diagram.svg)

4. Use a browser for Jira Card editing. Click `Open in side panel` or `Open in center panel`, change fields and click `Update`. For transitions use `Workflow` → status and comment → `Update`.

5. The desktop app does not support direct Jira Card edits. `Source` opens Jira in a browser. Saved Jira changes sync back to Miro. `Configure cards` controls which fields appear on the card.
