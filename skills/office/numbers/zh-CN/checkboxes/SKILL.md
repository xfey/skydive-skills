---
name: numbers-checkboxes
title: "复选框状态与批量切换"
description: "统一设置混合选区，在公式中使用复选框的布尔值。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["复选框", "TRUE", "FALSE", "COUNTIF"]
sources:
  - title: "在 Mac 上的 Numbers 表格中为单元格添加控制 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "在 Mac 上的 Numbers 表格中使用单元格条件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan93f5de5c3/mac"
---

# 复选框状态与批量切换

统一设置混合选区，在公式中使用复选框的布尔值。

1. 选择输入区域，在`格式 > 单元格 > 数据格式`中选取**复选框**。点按方框可切换存储的状态。

2. 选中代表 TRUE 或 1，取消选择代表 FALSE 或 0。因此，未选中的复选框和空白单元格不同。

3. 选中多个复选框，按 **1** 全选或按 **0** 全部取消选择。两种操作都会保留控制。

![所选区域 → 1 · 0 · 1 → 左上角 = 1 · 空格键 → 0 · 0 · 0 → FALSE · 数字键 1 → 1 · 1 · 1 → TRUE](./assets/diagram.svg)

4. 按空格键，全部复选框会设为与左上角原状态相反的值。混合选区会变为统一状态。

5. 用 `=IF(B2,C2,0)` 仅在 B2 选中时计入 C2。用 `=COUNTIF(B2:B20,TRUE)` 统计已选数量。
