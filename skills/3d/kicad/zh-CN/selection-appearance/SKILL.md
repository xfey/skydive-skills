---
name: kicad-selection-appearance
title: "选择筛选器、层可见性与预设"
description: "在密集区域选择指定类型的对象，保存和恢复常用显示组合。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "选择筛选器", "外观", "层预设", "视角"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 选择和选择筛选器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#selection"
  - title: "KiCad 9.0 · PCB 编辑器 · 图层控件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#图层控件"
  - title: "KiCad 9.0 · PCB 编辑器 · 图层预设"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#图层预设"
---

# 选择筛选器、层可见性与预设

在 PCB 编辑器右侧用**外观**控制显示，用下方的**选择筛选器**控制鼠标可选对象。

- 用**所有项目**清空或恢复类型。只启用焊盘即可选取封装内的焊盘。锁定项另有选择开关。

- **框选方向**决定选取范围。从左向右仅选完整包围的对象，从右向左也会选中相交的对象。

![完全包围、相交即选、活动层](./assets/controls.svg)

- 在**层**中单击行激活层，用可见性开关隐藏层。调暗或隐藏非活动层可分辨重叠图形。

- **预设**保存层与对象的可见性。**视角**保存缩放和位置，可用不同预设查看同一区域。
