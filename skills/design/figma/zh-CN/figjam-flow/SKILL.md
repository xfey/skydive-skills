---
name: figma-figjam-flow
title: "FigJam 的 Mermaid 导入与连接线路由"
description: "将 Mermaid 语法转为可编辑节点，调整连接线转折、标签和端点吸附。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [FigJam, Mermaid, 流程图, 连接线]
sources:
  - title: "Create diagrams and flows with connectors in FigJam"
    url: "https://help.figma.com/hc/en-us/articles/1500004414542-Create-diagrams-and-flows-with-connectors-in-FigJam"
  - title: "Organize your FigJam board with sections"
    url: "https://help.figma.com/hc/en-us/articles/4939765379351-Organize-your-FigJam-board-with-sections"
---

# FigJam 的 Mermaid 导入与连接线路由

FigJam 会将粘贴的 Mermaid.js 语法转换为可编辑形状与连接线。

- 点击白板，按 **Cmd+V**（Windows **Ctrl+V**）粘贴语法。**LR** 从左到右排布，花括号定义判断节点。

- `flowchart LR; A[起点] --> B{条件}; B -->|是| C[终点]; B -->|否| D[操作]; D --> C;`

- 按 **X** 或 **Shift+L** 选折线，按 **L** 选直线。在形状间拖动使两端吸附，按 **Esc** 退出。

![判断节点分出两条路径，共用同一终点](./assets/figjam-flow.svg)

- 选连接线，使用浮动栏文字控件添加分支标签。沿线拖动标签避开转折处。

- 拖动蓝色端点切换吸附边。移动时按住 **Cmd**（Windows **Ctrl**）可临时取消边缘吸附。按 **Shift+S** 框成分区即可整体移动。
