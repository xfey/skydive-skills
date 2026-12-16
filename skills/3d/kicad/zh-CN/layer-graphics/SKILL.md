---
name: kicad-layer-graphics
title: "批量编辑丝印与制造层文本"
description: "按层、位号模式或选区修改封装字段与线宽。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "编辑文本与图形属性", "丝印", "层默认值", "位号"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 批量编辑文本和图形"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#pcbnew-edit-text-and-graphics-properties"
  - title: "KiCad 9.0 · PCB 编辑器 · 范围和筛选器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#范围和筛选器"
  - title: "KiCad 9.0 · PCB 编辑器 · 操作"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#操作"
---

# 批量编辑丝印与制造层文本

在 PCB 编辑器打开**编辑 → 编辑文本与图形属性**。作用范围选择对象类型，筛选条件限制实际修改的实例。

- **范围**区分位号、值、其他封装文字、电路板图形和尺寸标注。只启用目标类型。

- **筛选**取指定层、父级位号或封装库链接与当前选区的交集。顶层位号可组合位号范围与 `F.SilkS` 层。

![丝印层、位号筛选、笔画粗细](./assets/controls.svg)

- **操作**可设置文字高度、宽度、笔画粗细、方向或可见性。三态复选框的保持不变状态可保留不同原值。

- 用**层默认值**恢复预设样式。查看焊盘开窗周围的结果，重新运行 DRC 检查丝印间距和可读性。
