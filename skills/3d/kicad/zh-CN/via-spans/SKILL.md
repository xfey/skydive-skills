---
name: kicad-via-spans
title: "通孔、盲孔、埋孔与微孔跨层"
description: "选择换层方式并设置孔径和焊环尺寸。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "通孔", "盲孔", "埋孔", "微孔"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 放置过孔"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#placing-vias"
  - title: "KiCad 9.0 · PCB 编辑器 · 层对"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#layer_pairs"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑走线与过孔属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#track-and-via-properties"
---

# 通孔、盲孔、埋孔与微孔跨层

用 **X** 布线时按 **V** 预览通孔，目标为**布线 → 设置层对**中的另一层。单击放置后继续走线。

- **通孔**贯穿整板，即使走线在内层结束。可使用工具栏过孔尺寸或网络类设置。

- 按 **⌥⇧V**（Windows/Linux 为 **Alt+Shift+V**）放置盲孔或埋孔。一端在外层为盲孔，两端均在内层为埋孔。

![通孔、盲孔、埋孔](./assets/controls.svg)

- 布线中按 **⌘V**（Windows/Linux 为 **Ctrl+V**）放置微孔。选择工艺支持的积层层对，并核对微孔外径和孔径限制。

- 指向过孔按 **E** 查看类型与起止层。导出钻孔前依据板厂叠层核对实际跨度和焊环。
