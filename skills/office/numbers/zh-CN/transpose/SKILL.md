---
name: numbers-transpose
title: "转置行与列"
description: "对调单张表格的两个方向，处理表头、表尾和关联数据。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["转置行与列", "表尾行", "图表引用"]
sources:
  - title: "在 Mac 上的 Numbers 表格中重新排列行和列 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan0403655e1/mac"
  - title: "在 Mac 上的 Numbers 表格中添加或删除表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandfc7ebc28/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
---

# 转置行与列

对调单张表格的两个方向，处理表头、表尾和关联数据。

1. 点按表格，选取`表格 > 转置行与列`。该命令作用于所选整表。共享电子表格中的表格及数据透视表的源表格无法转置。

2. 第一行变为第一列，B3 移至 C2。12 行 4 列的表格变为 4 行 12 列。

3. 表头行变成表头列，表尾行变成最右侧的列。宽度与高度重置为默认值，排序和过滤规则会作废。

![转置前 → A B C → 1 2 3 · 方向 → 2 × 3 → 3 × 2 · 转置后 → A 1 · B 2 → C 3](./assets/diagram.svg)

4. 若只需转置一个区域，拷贝单元格后点按工作表空白处，粘贴为独立表格。转置新表即可保留来源布局。

5. 图表引用会跟随转置后的数据。多数公式自动更新。点按结果单元格内的警告可定位无法改写的引用。
