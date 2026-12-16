---
name: kicad-via-stitching
title: "独立过孔、缝合阵列与网络归属"
description: "连接多层覆铜，使缝合过孔保持预期网络。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "独立过孔", "过孔缝合", "过孔围栏", "创建阵列"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 放置独立过孔"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#placing-free-vias"
  - title: "KiCad 9.0 · PCB 编辑器 · 编辑走线与过孔属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#track-and-via-properties"
  - title: "KiCad 9.0 · PCB 编辑器 · 阵列"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#creating-arrays"
---

# 独立过孔、缝合阵列与网络归属

在 PCB 编辑器选择**放置 → 放置过孔**，按 **⌘⇧X**（Windows/Linux 为 **Ctrl+Shift+X**）。无需先画走线即可放置独立过孔。

- **在铜箔上单击**可取得网络。放在走线上的过孔会形成结点，拖动时带动相连线段。

- 按 **E** 查看网络。独立过孔默认关闭网络自动更新，可在填充区变化时保留手动分配。

![独立过孔、缝合孔列、层间连接](./assets/controls.svg)

- 按 **⌘T**（Windows/Linux 为 **Ctrl+T**）使用**创建阵列**按给定节距复制。单行可形成过孔围栏，矩形阵列可覆盖一个区域。

- 按 **B** 重填。逐层检查热隔离间隙和孤岛。只有一层接触铜箔的过孔无法实现层间连接。
