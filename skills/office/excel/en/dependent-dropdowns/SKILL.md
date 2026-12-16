---
name: excel-dependent-dropdowns
title: "Build dependent dropdowns from two spill ranges"
description: "Use FILTER, UNIQUE and SORT to feed Data Validation lists and flag a stale child selection."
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

# Build dependent dropdowns from two spill ranges

On one sheet put category and item pairs in **A2:B100**. Reserve **E2** for category and **F2** for item. Leave H2:I100 empty and outside any Excel table.

1. In **H2** enter `=SORT(UNIQUE(FILTER(A2:A100,A2:A100<>"")))`. Excel spills the sorted categories down. If `#SPILL!` appears, clear the obstructing cells or unmerge them.
2. Select **E2** and open `Data > Data Validation > Settings`. If the Mac button reads **Validate**, use that. Set **Allow** to **List**, **Source** to `=$H$2#` and enable **In-cell dropdown**. Pick a category. The `#` includes the entire spill as it grows or shrinks.

![Duplicate categories collapse to two choices, with H2 as the spill origin](./assets/spill.svg)

3. In **I2** enter `=SORT(UNIQUE(FILTER(B2:B100,(A2:A100=E2)*(B2:B100<>""),"")))`. This keeps only nonblank items for the selected category.
4. Repeat **List** validation on **F2** with source `=$I$2#`. Under **Error Alert**, turn on the alert and select **Stop** to reject invalid typed items.
5. Changing **E2** leaves the previous **F2** value in place. In **G2** enter `=IF(AND(F2<>"",ISNA(XMATCH(F2,I2#))),"Reselect item","")` to flag an item missing from the new list.

![Changing Tea to Coffee rebuilds the item list and flags the previous selection](./assets/dependent.svg)
