---
name: excel-goal-seek-break-even
title: "单变量求解：目标单元格、目标值与可变单元格"
description: "从公式目标值反推单个输入，选择保留或还原结果并检查整数边界。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [单变量求解, 模拟分析, 目标值]
sources:
  - title: "使用“目标查找”通过调整输入值来查找所需的结果 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/use-goal-seek-to-find-the-result-you-want-by-adjusting-an-input-value"
  - title: "Goal Seek in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/goal-seek.html"
---

# 单变量求解：目标单元格、目标值与可变单元格

单变量求解调整一个数值输入，使依赖该输入的公式达到目标值。线性示例中 B2:B5 依次为 35、23、1000、50，仅改变 B5。

1. 在 B6 输入 `=(B2-B3)*B5-B4`。可变单元格 B5 填数值，目标单元格 B6 必须包含直接或间接引用 B5 的公式。

2. 选 `数据 > 模拟分析 > 单变量求解`。**目标单元格** 选 B6，**目标值** 填 0。
3. **可变单元格** 选 B5，点 **确定**。求解状态显示目标值和当前值。非线性公式的不同初值可能得到不同的根。

![调整 B5 使 B6 达到目标值零](./assets/goal.svg)

4. 点 **确定** 保留约 83.333 的解，点 **取消** 恢复原输入 50。调整显示小数位数不会改变实际输入或公式结果。

5. 单变量求解不能添加整数约束。示例中输入 83 得 −4，输入 84 得 8。需要带约束优化时，用 `数据 > 规划求解` 添加 **整数** 约束。

![小数解与相邻整数的计算结果](./assets/goal-seek-break-even.svg)
