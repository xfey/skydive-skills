---
name: github-web-project-fields
title: "Single select, date and number fields"
description: "Define choices, schedule dates and calculate totals from numeric values."
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Projects v2", "Single select", "Number", "Date"]
sources:
  - title: "GitHub Docs · About text and number fields"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-text-and-number-fields"
  - title: "GitHub Docs · About date fields"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-date-fields"
  - title: "GitHub Docs · About single select fields"
    url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-single-select-fields"
---

# Single select, date and number fields

1. In a project table click **+** at the far right of the headers → **New field**. Name the field and choose its type.

2. **Single select** stores one option per item. Enter choices under **Options**, then click **Save**. Use this field to define board columns.

3. In **… → Settings** select the field. Edit an option with the pencil to give it a color and description or choose a default option.

![Single select → Priority · P1 · Date → Due · 2026-12-18 · Number → Estimate · 5](./assets/project-fields.svg)

4. Choose **Date** for a specific day. Click a cell to use the calendar. Two date fields can supply the ends of a roadmap bar.

5. Use **Number** for estimates. Enter `5` in the cell and put units in the field name so numeric sorting and chart sums work.

6. A hidden column still holds its values. Use the header **+** to show the existing field in another table instead of creating a duplicate.
