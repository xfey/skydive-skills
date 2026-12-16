---
name: blender-geometry-nodes-scatter
title: "几何节点的泊松盘密度、顶点权重与距离遮罩"
description: "将绘制的顶点权重乘以到目标网格的距离衰减，控制实例密度。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# 几何节点的泊松盘密度、顶点权重与距离遮罩

距离最小值限制点间距，密度系数决定哪些位置能保留点。

- 在散布网格创建顶点组。点 **几何节点 → 新建**，按 **Shift+A** 添加 **分布点于面上**，输入几何数据接网格。

- 选 **泊松盘**，试 **距离最小值 0.4 m、密度最大值 12**（每平方米）。**已命名属性** 选浮点，名称与顶点组完全一致。

- 排除区域用 **物体信息 → 相对** 读取，关闭 **作为实例**。几何数据接 **几何接近 → 面**，距离送入启用钳制的 **映射范围**，将 **0.3…1.2 m** 映到 **0…1**。

![密度遮罩 · 距离 · 衰减 · 密度系数](./assets/setup-net.svg)

- 用 **运算 → 相乘** 把映射结果乘以顶点组属性，接 **密度系数**。提高网格分辨率能细化绘制边界。

- 点和旋转接 **实例化于点上**。用第二个 **物体信息** 读取实例源，启用 **作为实例** 后接实例输入。

- 用 **合并几何 → 组输出** 保留网格和实例。距离按点计算，零值带可再加一个实例半径以免越界。

![排除区域 · 均匀散布 · 权重 × 距离](./assets/result-scatter.svg)
