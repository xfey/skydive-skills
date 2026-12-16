---
name: libreoffice-calc-solver
title: "求解器目标与约束条件"
description: "在边界、整数或二元约束下优化多个变量。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "求解器", "约束", "优化"]
sources:
  - title: "求解器"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/solver.html"
  - title: "Solver Options"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/solver_options.html"
---

# 求解器目标与约束条件

打开`工具 > 求解器`。目标单元格应为随各变量变化的公式。

1. 选择最大值、最小值或指定值。将可编辑的输入区域设为要更改的单元格。

2. 逐行添加单元格引用、运算符和限值。需要整数或 0/1 选择时使用整数或二元约束。

![变量 · 约束 · 目标](./assets/calc-solver.svg)

3. 在**选项**中为线性表达式选择线性引擎，非线性关系选择可用的非线性引擎。可调限制随引擎变化。

4. 求解后可保留建议值或恢复原输入。相互矛盾的边界可能导致没有可行解。
