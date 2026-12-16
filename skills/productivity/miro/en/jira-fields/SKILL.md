---
name: miro-jira-fields
title: "Jira field mapping in Tables and Timelines"
description: "Identify which fields write back to Jira and edit custom values from the record panel."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Drop Jira cards", "Linked fields", "Local fields"]
sources:
  - title: "Jira cards in Tables and Timelines FAQ"
    url: "https://help.miro.com/hc/en-us/articles/33772179950482-Jira-cards-in-Tables-and-Timelines-FAQ"
  - title: "Tables"
    url: "https://help.miro.com/hc/en-us/articles/22760922335506-Tables"
---

# Jira field mapping in Tables and Timelines

Identify which fields write back to Jira and edit custom values from the record panel.

1. Drag Jira Cards into a Table or Timeline. Import and editing require eligible Business or Enterprise Accelerate access. Ordinary Jira Card availability alone does not guarantee record editing.

2. Click a cell and look for the Jira logo. Linked system fields include title, description, assignee and status. Miro `End date` maps to Jira `Due Date`.

3. Choose Table `+ → Add Jira fields`, select custom fields → `Save`. Fields without the Jira logo store their values only in Miro.

![Drop Jira cards · Linked fields · Local fields](./assets/diagram.svg)

4. Custom fields support grouping and filtering in the Table. To edit a read-only custom cell, open the record’s side panel and update it there.

5. A field missing from the side panel may be absent from Jira’s edit screen. Check the mapping for `Start date` and `Estimate` when several Jira date or story-point fields have similar names.
