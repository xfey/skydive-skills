---
name: powerpoint-excel-chart-links
title: "Excel chart paste modes, refresh and broken links"
description: "Choose who owns the chart data independently of which theme formats it."
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: en
os: [macos, windows]
tags: [Excel, Link Data, Embed Workbook, Refresh Data, Edit Links]
sources:
  - title: "Copy from Excel to another Office program | Microsoft Support"
    url: "https://support.microsoft.com/en-us/word/copy-from-excel-to-another-office-program"
  - title: "Insert and update Excel data in PowerPoint | Microsoft Support"
    url: "https://support.microsoft.com/en-us/powerpoint/insert-and-update-excel-data-in-powerpoint"
---

# Excel chart paste modes, refresh and broken links

Save the source workbook. Select the chart border in Excel, copy with ⌘C (Windows Ctrl+C), then open `Home > Paste` in PowerPoint. Hover over icons to read the paste mode.

1. **Use Destination Theme** adopts presentation styling. **Keep Source Formatting** retains Excel styling. Each can appear with **Embed Workbook** or **Link Data**.

2. An embedded chart travels with a workbook copy. Use `Chart Design > Edit Data` to change that copy. **Picture** freezes the current rendering and has no data editor.

![Link Data (Refresh) · Embed Workbook (Local copy) · Picture (Snapshot)](./assets/excel-chart-links.svg)

3. For a linked chart, save changes in Excel and choose `Chart Design > Refresh Data` or right-click > **Update Link** for a linked object. Moving the workbook can break the path.

4. Windows exposes `File > Info > Edit Links to Files > Change Source` for external links. Mac paste choices vary by source and build. If **Link Data** is absent, use an embedded copy and update it explicitly.
