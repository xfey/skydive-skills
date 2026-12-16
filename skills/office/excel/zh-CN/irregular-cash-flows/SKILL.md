---
name: excel-irregular-cash-flows
title: "XIRR 与 XNPV：不定期现金流的年化收益与折现"
description: "按日期匹配现金流，指定折现率，并用净现值为零的条件复核内部收益率。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [XIRR, XNPV, 不定期现金流, 年化收益率]
sources:
  - title: "XIRR 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/xirr-function"
  - title: "XNPV 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/xnpv-function"
  - title: "Excel XIRR 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-xirr-function/"
---

# XIRR 与 XNPV：不定期现金流的年化收益与折现

XIRR 求使 XNPV 为零的年化利率。两个函数都按实际间隔天数和一年 365 天折算。A2:A4 为日期，B2:B4 为对应的带符号现金流，如 −1000、400、700。

1. 选中整个区域，点 `数据 > 排序`，按日期升序。折现期从首日算起。

2. D2 输入 `=XIRR(B2:B4,A2:A4)`，选 `开始 > 百分比样式`，点两次 **增加小数位数**。
3. D3 填 8%。D4 输入 `=XNPV(D3,B2:B4,A2:A4)`，期初投资只计一次。

![折现按实际间隔天数除以 365](./assets/irregular-cash-flows.svg)

4. 用 `=ROUND(XNPV(D2,B2:B4,A2:A4),2)` 复核。把计算所得收益率作为折现率，净现值应为零。

5. 若出现 `#NUM!`，检查是否兼有正负金额、是否存在早于首日的日期。现金流多次变号时，不同猜测值可能得到不同的解。
