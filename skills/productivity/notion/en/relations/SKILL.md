---
name: notion-relations
title: "Relation direction, page limits and display modes"
description: "A relation stores page references. Direction determines where those links can be edited."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Relation", "Two-way relation", "Property visibility"]
sources:
  - title: "Relations & rollups"
    url: "https://www.notion.com/help/relations-and-rollups"
  - title: "Layouts"
    url: "https://www.notion.com/help/layouts"
  - title: "Notion releases · 2022-08-25 · Database relation sections"
    url: "https://www.notion.com/releases/2022-08-25"
---

# Relation direction, page limits and display modes

A relation stores page references. Direction determines where those links can be edited.

1. Add a `Relation` property, select the destination and choose `Add relation`. Between databases the default is one-way.

2. Enable `Show on [name of related database]` and name the reciprocal property for two-way edits. For a self-relation choose `This database` and add a second property only for distinct roles.

3. Limit a field to `1 page` or `No limit`. In a cell search for a page and click it to link. The minus sign removes the link.

![One-way — A → B · Two-way — A ↔ B · Property visibility — Hide when empty](./assets/diagram.svg)

4. In a record use `Property visibility → Hide when empty`. In the picker’s `•••` menu drag extra fields into `Shown in relation` to display related metadata.

5. In `Customize layout` use `+` on the main page for a relation module. In the older relation menu, `Show as → As page section` expands the property row. Minimal display keeps links compact where available.
