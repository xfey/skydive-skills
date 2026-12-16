---
name: blender-geometry-nodes-tapered-cable
title: "几何节点生成变径线缆"
description: "用样条线位置控制圆形截面，让线缆逐渐变细并保留可编辑路径。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "曲线转换为网格", "样条线参数", "线缆"]
sources:
  - title: "Blender 4.5 · 曲线 转为 网格"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/curve/operations/curve_to_mesh.html"
  - title: "Blender 4.5 · 设置曲线半径"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/curve/write/set_curve_radius.html"
---

# 几何节点生成变径线缆

从一条缩放为 1 的开放贝塞尔曲线开始。轮廓半径 10 毫米，末端倍率 0.3，尖端半径就是 3 毫米。

1. 几何节点点 **新建**。用 **Shift+A** 在 **组输入** 与 **曲线 转换为 网格** 之间加入 **设置曲线半径**，网格接 **组输出**。
2. 将 **曲线圆环** 接到 **轮廓曲线**，设 **分辨率 12、半径 0.01 m**，勾选 **填充封盖**。未接轮廓时只生成边。
3. 添加 **样条线参数**，系数接 **映射范围** 的值，设置 **0…1 → 1…0.3**。

![扫掠输入 · 半径 · 曲线 转换为 网格 · 曲线 转换为 网格](./assets/setup-net.svg)

4. 把结果接入 **设置曲线半径 · 半径**，保留 **曲线 转换为 网格** 的默认缩放，避免重复变径。
5. 交换输出上下限即可反向变径。每条样条线的系数都从零开始，连续变径前要先连接断开的线段。
6. 弯曲处沿长度方向折线明显就增加路径分辨率。截面轮廓有棱角则提高圆环分辨率。

![沿样条线的半径 · 起点 · 10 mm · 末端 · 3 mm](./assets/result-taper.svg)
