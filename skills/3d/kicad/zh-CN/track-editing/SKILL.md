---
name: kicad-track-editing
title: "走线拖动与批量修改线宽"
description: "调整相连走线的形状，或按筛选条件编辑走线与过孔属性。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "走线与过孔属性", "自由角度拖动", "拆分走线", "线宽"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 修改布线"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#modifying-tracks"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑走线与过孔属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#track-and-via-properties"
  - title: "KiCad 9.0 · PCB 编辑器 · 批量编辑走线和过孔"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#bulk-editing-tracks-and-vias"
---

# 走线拖动与批量修改线宽

在 PCB 上选中一段走线。按 **U** 扩展到最近的连接点，再按 **U** 扩展到相连层。

- 按 **D** 用 45° 布线器拖动一条或多条走线。**G** 创建自由角度拐点并高亮碰撞。**M** 不带动未选中的相邻段。

- 右键菜单的**拆分走线**在光标处插入分割点，可单独调整其中一段的形状或线宽。

![选中线段、拖动拐角、改变线宽](./assets/controls.svg)

- 按 **E** 打开走线与过孔属性。走线可设端点、线宽和层，过孔可设外径、孔径和跨层。公共属性作用于整个选区。

- **编辑 → 编辑走线与过孔属性**可按网络、网络类、层或选区筛选。指定作用范围，应用明确尺寸或恢复网络类数值。
