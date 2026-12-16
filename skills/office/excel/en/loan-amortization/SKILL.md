---
name: excel-loan-amortization
title: "PMT, IPMT and PPMT for fixed-payment amortization"
description: "Align rate and period units, apply cash-flow signs and calculate principal outstanding by period."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PMT, IPMT, PPMT, amortization]
sources:
  - title: "PMT function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/pmt-function"
  - title: "IPMT function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/ipmt-function"
  - title: "PPMT function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/ppmt-function"
  - title: "Excel PMT 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-pmt-function/"
  - title: "Loan Amortization Schedule in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/loan-amortization-schedule.html"
  - title: "Keyboard shortcuts in Excel | Microsoft Support"
    url: "https://support.microsoft.com/en-us/accessibility/excel/keyboard-shortcuts-in-excel"
---

# PMT, IPMT and PPMT for fixed-payment amortization

PMT returns a fixed periodic payment. IPMT and PPMT split it into interest and principal. Use B1 for principal (12000), B2 for nominal annual rate (12%) and B3 for periods (12 months).

1. In B4 use `=-PMT(B2/12,B3,B1)`. The minus sign displays outflows as positive values. The default payment timing is period end. For beginning-of-period payments set the final `type` argument to 1 in all three functions.

2. Fill A7:A18 with periods 1 through 12. In B7 use `=-IPMT($B$2/12,A7,$B$3,$B$1)` for interest. Use **Shift+F3** to check function arguments in **Formula Builder** on Mac or **Insert Function** on Windows.
3. In C7 use `=-PPMT($B$2/12,A7,$B$3,$B$1)` for principal. B7+C7 should equal B4 before display rounding.

![Interest falls as principal payments rise](./assets/loan-amortization.svg)

4. In D7 enter `=$B$1-SUM($C$7:C7)`. Fill B7:D7 through row 18. Only principal payments reduce the balance.

5. With Cmd+1 (Windows Ctrl+1), choose **Number** and two decimal places. `=ROUND(D18,2)` should be zero.
