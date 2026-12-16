---
name: numbers-number-formats
title: "数字精度、百分比与会计样式"
description: "区分显示的小数位数与参与计算的实际数值。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["百分比", "小数", "货币", "会计样式"]
sources:
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
  - title: "在 Mac 上的 Numbers 表格中创建自定义单元格格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan090042718/mac"
---

# 数字精度、百分比与会计样式

区分显示的小数位数与参与计算的实际数值。

1. 选中单元格，打开`格式 > 单元格 > 数据格式`。选取**数字**可设置数值选项，选取**自动**则由 Numbers 表格识别新输入。

2. 设定**小数**位数，或清空该栏以恢复自动设置。减少位数只会对显示值舍入，公式仍使用精确值，因此合计可能与可见数字之和不同。

3. 存储比例时选取**百分比**。0.125 会显示为 12.5%，而 12.5 会显示为 1,250%。

![存储值 → 0.125 → 完整精度 · 百分比 → 12.5% → 1 位小数 · 公式 → × 80 → 10](./assets/diagram.svg)

4. 选取**货币**以指定货币符号，使用**会计样式**让负数显示在括号内。更换符号不会换算汇率。

5. 要对后续运算使用的值舍入，在另一格输入 `=ROUND(B2,2)`。需要固定数位或单位文字时使用自定义数字格式。
