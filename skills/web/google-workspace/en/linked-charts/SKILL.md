---
name: gws-linked-charts
title: "Linked Sheets charts and tables"
description: "Embed live-source objects, control manual refresh and keep a static snapshot when needed."
app: google-workspace
app_name: "Google Workspace"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Docs", "Linked objects", "Update all"]
sources:
  - title: "Link a chart, table, or slides to Google Docs or Slides"
    url: "https://support.google.com/docs/answer/7009814?hl=en"
---

# Linked Sheets charts and tables

**Docs → Insert → Chart → From Sheets**

- Select the spreadsheet, then the chart. Leave **Link to spreadsheet** checked and click **Import**. Clear the checkbox for an independent graphic.

- For a table copy cells in Sheets with `⌘C` (`Ctrl+C`), paste in Docs with `⌘V` (`Ctrl+V`) and choose **Link to spreadsheet → Paste**.

- Tables above 400 cells paste unlinked. A 20 × 20 selection fits exactly. Count the header row and split larger ranges or paste unlinked.

![Sheets → Edit source · Update → Pull changes · Docs → New snapshot](./assets/diagram.svg)

- Edit the source in Sheets. In Docs select the object and click **Update**. For multiple changes open **Tools → Linked objects → Update all**.

- No **Update** button can mean the object is already current or was pasted unlinked. Changes made only in Docs do not flow upstream and may be overwritten.

- Document readers can see embedded content even without access to the spreadsheet. Use the object’s link options to **Unlink** when you want a fixed snapshot.
