---
name: kicad-sheet-pins
title: "复用层次图纸与同步图纸引脚"
description: "将子图纸标签接到父图纸引脚，区分共享文件与独立实例。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "层次图纸", "图纸引脚", "同步图纸引脚", "子图纸"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 在设计中添加原理图"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#drawing-hierarchical-sheets"
  - title: "KiCad 9.0 · 原理图编辑器 · 层次原理图引脚"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#hierarchical-sheet-pins"
  - title: "KiCad 9.0 · 原理图编辑器 · 同步图纸引脚"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#syncing-sheet-pins"
  - title: "KiCad 8.0 · 原理图编辑器 · 层次原理图引脚"
    url: "https://docs.kicad.org/8.0/zh/eeschema/eeschema.html#hierarchical-sheet-pins"
---

# 复用层次图纸与同步图纸引脚

在原理图编辑器按 **S** 使用**放置 → 绘制层次图纸**。单击两个对角点，设置图纸名称和原理图文件名。

- **文件名**指定共享电路。用不同图纸名称引用同一文件会生成独立路径和位号。修改子图纸电路会影响所有实例。

- 进入子图纸按 **H** 创建层次标签。返回父图纸，右键单击图纸符号并选择**同步图纸引脚**。

![子图纸标签、同名图纸引脚、两个独立实例](./assets/controls.svg)

- 用**添加图纸引脚**从未匹配标签生成引脚，将其放在图纸符号边缘并接线。反向操作可根据引脚补建标签。

- **KiCad 9** 的同步修改立即生效，可用撤销恢复。**8.0** 中需从子图纸导入图纸引脚并单独清理无用引脚。
