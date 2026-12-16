---
name: blender-geometry-nodes-tapered-cable
title: "曲线转换为网格的轮廓缩放与样条线衰减"
description: "将沿样条线的长度比例映射到缩放输入，分别控制轴向与径向分辨率。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "曲线转换为网格", "样条线参数", "浮点曲线"]
sources:
  - title: "Blender 4.5 · 曲线 转为 网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/curve/operations/curve_to_mesh.html"
  - title: "Blender 4.5 · 样条线参数"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/curve/read/spline_parameter.html"
  - title: "Blender 4.5 · 浮点曲线"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/utilities/math/float_curve.html"
---

# 曲线转换为网格的轮廓缩放与样条线衰减

使用圆形轮廓时，扫掠半径等于轮廓半径乘缩放。10 mm 轮廓乘 0.3 得 3 mm。

- 选曲线，点 **几何节点 → 新建**，按 **Shift+A** 在组输入和组输出之间加 **曲线 转换为 网格**，路径接 **曲线**。

- 将 **曲线圆环** 接到 **轮廓曲线**，设 **分辨率 12、半径 0.01 m**，勾选 **填充封盖**。未接轮廓时只生成边。

- 添加 **样条线参数**，系数接 **映射范围** 的值，设置 **0…1 → 1…0.3**。

![扫掠输入 · 浮点曲线 · 缩放 · 轮廓曲线](./assets/setup-net.svg)

- 4.5 和 5.0 都将结果接到 **曲线 转换为 网格 → 缩放**。非线性变径可在中间插入 **浮点曲线**，结果接值，系数留 1。

- 交换输出上下限即可反向变径。每条样条线的系数都从零开始，连续变径前要先连接断开的线段。

- 弯曲处沿长度方向折线明显就增加路径分辨率。截面轮廓有棱角则提高圆环分辨率。

![沿样条线的半径 · 起点 · 10 mm · 末端 · 3 mm](./assets/result-taper.svg)
