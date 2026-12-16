---
name: excel-dependent-dropdowns
title: "Data Validation lists linked by dynamic spill references"
description: "Use SORT, UNIQUE and FILTER as list sources and flag stale selections with XMATCH."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [dynamic arrays, FILTER, UNIQUE, SORT, Data Validation, dependent dropdown]
sources:
  - title: "Create a drop-down list | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/create-a-drop-down-list"
  - title: "Dynamic array formulas and spilled array behavior | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/dynamic-array-formulas-and-spilled-array-behavior"
  - title: "Dynamic array formulas in Excel | Exceljet"
    url: "https://exceljet.net/articles/dynamic-array-formulas-in-excel"
  - title: "How to Create Dynamic Dependent Drop-Down Lists in Excel | Leila Gharani"
    url: "https://www.xelplus.com/excel-dynamic-dependent-drop-down-lists-exclude-blanks/"
---

# Data Validation lists linked by dynamic spill references

**List** validation accepts a spill reference. A2:B100 holds parent and child values. E2 and F2 are the two selectors. Reserve H2:I100 outside any Excel table for the two formulas.

1. In **H2** enter `=SORT(UNIQUE(FILTER(A2:A100,A2:A100<>"")))`. Excel spills the sorted categories down. If `#SPILL!` appears, clear the obstructing cells or unmerge them.
2. Select **E2** and open `Data > Data Validation > Settings`. If the Mac button reads **Validate**, use that. Set **Allow** to **List**, **Source** to `=$H$2#` and enable **In-cell dropdown**. Pick a category. The `#` includes the entire spill as it grows or shrinks.

![Duplicate categories collapse to two choices, with H2 as the spill origin](./assets/spill.svg)

3. In **I2** enter `=SORT(UNIQUE(FILTER(B2:B100,(A2:A100=E2)*(B2:B100<>""),"")))`. This keeps only nonblank items for the selected category.
4. Repeat **List** validation on **F2** with source `=$I$2#`. Under **Error Alert**, turn on the alert and select **Stop** to reject invalid typed items.
5. Changing **E2** leaves the previous **F2** value in place. In **G2** enter `=IF(AND(F2<>"",ISNA(XMATCH(F2,I2#))),"Reselect item","")` to flag an item missing from the new list.

![The child list updates while a stale selection remains in F2](./assets/dependent.svg)
