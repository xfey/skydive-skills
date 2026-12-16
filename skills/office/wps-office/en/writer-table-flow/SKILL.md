---
name: wps-office-writer-table-flow
title: "Multipage tables and repeating headers"
description: "Set width constraints, header rows and row splitting for flowing tables."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Writer", "Header rows", "Page 2", "Split table"]
sources:
  - title: "WPS Docs Table Tools Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-docs-editing-collaboration/2104742033792552962-wps-docs-table-tools-feature-guide-for-mac"
  - title: "如何设置word的表格标题行重复？"
    url: "https://help.wps.cn/c/docs-cjwt/2114920581983363074"
---

# Multipage tables and repeating headers

Click inside the Writer table and open `Table Tools > AutoFit`. **AutoFit to Window** uses the available text width.

1. **AutoFit to Contents** responds to long entries. Set column widths explicitly if later edits must preserve alignment.

2. Select consecutive rows starting with row 1 and enable `Table Tools > Repeat Header Rows`. The copies follow automatic page breaks.

![Header rows · Page 2 · Split table](./assets/writer-table-flow.svg)

3. Open `Table Properties > Row`. Disable splitting across pages for short records. Allow it when one row can exceed a page.

4. A manually split table has a separate first row. Edit a repeated heading at the start of its source table.
