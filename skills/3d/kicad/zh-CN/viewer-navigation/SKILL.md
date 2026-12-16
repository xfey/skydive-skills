---
name: kicad-viewer-navigation
title: "三维导航、层显示与翻转视图"
description: "在不改变器件布局的情况下查看电路板两面。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["3D 查看器", "翻转电路板", "旋转视角", "外观", "层可见性"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 浏览 3D 视图"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#浏览_3d_视图"
  - title: "KiCad 9.0 · PCB 编辑器 · 外观管理器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#appearance_manager"
  - title: "KiCad 9.0 · PCB 编辑器 · 图层控件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#图层控件"
---

# 三维导航、层显示与翻转视图

在 PCB 编辑器按 **⌥3**（Windows/Linux 为 **Alt+3**）打开**视图 → 3D 查看器**。按住鼠标左键拖动旋转视角，滚轮缩放。

- 按**空格**将旋转中心置于光标处。将中心放在器件上，放大检查安装面。

- **外观**可单独切换铜层、阻焊、丝印及模型类别。隐藏贴片或通孔器件本体可查看被遮挡的焊盘。

![正面视图、隐藏模型、背面视图](./assets/controls.svg)

- 在 3D 查看器按 **F** 翻转视图。在 PCB 编辑器使用**视图 → 翻转电路板**镜像显示，活动层仍在最前面。

- 在 PCB 编辑器**指向封装按 F** 会将实际器件移到另一面。只需读取底层标记时使用视图命令。
