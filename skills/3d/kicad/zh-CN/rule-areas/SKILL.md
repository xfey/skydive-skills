---
name: kicad-rule-areas
title: "分层禁布与命名规则域"
description: "按对象类型禁布，或将自定义约束限定在多边形内。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "禁布区", "规则域", "intersectsArea", "覆铜"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 规则域与禁布区"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#pcb-rule-areas"
  - title: "KiCad 9.0 · PCB 编辑器 · 表达式函数"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#表达式函数"
  - title: "KiCad 9.0 · PCB 编辑器 · 使用敷铜"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#working-with-zones"
---

# 分层禁布与命名规则域

在 PCB 编辑器按 **⌘⇧K**（Windows/Linux 为 **Ctrl+Shift+K**）使用**放置 → 绘制规则域**。单击首个角点打开属性。

- **层**限定作用范围。仅勾选 F.Cu 仍可在底层布线。需贯穿叠层限制时勾选所有受影响层。

- 可分别**禁止放置走线、过孔、焊盘、封装**或**禁止填充铜箔**。只禁止过孔时走线仍能穿过。

![禁止走线、禁止过孔、禁止覆铜](./assets/controls.svg)

- **名称**可供自定义规则引用，如 `A.intersectsArea('LIMIT')` 匹配名为 `LIMIT` 的区域。只需局部尺寸限制时取消无关禁布项。

- 按 **B** 在限制区周围重建铜箔。单个填充区的挖空只影响该区。运行 DRC 定位已有的禁布对象。
