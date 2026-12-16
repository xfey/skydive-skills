---
name: tableau-window-offsets
title: "LOOKUP 偏移与移动窗口"
description: "按分区顺序查找相邻值、求指定区间的和或计算最近三个标记的平均值。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["LOOKUP", "WINDOW_SUM", "WINDOW_AVG", "移动平均"]
sources:
  - title: "Tableau · 表计算函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_tablecalculation.htm"
  - title: "Tableau · 表计算类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · 快速表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_quick.htm"
  - title: "Tableau · 显示或隐藏缺少的值或空行和空列"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/missing_values.htm"
---

# LOOKUP 偏移与移动窗口

偏移按寻址标记计数。若中间缺期，上一标记可能相距多个日历周期。

1. 日期升序放到**列**。选**快速表计算 → 移动平均**，再选**编辑表计算**。包含当前值，之前的值设为 2，之后的值设为 0。

2. 等价公式 `WINDOW_AVG(SUM([Value]),-2,0)` 在开头使用不足三项的窗口。用 `IF INDEX() >= 3 THEN WINDOW_AVG(SUM([Value]),-2,0) END` 可隐藏前两项结果。

![LOOKUP · WINDOW_SUM · WINDOW_AVG](./assets/controls.svg)

3. `LOOKUP(SUM([Value]),-1)` 取上一聚合值，越过分区边界返回 Null。`WINDOW_SUM(SUM([Value]),-2,0)` 对三个标记求和。

4. 各计算的**计算依据**均指定日期。在支持的日期上选**显示缺失值**补出缺期，再决定是否将 Null 按零处理。
