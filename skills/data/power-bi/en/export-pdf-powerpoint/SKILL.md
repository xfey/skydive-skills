---
name: power-bi-export-pdf-powerpoint
title: "PDF pages and static PowerPoint export"
description: "Choose the Desktop or service export path and control the captured report state."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Export", "PDF", "PowerPoint", "Current values"]
sources:
  - title: "Export Power BI reports to PDF | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/collaborate-share/end-user-pdf"
  - title: "Export a report to PowerPoint | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/collaborate-share/end-user-powerpoint"
  - title: "Publish semantic models and reports from Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-upload-desktop-files"
---

# PDF pages and static PowerPoint export

Each exported page captures a fixed view. Slicers in the output are part of the image or page.

1. In Desktop open the report → **File → Export → Export to PDF**. Visible report pages become separate PDF pages. Hidden and tooltip pages are excluded.

2. For a static deck publish the report and open it in the **Power BI service**. Choose **Export → PowerPoint → Export as image**.

![Capture paths](./assets/controls.svg)

3. **Current values** includes current slicer and filter changes. **Default values** uses the saved author state. Scrolled visuals export their top portion.

4. Choose **Exclude hidden report tabs** to omit supporting pages or **Only export current page** for one report page.

5. Each included report page becomes one slide image. Open the report through its link for drillthrough or refreshed data.
