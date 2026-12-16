---
name: affinity-designer-node-handles
title: "节点类型与手柄控制"
description: "切换切线连续性，并在删除节点时选择曲线拟合方式。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["锐化", "平滑化", "智能节点", "节点工具"]
sources:
  - title: "Affinity Designer 2 · 编辑曲线和形状"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/CurvesShapes/edit_linesAndShapes.html"
  - title: "Affinity Designer 2 · 节点工具"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Tools/tools_node.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 节点类型与手柄控制

切换切线连续性，并在删除节点时选择曲线拟合方式。

1. 用**节点工具 (A)** 选择节点。在**转换**中选择**锐化**以独立控制方向，选**平滑化**让切线共线，选**智能节点**随相邻节点移动自动拟合。

2. 按 **⌥**（**Alt**）单击节点使其变尖，同样操作用于区段则将其拉直。直接拖动区段可使它弯曲，单击则在该处插入节点。

![节点类型与手柄控制 · 锐化 · 平滑化 · 智能节点](./assets/controls.svg)

3. 拖动手柄时按住 **Shift** 约束方向。若要移动节点而固定两个手柄端点，在 Mac 上按住 **Control**（Windows 同时按住鼠标左右键）。

4. 按 **Delete**（**Backspace**）删除所选节点并保持其余手柄位置。用 **⌥Delete**（**Alt+Backspace**）则重新拟合相邻曲线，使连接更平顺。
