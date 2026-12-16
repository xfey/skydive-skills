---
name: tableau-axis-ranges
title: "固定轴、独立轴与参数驱动的轴范围"
description: "控制轴标度、刻度间隔与交互边界，保留计算所需的记录。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["编辑轴", "刻度线", "动态轴范围"]
sources:
  - title: "Tableau · 编辑轴"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/formatting_editaxes.htm"
  - title: "Tableau · 使用动态轴范围"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dynamic_axis_ranges.htm"
  - title: "Tableau · 使用动态轴标题"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dynamic_axis_titles.htm"
---

# 固定轴、独立轴与参数驱动的轴范围

轴范围决定可视窗口。裁短轴后，移动计算仍能使用更早的输入。

1. 双击连续轴或选**编辑轴**。跨窗格比较时选统一范围，观察各窗格自身变化时选独立范围，要保持标度稳定则固定端点。

2. 条形从零起量时选**包括零**。在**刻度线**中选**固定**，指定原点和间隔。**倒序**可反转方向。

![统一 · 独立 · 自定义](./assets/controls.svg)

3. 动态范围选**自定义**，将起点或终点绑定到兼容的数值或日期参数。多张表复用这些参数即可同步边界。

4. 2025.3 及以后版本可为端点选**交互时更新**，由区域选择确定范围。动态范围在故事中不会更新。
