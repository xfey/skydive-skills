---
name: blender-geometry-nodes-instance-realization
title: "集合实例的编号选择与实现深度"
description: "按点选择集合成员，只将需要编辑的实例层级转为真实几何。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "集合信息", "选择实例", "实现实例"]
sources:
  - title: "Blender 4.5 · 集合信息"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/input/scene/collection_info.html"
  - title: "Blender 4.5 · 实例化于点上"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/instances/instance_on_points.html"
  - title: "Blender 4.5 · 实现实例"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/instances/realize_instances.html"
---

# 集合实例的编号选择与实现深度

实例可逐点改变变换并共享网格。实现操作在求值树内展开副本，供下游节点编辑。

- 在几何节点按 **Shift+A** 添加 **集合信息**，指定源集合并打开 **分离子级**。**重置子级** 可清除源变换，按点原点放置。

- 集合结果接 **实例化于点上 → 实例**，网格或点云接 **点**。勾选 **选择实例** 后每点只取一个成员。

- N 个候选项用 **随机值 → 整数**，范围 **0…N−1**，接 **实例编号**。使用稳定 ID 可在点顺序改变后保留选择。

![从共享源到网格编辑](./assets/controls.svg)

- 在 **实现实例** 前逐实例旋转缩放，需要 **按间距合并** 等网格运算时再实现。过早展开会让内存随副本数增长。

- 关闭 **实现全部**，设 **深度 1** 仅展开顶层，**选择** 可进一步限制实例。将修改器应用到物体是另一项操作。
