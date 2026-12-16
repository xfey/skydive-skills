---
name: libreoffice-calc-goal-seek
title: "单变量求解与目标值"
description: "由期望的公式结果反推一个输入单元格。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "单变量求解", "目标求解", "可变单元格"]
sources:
  - title: "应用单变量求解"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/goalseek.html"
  - title: "单变量求解"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/06040000.html"
---

# 单变量求解与目标值

选中计算结果，选择`工具 > 目标求解`打开**单变量求解**。公式必须依赖要调整的输入。

1. **公式单元格**指定表达式所在位置。若 C2 中为 `=A2*B2`，此处指定 C2。

2. 在**目标值**中输入期望数值，在**可变单元格**中指定单个可编辑输入格，如 A2。

![目标 · 公式 · 变量](./assets/calc-goal-seek.svg)

3. 启动求解，其余输入保持固定。乘数为零或公式结果不随输入改变时可能无解。

4. 接受候选解会回写可变单元格，拒绝则保留原值。存在多解时更换初值可能得到其他结果。
