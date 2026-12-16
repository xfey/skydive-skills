---
name: zotero-metadata-reports
title: "Metadata reports with notes and custom ordering"
description: "Generate an HTML inventory from a selection or preserve a collection’s column order when printing."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Generate Report from Collection", "HTML", "Notes"]
sources:
  - title: "Zotero · Reports"
    url: "https://www.zotero.org/support/reports"
  - title: "Zotero · Sorting"
    url: "https://www.zotero.org/support/sorting"
  - title: "Zotero 8 · en-US · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/en-US/zotero/zotero.properties"
---

# Metadata reports with notes and custom ordering

Right-click selected records and choose **Generate Report from Items…**. The HTML report includes bibliographic fields, notes and attachment information. It defaults to ascending title order.

1. For a different sequence, open a collection and click a column header such as **Date Added** to sort. Reverse the arrow if needed before generating.

2. Right-click the left-pane collection and choose **Generate Report from Collection…** to use that list order. **Generate Report from Saved Search…** works the same way for dynamic sets.

![Selected rows → Title order · Collection → Current sort · HTML report → Fields + notes](./assets/metadata-reports.svg)

3. Select individual child notes instead of whole parent rows to focus the report on notes. The built-in report has a fixed field layout. Hiding library columns does not remove fields from it.

4. Use **File > Save…** in the report window for an HTML copy or **File > Print…** for paper or the system PDF destination. Regenerate after changing the source order.
