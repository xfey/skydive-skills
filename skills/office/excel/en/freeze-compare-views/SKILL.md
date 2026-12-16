---
name: excel-freeze-compare-views
title: "Freeze Panes and saved filter layouts in Custom Views"
description: "Choose the first scrolling cell on either platform and save hidden rows, columns and filters on Windows."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Freeze Panes, Custom Views, filters, hidden columns]
sources:
  - title: "Freeze panes to lock rows and columns | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/freeze-panes-to-lock-rows-and-columns"
  - title: "Freeze panes to lock the first row or column in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/freeze-panes-to-lock-the-first-row-or-column-in-excel-for-mac"
  - title: "Create, apply, or delete a custom view | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/create-apply-or-delete-a-custom-view"
  - title: "Freeze Panes in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/freeze-panes.html"
---

# Freeze Panes and saved filter layouts in Custom Views

Freeze Panes uses the active cell as the first scrolling position. Custom Views stores display and filter settings. Use `View > Normal` before setting the freeze boundary.

1. If panes are already frozen choose `View > Freeze Panes > Unfreeze Panes`. On Mac use **Unfreeze Panes** on **View**.

2. Select **C3**. Choose `View > Freeze Panes > Freeze Panes` on Windows or `View > Freeze Panes` on Mac. Rows above and columns to the left stay visible.
3. For Windows **Custom Views**, use a workbook without any Excel tables, even on other sheets. Select the range starting at row 2 and enable `Data > Filter`.

![C3 is the first scrolling cell](./assets/freeze-compare-views.svg)

4. Choose `View > Custom Views > Add`. Save **Full** with **Hidden rows, columns and filter settings** included. Select **Print settings** only if page setup should also change.

5. Filter a field and hide a column, then add a second view. Select the original view and click **Show** to restore its layout. In shared cloud workbooks use **Sheet View** to keep filters independent.
