---
name: kicad-route-selected
title: "多走线扇出与顺序布线"
description: "从选中焊盘连续引出走线，控制布线起点。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "对选区布线", "扇出", "多走线", "尝试完成布线"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 布线辅助功能"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#routing_convenience_functions"
  - title: "KiCad 9.0 · PCB 编辑器 · 自动完成布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#automatically_completing_tracks"
  - title: "KiCad 9.0 · PCB 编辑器 · 修改布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#modifying-tracks"
---

# 多走线扇出与顺序布线

在 PCB 编辑器选中焊盘，右键选择**对选区布线**或按 **Shift+X**。选择整个封装可包含其中未布线的焊盘。

- 按**选择顺序**依次布线。完成每条引出线或连接后进入下一项，已有走线的焊盘会跳过。

- **Shift+E** 从飞线另一端向所选焊盘布线，适用于从外围进入更容易的通道。

![焊盘选区、扇出、并行拖动](./assets/controls.svg)

- 布线中按 **F** 尝试连接最近的飞线端点。**Shift+F** 尝试依次完成选区布线。遇阻暂停时手动完成困难线段，或在右键菜单跳过当前项。

- 按 **Esc** 结束队列并保留已完成的走线。需要一起移动多条已有走线时，选中平行段按 **D** 拖动。
