---
name: excel-consolidate-by-label
title: "Consolidate by row and column labels across worksheets"
description: "Match labels across differently ordered ranges and choose between a snapshot and linked detail."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Consolidate, multiple worksheets, category labels, source links, 3-D reference]
sources:
  - title: "Consolidate data in multiple worksheets | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/consolidate-data-in-multiple-worksheets"
  - title: "Combine data from multiple sheets | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/combine-data-from-multiple-sheets"
  - title: "Two-way lookup with INDEX and MATCH - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/two-way-lookup-with-index-and-match"
---

# Consolidate by row and column labels across worksheets

**Consolidate** aligns by position unless you enable label matching. In SrcA and SrcB, A1:C3 includes a blank corner, column headers in row 1 and row labels in column A.

1. On a separate **Summary** sheet, click **A1** with space below and to the right. Choose `Data > Consolidate` and set **Function** to **Sum**. On Windows **Alt+Q** also finds `Consolidate`.
2. In **Reference**, select `SrcA!$A$1:$C$3` including both labels. Click **Add**. Repeat with `SrcB!$A$1:$C$3`. Both ranges should appear in **All references**. Exclude existing totals.

![The same row and column labels can appear in different positions](./assets/sources.svg)

3. Under **Use labels in**, check **Top row** and **Left column**. Excel matches both labels even if their positions differ. A spelling difference creates a separate row or column.
4. Leave **Create links to source data** clear for a snapshot. To update it, run Consolidate again at the same destination. Duplicate labels within the source ranges contribute to the same total.
5. For linked detail, enable **Create links to source data** before clicking **OK** and expand the outline with **+**. When a source range grows, remove its old reference and add the larger range to avoid counting it twice.

![Matched cells are summed once per source range](./assets/summary.svg)

If **Consolidate** is missing on Mac, copy the SrcA labels into Summary. In B2 enter the formula below and fill across and down through C3. Each MATCH looks for an exact label on its own sheet. Both sheets must contain each label.

`=INDEX(SrcA!$B$2:$C$3,MATCH($A2,SrcA!$A$2:$A$3,0),MATCH(B$1,SrcA!$B$1:$C$1,0))+INDEX(SrcB!$B$2:$C$3,MATCH($A2,SrcB!$A$2:$A$3,0),MATCH(B$1,SrcB!$B$1:$C$1,0))`

For identical layouts only, `=SUM(SrcA:SrcB!B2)` totals B2 on every tab from SrcA through SrcB. Keep Summary outside that span.
