---
name: numbers-conditional-aggregates
title: "SUMIFS 与 COUNTIFS 多条件组合"
description: "对齐测试范围，用可编辑的单元格构建数字或文本条件。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["SUMIFS", "COUNTIFS", "条件"]
sources:
  - title: "SUMIFS 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa59150db/web"
  - title: "COUNTIFS 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa5a400fc/web"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
---

# SUMIFS 与 COUNTIFS 多条件组合

对齐测试范围，用可编辑的单元格构建数字或文本条件。

1. 键入 `=`，在函数浏览器中选择 **SUMIFS**。先提供求和范围，再依次成对填入测试范围和条件。

2. 用 `=SUMIFS(C2:C30,A2:A30,E2,B2:B30,">=5")` 汇总 A 等于 E2 且 B 至少为 5 的行中的 C 值。所有条件须在同一行成立。

3. 用 `">="&F2` 构建动态阈值。运算符置于引号中，引用留在引号外，从而跟随 F2 更新。

![A = K → K · M · K → 1 · 0 · 1 · B ≥ 5 → 3 · 6 · 8 → 0 · 1 · 1 · 同时满足 → 0 · 0 · 1 → 计数 = 1](./assets/diagram.svg)

4. 若要求数量，省去求和范围，用 `=COUNTIFS(A2:A30,E2,B2:B30,">="&F2)`。等长范围的首尾须对应同一批记录。

5. 上下界可重复使用同一测试范围，如 `=COUNTIFS(B2:B30,">=5",B2:B30,"<10")`。此区间包含 5，排除 10。
