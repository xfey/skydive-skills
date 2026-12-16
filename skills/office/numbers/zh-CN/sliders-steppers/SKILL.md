---
name: numbers-sliders-steppers
title: "滑块、步进器与增量"
description: "限定交互输入范围，设置足够的小数位以区分每一步。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["滑块", "步进器", "增量", "最小值", "最大值"]
sources:
  - title: "在 Mac 上的 Numbers 表格中为单元格添加控制 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
---

# 滑块、步进器与增量

限定交互输入范围，设置足够的小数位以区分每一步。

1. 选择单元格，打开`格式 > 单元格 > 数据格式`。选取**滑块**可拖移调整，选取**步进器**可逐次点按调整。

2. 在**最小值**和**最大值**中设定两端。**增量**以存储值为单位，表示相邻停靠点之间的差。

3. 两端为 0 和 1、增量为 0.25 时，共有五个位置。要正好到达两端，所选步长应能整除跨度。

![最小值 → 0.00 → 起点 · 增量 → + 0.25 → 0.25 · 0.50 · 最大值 → 1.00 → 5 个位置](./assets/diagram.svg)

4. 用控制下方的**格式**弹出式菜单选取显示方式并设置足够的小数位。按百分比显示时，0.25 显示为 25%。

5. 在公式或图表中引用输入单元格即可看到每次变化。把**数据格式**改为**数字**可保留最后的静态数值。
