---
name: tableau-trellis
title: "自动换行的小多图矩阵"
description: "将有序成员按固定列数折行，以统一轴范围比较各窗格。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["小多图", "INDEX", "特定维度"]
sources:
  - title: "Tableau · 表计算函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_tablecalculation.htm"
  - title: "Tableau · 表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations.htm"
  - title: "Tableau · 编辑轴"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/formatting_editaxes.htm"
  - title: "Tableau · 编写计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_operators.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
---

# 自动换行的小多图矩阵

两个离散表计算分别给成员分配列号与行号，无需手工分组。

1. 先画时间折线，将分面维度放到**详细信息**。创建正整数参数 `[Width]` 表示列数。

2. 创建 `(INDEX()-1) % [Width]` 和 `INT((INDEX()-1)/[Width])`，都设为离散，分别放在**列**和**行**的最前面。

![INDEX() · 列数 = 3 · 小多图](./assets/controls.svg)

3. 两者均选**编辑表计算 → 特定维度**，只勾选分面维度并保持排序一致。部分日期缺少成员时序号可能错位。

4. 稀疏数据可用稳定的数值序号替代 `INDEX()`。隐藏位置标题，在**编辑轴**中统一轴范围以便直接比较高度。
