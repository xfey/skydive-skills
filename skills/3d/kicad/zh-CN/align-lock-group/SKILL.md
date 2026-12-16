---
name: kicad-align-lock-group
title: "布局对齐、分组与锁定"
description: "相对固定基准排列对象并保持布局关系。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "对齐", "分布", "分组", "锁定"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 锁定"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#locking"
  - title: "KiCad 9.0 · PCB 编辑器 · 分组"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#groups"
  - title: "KiCad 9.0 · PCB 编辑器 · 对齐对象"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#aligning_objects"
  - title: "KiCad 9.0 · PCB 编辑器 · 分布对象"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#distributing_objects"
---

# 布局对齐、分组与锁定

在电路板上多选对象，右键选择**对齐/分布**。将光标放在选区内作为对齐基准的对象上。

- **对齐**仅沿一个轴移动。若光标在选区外，以边缘对象为基准，例如左对齐使用最左侧对象。

- **分布**固定最外侧两个对象，按现有顺序在中间均匀排列其余对象。

![初始位置、边缘对齐、均匀分布](./assets/controls.svg)

- **分组 → 组合项目**让选区整体移动或旋转。右键选择**进入组合**编辑成员，按 **Esc** 退出。

- 按 **L** 切换锁定。在选择筛选器禁用锁定项可避免框选时选中它们。解锁前先恢复选择。
