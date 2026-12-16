---
name: tableau-number-formats
title: "自定义数字分段、零值与 Null 显示"
description: "分别设置正数、负数与零值格式，并指定折线如何处理 Null。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["自定义格式", "特殊值", "数字格式"]
sources:
  - title: "Tableau · 设置数字和 Null 值的格式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/formatting_specific_numbers.htm"
  - title: "Tableau · 编辑字段的默认设置和属性"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_fieldproperties.htm"
  - title: "Tableau · 处理 Null 值和其他特殊值"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_specialvalues.htm"
---

# 自定义数字分段、零值与 Null 显示

数字格式只改变显示，计算和排序仍使用原值。

1. 新视图的默认值用度量右键菜单的**默认属性 → 数字格式**。只改当前视图时右键单击字段选**设置格式**，在轴或窗格中设置**数字**。

2. 选**自定义**并输入 `#,##0;(#,##0);"—"`。三段依次为正数加千位分隔符、负数加括号、零值显示破折号。

![正数 · 负数 · 零值](./assets/controls.svg)

3. `0` 为必显位，`#` 为可选位。`0.0%` 将 0.125 显示为 12.5%。分隔符受区域设置影响。

4. Null 不使用零值段。在连续度量的**特殊值**中，可选显示指示器、绘制在默认位置，或隐藏标记并连接或断开折线。
