---
name: kicad-regulator-calculator
title: "稳压器反馈电阻与输出电压"
description: "反求分压电阻，或在选定标准阻值后重新计算输出。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["计算工具", "稳压器", "反馈分压", "Vref", "Iadj"]
sources:
  - title: "KiCad 9.0 · 计算工具 · 稳压器"
    url: "https://docs.kicad.org/9.0/zh/pcb_calculator/pcb_calculator.html#regulators"
  - title: "KiCad 9.0 · 计算工具 · E 系列"
    url: "https://docs.kicad.org/9.0/zh/pcb_calculator/pcb_calculator.html#e-series"
---

# 稳压器反馈电阻与输出电压

打开**计算工具 → 稳压器**。选择**标准**或**三端**，按电路图确认 R1 与 R2 的位置。

- **标准**模式中 R1 在反馈节点上方，R2 在下方。理想结果为 `Vout = Vref × (1 + R1/R2)`。

- **三端**模式计入调节引脚电流。按界面单位填写 Iadj，并使用此拓扑显示的公式。

![反馈节点、选择未知量、输出电压](./assets/controls.svg)

- 用**单选按钮**在 R1、R2 和 Vout 中指定未知量。填写 Vref 与其余两个值后单击**计算**。

- **标准阻值**会改变分压比。代入可用电阻值，改选 Vout 为未知量，重新计算标称输出。
