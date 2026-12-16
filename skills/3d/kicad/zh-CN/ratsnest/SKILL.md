---
name: kicad-ratsnest
title: "飞线可见性与网络颜色"
description: "按网络、层或封装单独显示未布线连接，保持连接关系不变。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "飞线", "网络颜色", "局部飞线", "高亮网络"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 网络和网络类控件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#网络和网络类控件"
  - title: "KiCad 9.0 · PCB 编辑器 · 网络高亮"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#net-highlighting"
  - title: "KiCad 9.0 · PCB 编辑器 · 左侧工具栏显示控件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#左侧工具栏显示控件"
---

# 飞线可见性与网络颜色

在 PCB 编辑器的**外观 → 网络**中切换网络及网络类旁的可见性。左侧工具栏可整体开关飞线。

- **所有层**包含隐藏层端点，**可见层**仅显示可见对象间的飞线。因此画布上没有飞线也可能存在未布线网络。

- 关闭全局显示后，用**局部飞线**单独显示封装的连线。再次单击同一封装可隐藏这些飞线。

![全部连接、局部飞线、高亮网络](./assets/controls.svg)

- 用**色块**设置网络或网络类颜色。显示选项可让颜色仅作用于飞线，或同时作用于走线、焊盘、过孔和填充。

- 按**反引号键**高亮光标下的铜箔网络。按 **~** 清除，用 DRC 未连接列表区分隐藏的飞线与已完成的布线。
