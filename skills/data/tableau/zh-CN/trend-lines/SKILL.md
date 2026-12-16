---
name: tableau-trend-lines
title: "趋势模型、置信区间与拟合统计量"
description: "选择模型类型，按颜色分别拟合，并查看入模标记的诊断统计量。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["趋势线", "R²", "p 值", "多项式"]
sources:
  - title: "Tableau · 显示趋势线"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/trendlines_add.htm"
  - title: "Tableau · 将高级分析应用于视图（分析窗格）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environ_workspace_analytics_pane.htm"
---

# 趋势模型、置信区间与拟合统计量

趋势线按当前标记粒度拟合绘图变量之间的关系。

1. 从**分析**窗格将**趋势线**拖至散点图。**线性**拟合固定斜率，**对数**对 X 取对数，**指数**对 Y 取对数，被取对数的值须为正。

2. **多项式**的**度**为 2–8。幂模型对两轴取对数。通过**描述趋势线**查看拟合方程及被排除的标记。

![线性 · 对数 · 指数 · 多项式](./assets/controls.svg)

3. 右键单击线并选**编辑趋势线**。用**允许按颜色绘制趋势线**分别拟合各组，在支持时启用**显示置信区间**。

4. **描述趋势模型**提供 R² 和模型 p 值。前者表示拟合尺度上解释的变异比例，后者检验相对无数值趋势的基线是否有改进。比较时应使用同一批观测值。
