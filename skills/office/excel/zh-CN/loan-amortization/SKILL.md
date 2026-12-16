---
name: excel-loan-amortization
title: "PMT、IPMT 与 PPMT：等额本息与逐期摊还"
description: "统一利率和期数单位，处理现金流方向，逐期拆分本息并计算剩余本金。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [PMT, IPMT, PPMT, 等额本息]
sources:
  - title: "PMT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/pmt-function"
  - title: "IPMT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/ipmt-function"
  - title: "PPMT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/ppmt-function"
  - title: "Excel PMT 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-pmt-function/"
  - title: "Loan Amortization Schedule in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/loan-amortization-schedule.html"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# PMT、IPMT 与 PPMT：等额本息与逐期摊还

PMT 返回每期固定还款额，IPMT 和 PPMT 分别计算利息和本金。B1 为本金（12000），B2 为名义年利率（12%），B3 为期数（12 个月）。

1. B4 用 `=-PMT(B2/12,B3,B1)`。负号把流出额显示为正数。默认期末付款。若改为期初付款，三个函数的末尾 `type` 参数都要设为 1。

2. A7:A18 依次填 1 到 12。B7 用 `=-IPMT($B$2/12,A7,$B$3,$B$1)` 算当期利息。 按 **Shift+F3** 可在 Mac 的 **公式生成器** 或 Windows 的 **插入函数** 中核对参数顺序。
3. C7 用 `=-PPMT($B$2/12,A7,$B$3,$B$1)` 算当期本金。显示舍入前 B7+C7 应等于 B4。

![月供固定，利息递减、本金递增](./assets/loan-amortization.svg)

4. D7 输入 `=$B$1-SUM($C$7:C7)`。将 B7:D7 填充到第 18 行，余额只扣已还本金。

5. 按 Cmd+1（Windows 用 Ctrl+1），选 **数值** 并显示两位小数。`=ROUND(D18,2)` 应为零。
