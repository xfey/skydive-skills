---
name: wps-office-sheets-solver
title: "规划求解目标、约束与算法"
description: "设置多个可变单元格和边界条件，求公式最优值。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "规划求解", "变量", "约束", "目标"]
sources:
  - title: "WPS表格规划求解功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459974775787521"
  - title: "WPS Sheets Solver Usage Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120362915226533889-wps-sheets-solver-usage-guide-for-mac"
---

# 规划求解目标、约束与算法

表格中打开 `数据 > 模拟分析 > 规划求解`，在 **设置目标** 选择结果公式单元格。英文版 Mac 标作 Set Objective，Windows 标作 Set Target。

1. 选 **最大值**、**最小值** 或 **目标值**。目标值用于寻找满足指定数值的解，前两项用于求极值。

2. **通过更改可变单元格** 指向允许修改的输入区域，如 B2:B5。目标公式必须依赖这些输入。

![变量 · 约束 · 目标](./assets/sheets-solver.svg)

3. 点 **添加**，为单元格或区域指定关系与约束值，如 B2:B5 ≥ 0，合计格 B6 ≤ 100。

4. 线性模型选 **单纯线性规划**，平滑非线性关系可选 **GRG非线性法**。点 **求解** 后核对约束满足情况，再保留结果。
