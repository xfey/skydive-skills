---
name: rhino-shrinkwrap-mesh
title: "收缩包裹分辨率、偏移与水密网格"
description: "把破碎几何包裹为可打印网格，控制细节损失。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ShrinkWrap", "ShowEdges", "QuadRemesh", "水密网格", "3D 打印"]
sources:
  - title: "McNeel · Rhino 8 · ShrinkWrap"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/shrinkwrap.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/showedges.htm"
  - title: "McNeel · Rhino 8 · QuadReMesh"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/quadremesh.htm"
---

# 收缩包裹分辨率、偏移与水密网格

Rhino 8 **网格 → 收缩包裹** `_ShrinkWrap` 为曲面、网格、细分物件或点生成外包网格。紧邻的独立部分可能融合。

- 减小**目标边缘长度**以保留小孔与薄壁。用**预览、绘制网格线、隐藏输入物件**观察采样边界。

- 正**偏移**按模型距离向外扩张，负值向内收缩。**填补输入物件中的洞**在包裹前补洞，也可能封住设计开口。

![收缩包裹分辨率、偏移与水密网格 · 输入 / 收缩包裹 / 四边面重构](./assets/controls.svg)

- **平滑迭代**减弱表面起伏。提高**多边形优化**可减少三角面，但边长差异增大。点云可用**使顶点和点向外膨胀**包裹采样点。

- 用**显示边缘** `_ShowEdges` 查看外露与非流形边缘。封闭打印网格可保留三角面。需要规则回路时再用**以四边面重构网格** `_QuadRemesh`。
