---
name: kicad-net-classes
title: "电路板约束、网络类与布线尺寸"
description: "区分制造硬性限制、布线默认尺寸与工具栏可选尺寸。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "网络类", "约束", "预设尺寸", "走线宽度"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 约束"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-constraints"
  - title: "KiCad 9.0 · PCB 编辑器 · 预定义大小"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-pre-defined-sizes"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络类"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-net-classes"
  - title: "KiCad 8.0 · PCB 编辑器 · 网络类"
    url: "https://docs.kicad.org/8.0/zh/pcbnew/pcbnew.html#board-setup-net-classes"
---

# 电路板约束、网络类与布线尺寸

在 PCB 编辑器打开**文件 → 电路板配置 → 设计规则**。在**约束**中设置最小间距、走线宽度、孔径和环宽。

- **最小值**作用于全板，更小的网络类数值不能放宽限制。网络之间通常采用两者中较大的适用间距。

- 在**网络类**设置间距、线宽、过孔尺寸与差分对参数。使用 `CLK*` 等模式并核对匹配的网络。

![间距、默认线宽、过孔尺寸](./assets/controls.svg)

- **KiCad 9** 逐项取已填写该属性的最高优先级匹配类，缺省时取 Default。KiCad 8 每个网络只分配一个类。

- **预设尺寸**提供工具栏选项。网络类线宽是布线默认值，强制线宽范围需使用自定义 `track_width` 约束。
