---
name: tableau-gantt-duration
title: "甘特条形图的开始日期与持续时间单位"
description: "在连续日期上定位区间起点，用天数或不足一天的时长控制条形长度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["甘特条形图", "DATEDIFF", "大小"]
sources:
  - title: "Tableau · 生成甘特图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_gantt.htm"
  - title: "Tableau · 日期函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_date.htm"
  - title: "Tableau · 更改标记的类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_marktypes.htm"
  - title: "Tableau · 更改日期级别"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dates_levels.htm"
---

# 甘特条形图的开始日期与持续时间单位

轴给出起点，甘特条形沿**大小**指定的方向与数值延伸。

1. 区间标识放到**行**，开始字段放到**列**。选**确切日期**并设为**连续**，标记类型选**甘特条形图**。

2. 用**分析 → 创建计算字段**，计算整日跨度时输入 `DATEDIFF('day',[Start],[End])`，拖到**大小**。

![起点 · 大小 · 详细信息](./assets/controls.svg)

3. 时间戳可用 `DATEDIFF('minute',[Start],[End])/1440.0`。这样六小时在日期轴上占 0.25 天。

4. 一行有多个区间时将唯一的区间键放到**详细信息**。重复时长求和会使条形变长，负值会向左延伸。
