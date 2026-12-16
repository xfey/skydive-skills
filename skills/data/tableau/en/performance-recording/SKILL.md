---
name: tableau-performance-recording
title: "Performance Recording and event diagnosis"
description: "Isolate a slow operation and distinguish database work from layout and rendering time."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Performance Summary", "Timeline", "Query", "Optimizer"]
sources:
  - title: "Tableau · Record and Analyze Workbook Performance"
    url: "https://help.tableau.com/current/pro/desktop/en-us/perf_record_create_desktop.htm"
  - title: "Tableau · Workbook Optimizer"
    url: "https://help.tableau.com/current/pro/desktop/en-us/wbo_overview.htm"
  - title: "Tableau · Tableau Workbook Performance Checklist"
    url: "https://help.tableau.com/current/pro/desktop/en-us/perf_checklist.htm"
---

# Performance Recording and event diagnosis

Performance Recording produces a workbook of timed events. The Workbook Optimizer separately checks workbook metadata.

1. Choose **Help → Settings and Performance → Start Performance Recording**. Perform one interaction such as changing a filter and wait for the view to finish drawing.

2. From the same submenu choose **Stop Performance Recording**. In the new workbook open **Performance Summary** and align long events in **Timeline** with the affected sheet.

![Timeline · Executing Query · Layout](./assets/controls.svg)

3. Select an **Executing Query** event to inspect **Query** text. Long layout events point to view structure. In **Detailed Views** distinguish elapsed time from CPU time.

4. Use **Server → Run Optimizer** for rule-based findings. Compare a second recording of the same interaction under comparable cache conditions after changing one factor.
