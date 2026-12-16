---
name: excel-shared-sheet-views
title: "Sheet View and Show Changes in shared workbooks"
description: "Save independent sorts and filters and inspect shared cell edits by range."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Sheet View, Show Changes, co-authoring, OneDrive]
sources:
  - title: "Create and manage Sheet Views in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-and-manage-sheet-views-in-excel"
  - title: "Show changes made in a workbook | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/show-changes-that-were-made-in-a-workbook"
  - title: "Collaborate on Excel workbooks at the same time with co-authoring | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/collaborate-on-excel-workbooks-at-the-same-time-with-co-authoring"
---

# Sheet View and Show Changes in shared workbooks

**Sheet View** separates sort and filter settings in co-authored workbooks stored in OneDrive or SharePoint. Changes to cell contents remain visible across views.

1. Select `View > Sheet View > New`. **Temporary View** appears in the list and an eye icon marks the active sheet tab.

2. Apply filters and sorting from the column headers. Only the active view changes. Other collaborators retain their own filter and sort settings.
3. Select **Temporary View** in the view box, type **Subset** and press Return. Named views are visible to other collaborators.

![The same cell update appears in both views](./assets/shared-sheet-views.svg)

4. Choose `View > Sheet View > Exit` to return to the default arrangement. Edits to values remain shared even if made inside a view.

5. Select a cell range, right-click and choose **Show Changes**. Expand bulk edits to compare prior and current values. Use `Review > Show Changes` for the whole workbook.
