---
name: excel-stack-branch-tables
title: "VSTACK and HSTACK with column reordering and source labels"
description: "Align array columns with CHOOSECOLS and generate a label for every row before stacking."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [VSTACK, HSTACK, CHOOSECOLS, dynamic arrays]
sources:
  - title: "VSTACK function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/vstack-function"
  - title: "HSTACK function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/hstack-function"
  - title: "Excel VSTACK function | Exceljet"
    url: "https://exceljet.net/functions/vstack-function"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "Dynamic array formulas and spilled array behavior | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# VSTACK and HSTACK with column reordering and source labels

**VSTACK** appends rows by position and **HSTACK** adds columns. In the example, table SrcA has ID then Value and table SrcB has Value then ID. A blank ID marks an unused row.

1. Select each input and press **Cmd+T** (Windows **Ctrl+T**) to create a table. Set names on **Table Design** (**Table** on Mac). Put Source, ID and Value in A1:C1 on a separate sheet.

2. Try `=CHOOSECOLS(SrcB,2,1)` in A2. Confirm the codes come first. VSTACK aligns by position.
3. Replace A2 with `=HSTACK(IF(SrcA[ID]<>"","SrcA",""),SrcA)`. IF produces a source label array of the same height as the table.

![HSTACK adds labels and CHOOSECOLS reorders fields](./assets/stack.svg)

4. For the final A2 formula enter `=LET(e,HSTACK(IF(SrcA[ID]<>"","SrcA",""),SrcA),w,HSTACK(IF(SrcB[ID]<>"","SrcB",""),CHOOSECOLS(SrcB,2,1)),s,VSTACK(e,w),FILTER(s,CHOOSECOLS(s,1)<>"",""))`.

5. Reference the output with `A2#`. HSTACK pads short columns with `#N/A`, and VSTACK pads narrow rows the same way. Only the top-left spill cell is editable.

![VSTACK aligns columns by position](./assets/stack-branch-tables.svg)
