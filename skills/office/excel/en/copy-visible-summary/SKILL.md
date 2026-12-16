---
name: excel-copy-visible-summary
title: "Visible cells only and Paste Values for filtered or collapsed ranges"
description: "Exclude hidden rows and columns and paste a contiguous snapshot without formulas."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Visible cells only, Go To Special, Paste Values, outline]
sources:
  - title: "Copy visible cells only | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/copy-visible-cells-only"
  - title: "Paste options | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/paste-options"
  - title: "Group or ungroup data in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/group-or-ungroup-data-in-a-pivottable"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# Visible cells only and Paste Values for filtered or collapsed ranges

**Visible cells only** selects the visible areas inside a rectangle. Copy to an unfiltered destination with no hidden rows or columns to keep the result contiguous.

1. Click the outline level that shows only the required subtotals. Right-click the unwanted column heading and choose **Hide**.

2. Select the rectangular report including headings but excluding any unwanted grand total. Press Control+G on Mac or Ctrl+G on Windows and click **Special**.
3. Choose **Visible cells only > OK**. Direct shortcuts are `Shift+Cmd+*` on Mac and **Alt+;** on Windows. Leave the separate areas selected.

![Visible rows 1, 5 and 9 become consecutive rows](./assets/copy-visible-summary.svg)

4. Copy with Cmd+C (Windows Ctrl+C). Click only the top-left destination cell and choose `Home > Paste ▾ > Values` to freeze subtotal results.

5. Visible rows and columns close up. Apply the desired number format on the destination. Unhide the unwanted column in the source after copying.
