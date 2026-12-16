---
name: excel-fill-blank-labels
title: "Go To Special for blank cells and relative fill-down formulas"
description: "Select discontiguous blanks, enter relative references in one pass and replace formulas with values before sorting."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Go To Special, blanks, fill down, Paste Special, data cleanup]
sources:
  - title: "Find and select cells that meet specific conditions in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/find-and-select-cells-that-meet-specific-conditions-in-excel"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "How to fill in missing data part 2 (video) | Exceljet"
    url: "https://exceljet.net/videos/how-to-fill-in-missing-data-part-2"
---

# Go To Special for blank cells and relative fill-down formulas

**Go To Special** selects true blanks within the current selection. Start with a filled label in A2 and gaps at A3:A4 and A6. A5 begins a new group.

1. Clear filters and select the label range **A2:A6** from top to bottom. If labels span merged cells, first choose `Home > Merge & Center ▾ > Unmerge Cells`. Exclude subtotal rows and separator rows from each pass.
2. Press **Ctrl+G** on Mac or Windows, then choose `Special > Blanks > OK`. Only empty cells are selected. A formula returning `""` or a space still occupies its cell.

![Go To Special selects A3, A4 and A6 while leaving the two group names intact](./assets/blanks.svg)

3. Without clicking, type `=` and press **↑** once. With A3 active, the formula reads `=A2`. Press **Cmd+Return** (Windows **Ctrl+Enter**). A4 now refers to A3, while A6 refers to A5.
4. Reselect the continuous range **A2:A6** and copy with **Cmd+C** (Windows **Ctrl+C**). Press **Cmd+Option+V** (Windows **Ctrl+Alt+V**) and choose `Values > OK`. This replaces every formula in the selected column segment with its current value.
5. Use `Data > Sort` on the complete range after pasting. Sorting while relative references are live can change which cell supplies each label.

![The relative formula chain becomes five fixed labels after Paste Special](./assets/values.svg)
