---
name: tableau-metric-switch
title: "度量切换与动态轴标题"
description: "用参数键选择聚合公式，使轴标题随所选度量更新。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["参数", "CASE", "轴标题"]
sources:
  - title: "Tableau · 示例 – 使用参数交换度量"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_swap.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
  - title: "Tableau · 使用动态轴标题"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dynamic_axis_titles.htm"
---

# 度量切换与动态轴标题

只放置一个计算度量，切换列表参数即可更换表达式并保留功能区布局。

1. 在**数据**窗格选**创建参数**，建立字符串列表 `[Metric]`，存储值为 `Total`、`Mean`。在**显示为**填写易读名称，再选**显示参数**。

2. 选**分析 → 创建计算字段**。输入 `CASE [Metric] WHEN 'Total' THEN SUM([Value]) WHEN 'Mean' THEN AVG([Value]) END`。按存储键匹配，各分支返回兼容类型。

![度量选择 · 总量 · 平均值](./assets/controls.svg)

3. 计算字段放到**行**。右键单击轴，选**编辑轴**，在**轴标题 → 参数**中指定该参数。

4. 同一胶囊的各分支共用数字格式。若同时涉及计数和百分比，可用同一参数控制两张分别设好格式的工作表。
