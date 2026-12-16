---
name: rhino-curve-construction
title: "控制点曲线、内插曲线与阶数"
description: "决定输入点是控制多边形顶点，还是曲线必须通过的位置。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Curve", "InterpCrv", "PointsOn", "控制点", "内插点"]
sources:
  - title: "McNeel · Rhino 8 · Curve"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/curve.htm"
  - title: "McNeel · Rhino 8 · PointsOn"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/pointson.htm"
---

# 控制点曲线、内插曲线与阶数

**曲线 → 自由造型**中两种给点方式产生不同的编辑结构。

- **控制点** `_Curve` 逐点建立控制多边形。普通夹紧的开放曲线以首尾两段控制多边形的方向为端点切向。

- **内插点** `_InterpCrv` 使曲线经过输入点。设**阶数=3**、**适用细分=否**后，用**起点正切**或**终点正切**限制端部方向。

![控制点曲线、内插曲线与阶数 · 控制点 / 内插点](./assets/controls.svg)

- `_Curve` 的**阶数**取 1 为直线段，2 为二次，3 为三次，5 为五次。p 阶至少需 p + 1 个控制点，阶数越高，影响同一跨距的相邻点越多。

- 内插时**节点 → 均匀**使用等参数间隔，**弦长**按点间距离分配，**弦长平方根**减弱间距差异。用**打开控制点** `_PointsOn` 编辑结果的控制多边形。
