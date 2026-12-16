---
name: excel-irregular-cash-flows
title: "XIRR and XNPV for irregular cash-flow dates"
description: "Pair amounts with dates, set a discount rate and check the XIRR result against a zero net present value."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [XIRR, XNPV, cash flow, annual return]
sources:
  - title: "XIRR function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/xirr-function"
  - title: "XNPV function | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/functions/xnpv-function"
  - title: "Excel XIRR 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-xirr-function/"
---

# XIRR and XNPV for irregular cash-flow dates

XIRR solves for the annual rate at which XNPV is zero. Both use actual date differences on a 365-day basis. Pair dates in A2:A4 with signed cash flows in B2:B4, for example −1000, 400 and 700.

1. Use `Data > Sort` on the entire range by date ascending. The first date anchors all discount periods.

2. In D2 enter `=XIRR(B2:B4,A2:A4)`. Choose `Home > Percent Style` and increase decimal places twice.
3. In D3 enter 8%. In D4 calculate `=XNPV(D3,B2:B4,A2:A4)` including the initial outlay once.

![Discounting uses elapsed days over 365](./assets/irregular-cash-flows.svg)

4. Cross-check with `=ROUND(XNPV(D2,B2:B4,A2:A4),2)`. Using the calculated return as the rate gives zero.

5. For `#NUM!` check for opposite signs and dates before the first entry. With repeated sign changes, different XIRR guesses can yield different roots.
