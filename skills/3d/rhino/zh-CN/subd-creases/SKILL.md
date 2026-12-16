---
name: rhino-subd-creases
title: "细分软锐边权重与硬锐边"
description: "沿边链调整锐度，在软锐边处保留连续过渡。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Crease", "RemoveCrease", "SubDCrease", "SelSubDEdges", "ShowEdges", "细分物件", "软锐边", "权重"]
sources:
  - title: "McNeel · Rhino 8 · Crease"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/crease.htm"
  - title: "McNeel · Rhino 8 · SubDDisplayToggle"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/subddisplaytoggle.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/showedges.htm"
---

# 细分软锐边权重与硬锐边

通过**细分物件 → 编辑工具**调整锐度，无需改变支撑回路数量。

- **硬锐边** `_Crease` 使所选边或顶点变尖。**移除锐边** `_RemoveCrease` 恢复平滑，也可清除权重。

- Rhino 8 用**软锐边** `_SubDCrease` 选取边链，输入 0 至 100。点权重标签可局部改值，**约束权重**将同一值应用到整个选集。

![细分软锐边权重与硬锐边 · 0% / 100% · 软锐边 / 硬锐边](./assets/controls.svg)

- 即使 100% 也仍为软锐边，保持正切与曲率连续。用**全部锐边**转成硬锐边，按 Tab 在平滑显示中比较。

- 用**选取细分边缘** `_SelSubDEdges` 的权重选项重新选取加权边。**显示边缘** `_ShowEdges` 可高亮软锐边。
