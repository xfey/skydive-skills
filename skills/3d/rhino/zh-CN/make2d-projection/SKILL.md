---
name: rhino-make2d-projection
title: "建立 2D 图面、线条分类与对位"
description: "生成当前视图或四视图矢量线稿，分层管理可见线、隐藏线与正切边缘。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Make2D", "Intersect", "视图", "第三角 · 美国", "第一角 · 欧洲"]
sources:
  - title: "McNeel · Rhino 8 · Make2D"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/make2d.htm"
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · clippingplane"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/clippingplane.htm"
---

# 建立 2D 图面、线条分类与对位

**出图 → 建立 2D 图面** `_Make2D` 将选取的几何转换为平面曲线。可在选项中指定标准视图或已命名视图。

- **投影 → 视图**按单一视角输出到世界顶视平面。**工作平面**以当前工作平面的俯视方向投影，曲线落在该平面上。

- 四视图用**第三角投影**（美国，顶视在前视上方，含右视）或**第一角投影**（欧洲，顶视在前视下方，含左视）。两者按世界坐标正投影。

![建立 2D 图面、线条分类与对位 · 视图 / 第三角 · 美国 / 第一角 · 欧洲](./assets/controls.svg)

- 指定父图层，按需启用**保留来源图层名称、隐藏线、正切边缘、截平面交线**。物件属性选**以输出的图层**时，各类线随目标图层样式。

- 物件互穿时先用**交集** `_Intersect` 生成交线并纳入选集。**与上次结果匹配**可让相容的重复投影对位叠合。
