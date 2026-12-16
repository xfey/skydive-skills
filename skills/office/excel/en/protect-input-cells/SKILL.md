---
name: excel-protect-input-cells
title: "Protect Sheet with unlocked input ranges and hidden formulas"
description: "Set cell protection flags, restrict selection and control which ranges remain editable."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Protect Sheet, Locked, Hidden, input cells]
sources:
  - title: "Protect a worksheet | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/protect-a-worksheet"
  - title: "Excel 锁定单元格 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-lock-cell/"
  - title: "Protect a Sheet in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/protect-sheet.html"
---

# Protect Sheet with unlocked input ranges and hidden formulas

**Locked** and **Hidden** take effect only after sheet protection is enabled. The example uses A for IDs, B for constants, C for editable inputs and D for formulas. All cells start locked.

1. Enter `=B2*C2` in D2 and fill through D100. Select C2:C100 and press Cmd+1 (Windows Ctrl+1).

2. On **Protection** clear **Locked**. Use a pale fill on the unlocked cells to show where entries belong.
3. Reopen **Format Cells > Protection** for D2:D100. Leave **Locked** checked and enable **Hidden** to conceal formulas in the formula bar.

![Only the unlocked input range remains editable](./assets/protect-input-cells.svg)

4. Choose `Review > Protect Sheet`. Allow **Select unlocked cells** and clear **Select locked cells**. Set a password only if needed and confirm.

5. Tab now advances through the unlocked range. Use `Review > Unprotect Sheet` to change formulas. Sheet protection limits editing and does not encrypt the file.
