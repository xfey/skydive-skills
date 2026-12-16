---
name: blender-geometry-nodes-repeat-zone
title: "几何节点重复区的迭代与累积"
description: "在迭代间传递几何与数值，分别保存当前结果和累积副本。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "重复区", "迭代", "合并几何"]
sources:
  - title: "Blender 4.5 · 重复区"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/utilities/repeat_zone.html"
  - title: "Blender 4.5 · 变换几何体"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/operations/transform_geometry.html"
---

# 几何节点重复区的迭代与累积

重复区在一次求值内循环，每次节点树重新求值都从初始插口开始。

- 在几何节点编辑器按 **Shift+A** 搜索 **重复区**，几何数据接 **重复输入**，**重复输出** 接组输出。

- 设迭代次数为 N。区内 **迭代** 编号从 0 到 N−1，次数为零时返回初始值。

- 在成对几何插口间放 **变换几何体**。若仅沿 X 每次平移 **0.1 m**，五次后总位移为 **0.5 m**。

![分离两个循环项](./assets/controls.svg)

- 要保留历次副本，从空白插口增加第二个几何项。第一项只传变换后的当前结果，第二项用 **合并几何** 合并上次累积值与本次结果。

- 累积项初始为空得到 N 份，初始含原件得到 N+1 份。若把整个累积结果变换后再与自身合并，每轮都会翻倍。
