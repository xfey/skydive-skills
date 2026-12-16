---
name: rhino-subd-edge-loops
title: "插入边缘、滑动与斜角支撑回路"
description: "以比例或绝对偏移放置新回路并调整边缘间距。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["InsertEdge", "Slide", "Bevel", "插入边缘", "滑动", "斜角"]
sources:
  - title: "McNeel · Rhino 8 · InsertEdge"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/insertedge.htm"
  - title: "McNeel · Rhino 8 · Slide"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/slide.htm"
  - title: "McNeel · Rhino 8 · Bevel"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/bevel.htm"
  - title: "McNeel · Rhino 8 · Crease"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/crease.htm"
---

# 插入边缘、滑动与斜角支撑回路

细分物件与网格的回路沿相连边延续，环状选择则跨过四边面取对边。

- 在**细分物件 → 插入边缘** `_InsertEdge` 中，**回路**在旁边插边，**两侧**在两边各插一排，**环状**跨环插边。用**范围**限制区段。

- **比例** 0.5 取各横边的中点，**绝对**按同一模型距离偏移，短边会限制可用距离。

![插入边缘、滑动与斜角支撑回路 · 插入边缘 / 滑动 / 斜角](./assets/controls.svg)

- 用**编辑工具 → 滑动** `_Slide` 沿相邻边重排已有顶点。双击边选取回路，箭头表示输入数值的正向。

- **斜角** `_Bevel` 用面带替代棱边。圆滑过渡需增加**分段数**。**平直**为 0 时最圆，1 为平直。用**保留锐边**控制原细分锐边。
