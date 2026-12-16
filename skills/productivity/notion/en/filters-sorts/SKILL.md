---
name: notion-filters-sorts
title: "Advanced filter groups and sort precedence"
description: "Filters decide membership. Sort precedence resolves ties among matching rows."
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["Advanced filter", "AND", "OR", "Sort"]
sources:
  - title: "Views, filters, sorts & groups"
    url: "https://www.notion.com/help/views-filters-and-sorts"
---

# Advanced filter groups and sort precedence

Filters decide membership. Sort precedence resolves ties among matching rows.

1. In `View settings → Filter` choose a property, comparison and value. Use `••• → Add to advanced filter` on an existing rule to keep it.

2. From scratch select `Filter → Add advanced filter`. Set the outer group to `AND` and add condition A plus a nested `OR` group containing B and C.

3. `A AND (B OR C)` always requires A. Moving C to a top-level OR lets C bypass A. Nest up to three layers.

![AND — All conditions · A — Date present · B OR C — Either status](./assets/diagram.svg)

4. In `Sort` add properties in priority order. Drag `⋮⋮` to move the primary sort above tie-breakers. Reorder select options to define their sorting sequence.

5. Choose `Save for everyone` to share the filter or sort. Leave it unselected for a personal change.
