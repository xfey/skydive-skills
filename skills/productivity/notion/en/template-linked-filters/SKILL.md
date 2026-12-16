---
name: notion-template-linked-filters
title: "Self-referential filters in database templates"
description: "Bind an embedded view to each newly created parent through a relation filter."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Database template", "Linked view", "Relation", "Self-referential filter"]
sources:
  - title: "Database templates"
    url: "https://www.notion.com/help/database-templates"
  - title: "Data sources"
    url: "https://www.notion.com/help/data-sources-and-linked-databases"
  - title: "Relations & rollups"
    url: "https://www.notion.com/help/relations-and-rollups"
  - title: "Views, filters, sorts & groups"
    url: "https://www.notion.com/help/views-filters-and-sorts"
---

# Self-referential filters in database templates

Bind an embedded view to each newly created parent through a relation filter.

1. In the child database add a `Relation` targeting the parent database. The filter will test this property on child pages.

2. From the parent’s `New` dropdown create and name a template. Inside its body use `/database → Link to existing data source` and select the child source.

3. In that linked view open `Filter`, select the relation and use a containment condition. Search for and select **the template itself** as the page value.

![Template — Relation → template · Page A — Relation → A · Page B — Relation → B](./assets/diagram.svg)

4. Create a parent using the template. The copied view now filters by that new parent. Choosing an existing parent during setup would fix the target across copies.

5. Create a child inside the view with that single positive filter to populate the relation. Adding it directly at the source requires assigning the parent separately.
