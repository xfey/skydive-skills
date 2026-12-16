---
name: blender-geometry-nodes-scatter
title: "几何节点散布与道路避让"
description: "顶点权重乘距离衰减，让泊松盘散布的石块避开道路。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "实例化于点上", "泊松盘", "几何接近", "顶点组"]
sources:
  - title: "Blender 4.5 · 分布点于面上"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/point/distribute_points_on_faces.html"
  - title: "Blender 4.5 · 实例化于点上"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/instances/instance_on_points.html"
  - title: "Blender 4.5 · 几何接近"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/sample/geometry_proximity.html"
  - title: "Blender 4.5 · 已命名属性"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/read/named_attribute.html"
  - title: "CG Cookie · Geometry Nodes proximity effect"
    url: "https://www.youtube.com/watch?v=Zvi8wFpekGM"
---

# 几何节点散布与道路避让

准备细分地形、贴地的道路网格和原点位于底部的石块。给地形应用缩放。

1. 在地形绘制名为 **Rocks** 的顶点组。几何节点点 **新建**，用 **Shift+A** 添加 **分布点于面上**，组输入的几何数据接网格。
2. 选 **泊松盘**，**距离最小值 0.4 m、密度最大值 12**。**已命名属性** 选浮点，输入 **Rocks**，接到 **运算 → 相乘** 第一项。
3. 道路用 **物体信息**，选 **相对**，关闭 **作为实例**。几何数据接 **几何接近**（面），距离接开启钳制的 **映射范围**，将 **0.3…1.2 m** 映到 **0…1**。

![密度遮罩 · 距离 · 衰减 · 密度系数](./assets/setup-net.svg)

4. 映射结果接相乘第二项，乘积送到 **密度系数**。权重边缘粗糙时增加地形顶点。
5. 把 **点** 和 **旋转** 分别接到 **实例化于点上** 的同名输入。第二个 **物体信息** 选择石块，打开 **作为实例**，接到实例输入。
6. 用 **合并几何** 合并实例与原地形，再接 **组输出**。大石块侵入道路时加大零密度区，因为避让距离量到的是实例原点。

![道路避让 · 均匀散布 · 权重 × 距离](./assets/result-scatter.svg)
