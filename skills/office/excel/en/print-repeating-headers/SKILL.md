---
name: excel-print-repeating-headers
title: "Print area, repeating titles and single-page width scaling"
description: "Repeat headers across vertical page breaks while constraining only the printed width."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Print Area, Print Titles, Page Setup, scaling, pagination]
sources:
  - title: "Set or clear a print area on a worksheet | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/set-or-clear-a-print-area-on-a-worksheet"
  - title: "Print part of a sheet in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/print-part-of-a-sheet-in-excel-for-mac"
  - title: "Repeat specific rows or columns on every printed page | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/repeat-specific-rows-or-columns-on-every-printed-page"
  - title: "Print headings or titles on every page in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/print-headings-or-titles-on-every-page-in-excel-for-mac"
  - title: "Scale the sheet size for printing in Excel for Mac | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/scale-the-sheet-size-for-printing-in-excel-for-mac"
  - title: "Scale a worksheet | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/scale-a-worksheet"
---

# Print area, repeating titles and single-page width scaling

Print area controls what prints. Print titles repeat selected rows or columns. Scaling controls how many pages the area occupies. The example uses A1:H240 with two header rows.

1. Select **A1:H240**. On Mac choose `File > Print Area > Set Print Area`. On Windows use `Page Layout > Print Area > Set Print Area`. Use one continuous block. Separate print areas start on separate pages.
2. On Mac choose `Page Layout > Page Setup > Sheet`. On Windows use `Page Layout > Print Titles`. Under **Print titles**, set **Rows to repeat at top** to `$1:$2`. To repeat only the column names after page 1, use `$2:$2` instead.

![The print rectangle includes A through H and repeats the two header rows](./assets/area.svg)

3. In `Page Layout > Orientation` choose **Landscape**. On Mac open `Page Setup > Page > Fit to` and enter **1** page wide by **0** tall. Zero leaves height unrestricted. On Windows set `Page Layout > Scale to Fit` to **Width 1 page**, **Height Automatic**.
4. Press **Cmd+P** (Windows **Ctrl+P**) and advance to page 2. The first data row continues where page 1 ended, below the repeated title rows. **Fit Sheet on One Page** would shrink all 240 rows onto a single page.

![One page wide allows the data to continue vertically under the same headers](./assets/pages.svg)

If the repeat fields are disabled, ungroup the sheet tabs and click a cell to deselect any chart. **Fit to** ignores manual page breaks. For fixed breaks use **Adjust to** with a percentage instead.
