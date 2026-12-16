---
name: blender-geometry-nodes-surface-sampling
title: "表面采样、射线命中与编号查找"
description: "按最近表面、指定射线或对应元素编号在网格间传递场值。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "采样最近的表面", "光线投射", "采样编号"]
sources:
  - title: "Blender 4.5 · 采样最近的表面"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/mesh/sample/sample_nearest_surface.html"
  - title: "Blender 4.5 · 光线投射"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/sample/raycast.html"
  - title: "Blender 4.5 · 采样编号"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/sample/sample_index.html"
---

# 表面采样、射线命中与编号查找

源几何提供数值，接收几何提供场求值的位置。

- 几何节点按 **Shift+A** 添加 **物体信息**，源网格用 **相对** 空间，关闭 **作为实例**。接收网格经过 **存储已命名属性**。

- 按距离取值用 **采样最近的表面**。源几何接网格，源场接值，**采样位置** 使用接收网格的位置。

- 匹配数据类型，采样结果接存储节点的值。面内插值让点数据平滑过渡，跨窄缝时可能取到错误一侧。

![三种查找规则](./assets/controls.svg)

- 单向投射用 **光线投射**，源网格作目标几何。设 **光线方向** 和 **射线长度**，将 **是否命中** 接存储节点的选择以排除未命中点。

- 拓扑对应时用 **采样编号**，指定源域，接收端 **编号** 接编号输入。即使数量相同，重新排序也会破坏对应关系。
