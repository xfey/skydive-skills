---
name: kicad-pin-helpers
title: "引脚助手、标签转换与位置交换"
description: "同时引出多个引脚并调整标签位置，无需重画连线。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "引脚助手", "更改为", "交换", "网络标签"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 引脚助手"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#pin_helpers"
  - title: "KiCad 9.0 · 原理图编辑器 · 转换对象类型"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#change-to"
  - title: "KiCad 9.0 · 原理图编辑器 · 交换对象"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#swapping_objects"
---

# 引脚助手、标签转换与位置交换

在原理图编辑器选择单独的符号或图纸引脚，右键打开**引脚助手**。若总是选中整个符号，在编辑选项中关闭单击引脚选中符号的设置。

- **连线**同时从所有选中引脚引出连线。移动光标调整引出距离。**没有连接**将所选引脚标为有意悬空。

- **网络标签**使用各引脚名称。选择全局标签会在工程内连接同名网络。放置前检查是否有重名引脚。

![选取引脚、并排引出、交换标签](./assets/controls.svg)

- 在右键菜单使用**更改为**切换标签作用域。将普通文字转换为标签并接上锚点后才有电气连接。

- 9.0 按 **⌥S**（Windows/Linux 为 **Alt+S**）交换两个选中对象的位置和方向。交换标签可能改变连接，完成后高亮网络查看结果。
