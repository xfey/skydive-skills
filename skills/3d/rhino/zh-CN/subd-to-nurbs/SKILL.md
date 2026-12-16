---
name: rhino-subd-to-nurbs
title: "转为 NURBS 的面封装与星点连续性"
description: "细分转曲面时控制面片数量与星点附近的连续性。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["ToNURBS", "Zebra", "细分物件", "面封装", "星点"]
sources:
  - title: "McNeel · Rhino 8 · ToNURBS"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/tonurbs.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/zebra.htm"
---

# 转为 NURBS 的面封装与星点连续性

在指令行运行**创建 NURBS 曲面** `_ToNURBS`，选择细分物件。**删除输入物件=否**可同时保留细分原件和转换的多重曲面。

- 在**面 → 封装**中，相容的矩形四边面网格会组成大曲面。**显示面封装**以颜色标组。**不封装**则每个四边面单独生成曲面。

- 内部顶点相连的边数不为四时即为星点。**星点**选项控制转换后局部曲面对原形的逼近程度。

![转为 NURBS 的面封装与星点连续性 · 不封装 / 封装 / 五价星点](./assets/controls.svg)

- **G0** 最贴近原形，**G1** 以部分贴合度换正切，**G1x** 尽量限制法线偏差，**G1xx** 增加双重节点与控制点来改善条纹。

- **G2** 强制曲率连续，星点附近可能鼓出或凹陷。用**斑马纹** `_Zebra` 比较各设置在星点周围的表现。
