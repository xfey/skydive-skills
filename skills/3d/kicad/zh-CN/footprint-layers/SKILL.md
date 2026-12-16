---
name: kicad-footprint-layers
title: "封装外框、制造层与丝印图形"
description: "区分封装的布局间距、器件本体尺寸和实际印刷标记。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "元件外框", "制造层", "丝印层", "封装检查器"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 封装图形与文本"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#fp-graphical-objects"
  - title: "KiCad 9.0 · PCB 编辑器 · 检查封装"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#checking-footprints"
  - title: "KiCad 9.0 · PCB 编辑器 · 板层"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#板层"
---

# 封装外框、制造层与丝印图形

在封装编辑器的**外观**面板选定活动层，再绘制直线、矩形或圆弧。按 **E** 可修改已有图形的层和线宽。

- **F.CrtYd** 表示元件外框，涵盖突出部位及所需装配空间。端点相接形成闭合外框，供 DRC 检查。

- **F.Fab** 表示实际本体及方向。可添加倒角或一脚标记和位号，用于装配图。

![元件外框、本体轮廓、丝印标记](./assets/controls.svg)

- **F.SilkS** 承载实际丝印。在裸露焊盘处断开线条，装配后仍应能看到方向标记。

- 用**封装检查器**定位无效外框。在 PCB 上按 **F** 翻转封装，同时切换对应的顶层与底层。
