---
name: numbers-star-ratings
title: "星级评分与数值分数"
description: "输入半星，同时调整多个评分，并汇总底层分数。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["星级评分", "半星", "AVERAGE"]
sources:
  - title: "在 Mac 上的 Numbers 表格中为单元格添加控制 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
---

# 星级评分与数值分数

输入半星，同时调整多个评分，并汇总底层分数。

1. 选择单元格，在`格式 > 单元格 > 数据格式`中选取**星级评分**。点按所选单元格内的圆点来评分。

2. 范围为零至五星。需要更细的刻度时，可输入 `1.5` 等半星分数。

3. 选择多个评分单元格，按 **0** 到 **5** 中的一个数字键，为整片区域设定相同评分。

![范围 → 0 – 5 → 星级 · 选区 → 1.5 · 3.5 → 两项评分 · 平均值 → 5 ÷ 2 → 2.5](./assets/diagram.svg)

4. 按 **+** 或 **−** 一起调高或调低现有分数，在量程内保留原有分差。

5. 公式读取数值评分。在数字格式的单元格中输入 `=AVERAGE(B2:B9)` 可显示带小数的平均值。零分也会参与计算。
