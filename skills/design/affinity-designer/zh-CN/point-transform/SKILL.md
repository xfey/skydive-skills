---
name: affinity-designer-point-transform
title: "围绕吸附原点进行点变换"
description: "围绕固定点同时缩放和旋转，使源节点与目标点重合。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["变换原点", "缩放", "旋转", "点变换工具"]
sources:
  - title: "Affinity Designer 2 · 点变换工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_pointTransform.html"
  - title: "Affinity Designer 2 · 变换对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/transform.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 围绕吸附原点进行点变换

围绕固定点同时缩放和旋转，使源节点与目标点重合。

1. 用**点变换工具 (F)** 选中图稿。将变换原点拖到需要固定的位置，可放在另一对象的节点或轮廓上。

2. 启用**对齐到选定曲线的节点**以匹配坐标，或用**吸附到选定曲线的几何**直接落在路径上。文本可用**文本基线模式**显示参考线。

![围绕吸附原点进行点变换 · 变换原点 · 缩放 · 旋转](./assets/controls.svg)

3. 将源对象的第二个节点拖向目标。原点到节点的虚线半径控制缩放，夹角变化控制旋转。半径加倍即缩放到 **200%**。

4. 拖动时在**变换**面板读取 **ΔX**、**ΔY**、**S** 和 **ΔR**。按住 **Shift** 仅缩放，按住 **⌘**（**Ctrl**）仅旋转。轴测绘制时先激活目标网格平面，点变换将沿该平面进行。
