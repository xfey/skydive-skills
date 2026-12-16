---
name: numbers-trendlines
title: "趋势线方程与 R² 数值"
description: "显示拟合关系并解读所选序列的拟合程度。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["趋势线", "显示方程", "R²", "线性拟合"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加图例、网格线和其他标记 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中添加散点图和气泡图 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-scatter-and-bubble-charts-tanfe5f394b/16.0/mac/1.0"
---

# 趋势线方程与 R² 数值

显示拟合关系并解读所选序列的拟合程度。

1. 选择条形图、柱形图、折线图、面积图、散点图或气泡图。打开`格式 > 序列 > 趋势线`，选择趋势线类型。

2. 数值 X 间距不等时用散点序列。若 X 每增加一个单位，Y 的变化大致固定，可先使用线性拟合。

3. 选择**显示方程**和**显示 R² 数值**。`y = 2x + 1` 中斜率为 2，截距为 1。R² 接近 1 表示与这些观测值拟合紧密。

![样本 → X · Y → 1,3 · 2,5 · 3,7 · 线性 → y = 2x + 1 → 斜率 = 2 · 拟合 → R² = 1 → 完全吻合](./assets/diagram.svg)

4. 用**名称**标注趋势线。点按线条直到两端显示白点，设置**描边**和**阴影**，使拟合线与实测序列易于区分。

5. 选择线条并选取`趋势线选项 > 无`，可移除拟合线并保留实测点及其引用。
