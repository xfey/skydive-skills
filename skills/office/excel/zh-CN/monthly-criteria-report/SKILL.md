---
name: excel-monthly-criteria-report
title: "SUMIFS 与 COUNTIFS：多条件汇总与日期区间"
description: "分别锁定行列标题，以含起点、不含终点的时间区间统计金额和笔数。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [SUMIFS, COUNTIFS, EDATE, 混合引用]
sources:
  - title: "SUMIFS 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/sumifs-function"
  - title: "COUNTIFS 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/countifs-function"
  - title: "Excel 根据日期按月汇总公式 - 懒人Excel"
    url: "https://www.lanrenexcel.com/month-sum/"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# SUMIFS 与 COUNTIFS：多条件汇总与日期区间

SUMIFS 的首个参数是求和区域，COUNTIFS 只接收条件区域与条件的组合。**明细** 表 A:D 为时间、组别、状态、金额，每行一条记录。

1. 报表 A2:A8 列出组别。B1 输入 `=DATE(2026,1,1)`，C1 输入 `=EDATE(B1,1)` 并向右填充。

2. 按 Cmd+1（Windows 用 Ctrl+1），在 **数字 > 自定义** 将表头设为 `yyyy"年"m"月"`，保留日期值。
3. B2 输入 `=SUMIFS(明细!$D$2:$D$5000,明细!$B$2:$B$5000,$A2,明细!$C$2:$C$5000,"启用",明细!$A$2:$A$5000,">="&B$1,明细!$A$2:$A$5000,"<"&EDATE(B$1,1))`。

![包含当月首日，不含下月首日](./assets/monthly.svg)

4. 向右、向下填充。`$A2` 锁定组别列，`B$1` 锁定日期行。上限用小于号，覆盖 1 月 31 日全天。 在编辑栏中选中引用，按 **Cmd+T**（Windows **F4**）可在 `$A2`、`A$2` 等形式间切换。

5. 统计笔数时，另建同表头区域，输入 `=COUNTIFS(明细!$B$2:$B$5000,$A2,明细!$C$2:$C$5000,"启用",明细!$A$2:$A$5000,">="&B$1,明细!$A$2:$A$5000,"<"&EDATE(B$1,1))`。各条件区域大小须一致。

![小于下月首日的条件可覆盖月底全天](./assets/monthly-criteria-report.svg)
