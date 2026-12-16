---
name: qgis-report-sections
title: "Report Organizer sections and nested field groups"
description: "Combine static layouts with repeated feature layouts and group-level headers and footers."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Static layout", "Field group", "Body layouts", "New Report", "Report Organizer"]
sources:
  - title: "QGIS 3.44 · Reports"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/print_layout/create_reports.html"
---

# Report Organizer sections and nested field groups

A report is a tree of layouts. Position in the tree determines when a section repeats.

1. Choose **Project → New Report** and enter a name. In **Report Organizer** select the root. Enable **Include report header** or **Include report footer** and use **Edit** beside each to design the outer pages.

2. With the root selected use **Add section → Static Layout Section** for a layout that appears once. A static section nested within a repeating parent appears once per parent iteration.

![Report section repetition](./assets/controls.svg)

3. Add a **Field Group Section**. Set **Layer**, **Field** and sort direction. Enable **Include body** and edit its layout for each matching feature. Section headers and footers wrap the matching sequence.

4. For a nested group on another layer, include the parent’s grouping field under the same name in the child layer. Its value filters the children for the current parent.

5. Nest another field group to iterate distinct parent values and then matching children. Use **Report → Export Report as PDF** to assemble sections in tree order.
