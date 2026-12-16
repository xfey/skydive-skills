---
name: gimp-selection-modes
title: "选区运算与固定几何尺寸"
description: "组合矩形和椭圆，控制尺寸、起点与比例。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["矩形选择", "椭圆选择", "固定比例", "交集", "选区路径"]
sources:
  - title: "GIMP 3.0 — Rectangle Selection"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-rect-select.html"
  - title: "GIMP 3.0 — Ellipse Selection"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-ellipse-select.html"
  - title: "GIMP 3.0 — Selection Tools"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tools-selection.html"
---

# 选区运算与固定几何尺寸

按下鼠标前的修饰键决定选区运算，开始拖动后按键则改变几何形状。

`工具 > 选择工具 > 矩形选择`，快捷键 **R**

1. 按 **E** 切换到椭圆选择。在工具选项中固定 **3:2** 等比例或指定像素尺寸。
2. 先用替换模式。下次拖动前按住 **Shift** 可添加区域。
3. 拖动前按 **Cmd**（Windows/Linux 为 **Ctrl**）可减去区域，再加 **Shift** 只保留交集。

![添加 · 减去 · 相交](./assets/diagram.svg)

4. 重新起拖后按住 **Shift** 约束比例，或按 **Cmd**（Windows/Linux 为 **Ctrl**）从中心扩展。
5. 按 **Enter** 前可精调位置和尺寸数值。若按键时机难掌握，可直接点模式按钮。
