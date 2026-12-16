---
name: excel-overnight-timesheet
title: "跨日时间差：MOD 与累计时长格式 [h]:mm"
description: "处理跨零点时间差，显示超过 24 小时的合计，并将日期小数换算成小时数。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [时间差, MOD, 跨日, 累计时长]
sources:
  - title: "在 Excel 中加减时间 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/add-or-subtract-time-in-excel"
  - title: "Time Sheet Calculator in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/time-sheet.html"
  - title: "Calculate hours between two times - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/calculate-hours-between-two-times"
  - title: "Excel 日期和时间基础 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-date-and-time-basics/"
  - title: "查看有关自定义数字格式的准则 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/review-guidelines-for-customizing-a-number-format"
---

# 跨日时间差：MOD 与累计时长格式 [h]:mm

Excel 用一天的小数部分表示时间。计算不足 24 小时的间隔时，A2 和 B2 填起止时刻，C2 填需扣除的时长，如 `0:30`。

1. D2 输入 `=IF(COUNT(A2:B2)<2,"",MOD(B2-A2,1)-C2)`。MOD 以一天为周期处理负时间差。

2. 向下填充至 D8。22:00 至次日 06:00 的差为 8:00，扣除 0:30 得 7:30。起止时刻相同时，扣除前的差为零。
3. D9 输入 `=SUM(D2:D8)`。选 D2:D9，按 Cmd+1（Windows 用 Ctrl+1）。在 `数字 > 自定义 > 类型` 输入 `[h]:mm`。

![累计小时保留整天，时钟格式每 24 小时循环](./assets/overnight-timesheet.svg)

4. E9 输入 `=D9*24`，设置为 **数值**，返回小数小时。计算总分钟数乘 1440，计算总秒数乘 86400。

5. 若输入值已含完整日期和时间，改用 `=B2-A2-C2`。MOD 会丢掉时长中的整天。
