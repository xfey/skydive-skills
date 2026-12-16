---
name: excel-monthly-calendar-grid
title: "SEQUENCE 与 WEEKDAY：动态月历与日期标记"
description: "按指定星期计算月历起点，用条件格式标记六周溢出区域中的跨月日期和指定日期。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [SEQUENCE, WEEKDAY, 动态日历, 条件格式]
sources:
  - title: "SEQUENCE 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/sequence-function"
  - title: "WEEKDAY 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/weekday-function"
  - title: "Dynamic calendar formula - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/dynamic-calendar-formula"
  - title: "Excel WEEKDAY 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-weekday-function/"
---

# SEQUENCE 与 WEEKDAY：动态月历与日期标记

SEQUENCE 在矩形区域内溢出连续日期序列号。B1 为目标月内任意日期，B3:H3 为周一到周日，J2:J50 为不带时刻的待标记日期。

1. 清空 B4:H9。B4 输入 `=LET(first,EOMONTH($B$1,-1)+1,SEQUENCE(6,7,first-WEEKDAY(first,2)+1))`。参数 2 让周一对应 1。

2. 选 B4:H9，按 Cmd+1（Windows 用 Ctrl+1）。在 `数字 > 自定义 > 类型` 填 `d`，只显示日号。
3. 让 B4 成为选区活动单元格，选 `开始 > 条件格式 > 新建规则`。Mac 先将 **样式** 设为 **经典**。选择 **使用公式确定要设置格式的单元格**。

![2026 年 2 月，活动在 3 日和 12 日](./assets/monthly-calendar-grid.svg)

4. 用 `=EOMONTH(B4,0)<>EOMONTH($B$1,0)` 设置灰色字体。同一选区再用 `=COUNTIF($J$2:$J$50,B4)>0` 设置活动底色。

5. 将 B1 改为 2026 年 2 月内日期，首格应为 1 月 26 日周一。规则中活动清单和目标月份固定，当前日期随单元格变化。
