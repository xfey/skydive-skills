---
name: excel-sparklines-shared-scale
title: "迷你图：组合、统一纵轴与数据点标记"
description: "为多行迷你图统一纵轴上下限，标记各系列最低点以比较波动幅度。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [迷你图, 折线, 统一坐标轴, 低点]
sources:
  - title: "使用迷你图显示数据趋势 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/use-sparklines-to-show-data-trends"
  - title: "Sparklines in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/sparklines.html"
---

# 迷你图：组合、统一纵轴与数据点标记

迷你图组合可以共用一对纵轴上下限。每行源数据对应一个目标单元格，示例中 B2:G4 为三个系列，H2:H4 为迷你图位置。

1. 选 H2:H4，点 `插入 > 迷你图 > 折线`。**数据范围** 填 B2:G4，**位置范围** 填 H2:H4。

2. 选中迷你图。若分次创建，先点 `迷你图 > 组合`，以便同步设置。
3. 在 `迷你图 > 坐标轴 > 纵坐标轴最小值选项` 中选 **所有迷你图相同**。再对 **纵坐标轴最大值选项** 做同样设置。

![三组序列共用纵轴范围](./assets/sparklines-shared-scale.svg)

4. 在 **显示** 中勾选 **低点**。用 `标记颜色 > 低点` 选择对比色，加宽 H 列。

5. 选 **每个迷你图自动设置** 可突出各行内部波动。若需对比各行的绝对高低，纵轴最小值和最大值都要统一。
