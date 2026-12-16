---
name: miro-csv-export
title: "CSV export for stickies, cards and tables"
description: "Export selected text and tags as a flat list or retain rows and columns by exporting a table separately."
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: en
os: [macos, windows]
tags: ["CSV", "Filter stickies", "Flat board text", "Table structure"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Working with objects"
    url: "https://help.miro.com/hc/en-us/articles/360017730953-Working-with-objects"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# CSV export for stickies, cards and tables

Export selected text and tags as a flat list or retain rows and columns by exporting a table separately.

1. In Chrome, Safari, Firefox or the desktop app, press `V` and marquee the area. Choose `Filter` on a mixed selection and retain sticky notes to exclude headings and shapes.

2. Choose selection `… → Export to CSV`. Select a frame instead for the text inside that region. Hold `Shift` to build a discontinuous selection.

3. Read board export fields in order from text to card description or URL, then sticky or card tags. Relative canvas positions, grouping and connector relationships are lost.

![Filter stickies · Flat board text · Table structure](./assets/diagram.svg)

4. For tabular data select the table itself → `… → Export to CSV`. A standalone table export preserves row and column structure. Do not infer board coordinates from row order.

5. For all board text choose `Main menu → Board → Export → Export to spreadsheet (CSV)`. This includes text boxes and shapes as well as notes and cards. Comments are excluded.
