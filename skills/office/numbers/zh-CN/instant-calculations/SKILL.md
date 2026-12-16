---
name: numbers-instant-calculations
title: "即时计算与拖移插入公式"
description: "查看选区统计值，把窗口底部的即时计算结果拖入表格生成动态公式。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["即时计算", "求和", "平均值", "公式编辑器"]
sources:
  - title: "在 Mac 上的 Numbers 表格中快速求和、计算平均值等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan64d39ee67/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中拷贝、移动或删除单元格内容 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/copy-move-or-delete-cell-content-tan90d4d2a40/mac"
  - title: "在 Mac 上的 Numbers 表格中选择单元格、行和列 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan8355845e5/mac"
---

# 即时计算与拖移插入公式

查看选区统计值，把窗口底部的即时计算结果拖入表格生成动态公式。

1. 选择一片数字单元格，或点按行号或列字母。窗口底部的**智能单元格视图**会显示和、平均值、最小值与最大值。

2. 点按计算结果旁的齿轮图标，选择要添加或移除的函数。水平拖移各计算结果可重新排列。

3. 更改选区，底部的统计值随之更新。若 B2:B4 为 4、8、12，则和为 24、平均值为 8。单独选择一格可查看实际值或公式。

![选区 → B2:B4 → 4 · 8 · 12 · 窗口底部 → SUM · AVERAGE → 24 · 8 · 拖到 B5 → =SUM(B2:B4) → 24](./assets/diagram.svg)

4. 将窗口底部的和拖到选区外的空白单元格。连按目标单元格即可查看插入的公式，调整范围符号。

5. 更改源数值后目标会更新。若要留存固定值，拷贝该公式单元格，在目标位置选取`编辑 > 粘贴公式结果`（⇧⌘V）。
