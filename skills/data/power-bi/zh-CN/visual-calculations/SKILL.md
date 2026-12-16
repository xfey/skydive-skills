---
name: power-bi-visual-calculations
title: "基于视觉对象矩阵的视觉计算"
description: "沿视觉对象的轴计算累计、移动平均和父级占比。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["视觉计算", "RUNNINGSUM", "MOVINGAVERAGE", "PREVIOUS", "COLLAPSE"]
sources:
  - title: "创建视觉计算 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-visual-calculations-create"
  - title: "视觉计算 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-visual-calculations-overview"
  - title: "PREVIOUS | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/previous-function-dax"
  - title: "MOVINGAVERAGE | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/movingaverage-function-dax"
  - title: "RUNNINGSUM | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/runningsum-function-dax"
---

# 基于视觉对象矩阵的视觉计算

视觉计算读取单个视觉对象中的聚合单元格。模型度量值则可在多个对象中复用。

1. 选中行已排序且含 `Total` 值的矩阵 → **开始 → 新建视觉计算**。编辑器提供预览、公式栏和视觉对象矩阵。

2. 用 `Running = RUNNINGSUM([Total], ROWS)` 沿行向下累计。横向序列改用 `COLUMNS`。

![视觉对象矩阵 · ROWS ↓](./assets/controls.svg)

3. `MOVINGAVERAGE([Total], 3, TRUE(), ROWS)` 取当前格及之前最多两格。`[Total] - PREVIOUS([Total], 1, ROWS)` 比较相邻值。

4. 在行层次结构中，`DIVIDE([Total], COLLAPSE([Total], ROWS))` 计算父级占比。累计函数的重置参数设为 `LOWESTPARENT` 时，每个直接父级重新开始累计。

5. 选择**返回报表**。排序改变前序单元格，因此按数值累计与按日期累计结果可能不同。
