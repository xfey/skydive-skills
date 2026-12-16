---
name: kicad-track-width-calculator
title: "走线宽度、温升与压降计算"
description: "按电流估算铜箔宽度，比较内层与外层导体。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["计算工具", "走线宽度", "IPC-2221", "温升", "压降"]
sources:
  - title: "KiCad 9.0 · 计算工具 · 布线宽度"
    url: "https://docs.kicad.org/9.0/zh/pcb_calculator/pcb_calculator.html#track-width"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络类"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-net-classes"
---

# 走线宽度、温升与压降计算

从 KiCad 工程管理器打开**计算工具 → 走线宽度**。计算采用 IPC-2221 关系式。

- **电流和温升**限定热条件。填写相对环境温度允许上升的度数，另行输入导体长度。

- **厚度**指所选层的铜厚。同等铜厚下比较内外层线宽，内层通常需要更宽的走线。

![走线宽度、内层与外层、压降](./assets/controls.svg)

- 等截面矩形走线的**电阻**为 `ρL/(w × t)`。电流不变时长度加倍，压降也加倍。损耗为 `I²R`。

- 在电路板配置的**网络类**中手动填写选定线宽。估算结果无法涵盖每处局部缩颈或散热条件。
