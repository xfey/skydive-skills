---
name: numbers-error-bars
title: "独立坐标轴上的误差线"
description: "指定误差方向，区分固定区间与按比例变化的误差。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["误差线", "X 轴", "Y 轴", "自动适合"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加图例、网格线和其他标记 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中添加散点图和气泡图 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-scatter-and-bubble-charts-tanfe5f394b/16.0/mac/1.0"
---

# 独立坐标轴上的误差线

指定误差方向，区分固定区间与按比例变化的误差。

1. 点按图表，打开`格式 > 序列 > 误差线`并选择方向。对称上下限使用双向，单侧区间使用单向。

2. 散点图和气泡图可分别设置 **X 轴误差线**和 **Y 轴误差线**。只设置 Y 时不会标示水平方向的误差。

3. 在第二个弹出式菜单中选取误差计算方式。以 50 为中心双向显示时，固定值 2 覆盖 48 至 52，10% 则覆盖 45 至 55。

![数值 → Y = 50 → 中心 · 固定 → ± 2 → 48 – 52 · 百分比 → ± 10% → 45 – 55](./assets/diagram.svg)

4. 点按误差线直到两端出现白点。此时样式应用于该序列的全部误差线。要修改另一序列，请单独选择。

5. **自动适合**会隐藏部分误差线以避免重叠。取消选择可显示全部误差线。从误差线菜单选取**无**可移除。
