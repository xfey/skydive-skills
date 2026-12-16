---
name: kicad-net-labels
title: "局部、全局与层次标签的作用域"
description: "控制同名网络在图纸和重复实例之间的连接范围。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "局部标签", "全局标签", "层次标签", "网络名"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 标签"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#labels"
  - title: "KiCad 9.0 · 原理图编辑器 · 添加和编辑标签"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#添加和编辑标签"
  - title: "KiCad 9.0 · 原理图编辑器 · 标签概述"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#hierarchical-labels"
---

# 局部、全局与层次标签的作用域

在原理图编辑器的**放置**菜单选择标签类型。将标签锚点放到连线上，按 **E** 编辑文字和形状。

- 按 **L** 放置局部网络标签。同一图纸实例内的同名标签相连。同一文件的两个实例可以各有独立的 `OUT`。

- 按 **⌘L**（Windows/Linux 为 **Ctrl+L**）放置全局标签。整个层次结构中同名的全局标签相连，包括重复图纸。

![局部作用域、全局网络、父图纸引脚](./assets/controls.svg)

- 按 **H** 放置层次标签，通过父图纸中图纸符号上的同名引脚引出。父图纸的连线决定哪些实例相连。

- 在**原理图配置 → 格式**启用**显示图纸间参考**，全局标签旁的页码可跳转到其他同名标签。名称冲突时依次优先采用全局标签、电源符号、局部标签、层次标签和图纸引脚。
