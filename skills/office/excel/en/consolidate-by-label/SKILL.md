---
name: excel-consolidate-by-label
title: "Consolidate out-of-order budgets by row and column labels"
description: "Match departments and months across sheets with Consolidate and choose how the summary updates."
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

# Consolidate out-of-order budgets by row and column labels

Two sheets, **East** and **West**, each use **A1:C3**. A1 is blank, row 1 contains months and column A contains departments. The second sheet reverses both orders.

1. On a separate **Summary** sheet, click **A1** with space below and to the right. Choose `Data > Consolidate` and set **Function** to **Sum**. On Windows **Alt+Q** also finds `Consolidate`.
2. In **Reference**, select `East!$A$1:$C$3` including both labels. Click **Add**. Repeat with `West!$A$1:$C$3`. Both ranges should appear in **All references**. Exclude existing totals.

![East and West put the January freight amount in opposite corners](./assets/sources.svg)

3. Under **Use labels in**, check **Top row** and **Left column**. Excel matches both labels even if their positions differ. A spelling difference creates a separate row or column.
4. For a snapshot, leave **Create links to source data** clear and click **OK**. January freight combines **40 + 15 = 55**. To update the snapshot, run Consolidate again at the original destination.
5. For linked detail, enable **Create links to source data** before clicking **OK** and expand the outline with **+**. When a source range grows, remove its old reference and add the larger range to avoid counting it twice.

![Matching both headers yields January freight of 55 and February freight of 80](./assets/summary.svg)

If **Consolidate** is missing on Mac, copy the East labels into Summary. In B2 enter the formula below and fill across and down through C3. Each MATCH looks for an exact label on its own sheet. Both sheets must contain each label.

`=INDEX(East!$B$2:$C$3,MATCH($A2,East!$A$2:$A$3,0),MATCH(B$1,East!$B$1:$C$1,0))+INDEX(West!$B$2:$C$3,MATCH($A2,West!$A$2:$A$3,0),MATCH(B$1,West!$B$1:$C$1,0))`

For identical layouts only, `=SUM(East:West!B2)` totals B2 on every tab from East through West. Keep Summary outside that span.
