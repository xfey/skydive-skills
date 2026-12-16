---
name: kicad-cross-probing
title: "交叉探测、网络高亮与导航"
description: "在同一工程的图纸、符号引脚和 PCB 铜箔间追踪信号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "交叉探测", "高亮网络", "网络导航", "搜索"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 网络导航"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#net_navigator"
  - title: "KiCad 9.0 · 原理图编辑器 · 从 PCB 上交叉探测"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#从_pcb_上交叉探测"
  - title: "KiCad 9.0 · PCB 编辑器 · 从原理图交叉探测"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#从原理图交叉探测"
---

# 交叉探测、网络高亮与导航

从 **KiCad 工程管理器**打开两个编辑器。在原理图编辑器中选择符号或引脚，定位 PCB 上对应的封装或焊盘。

- **交叉探测**也可从电路板返回原理图。在编辑器偏好设置中调整选择同步、居中和缩放，以控制另一视图的移动。

- 将光标移到连线或焊盘上按反引号键，**高亮网络**会联动两个编辑器。使用该工具单击空白处可清除高亮。

![符号引脚、命名网络、电路板焊盘](./assets/controls.svg)

- 原理图中的**视图 → 面板 → 网络导航**列出高亮网络的出现位置。选择条目可在不同图纸间跳转。

- 按 **⌘G**（Windows/Linux 为 **Ctrl+G**）打开**搜索**定位位号或标签。文字相同不能证明电气连通。
