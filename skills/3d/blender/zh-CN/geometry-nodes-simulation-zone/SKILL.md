---
name: blender-geometry-nodes-simulation-zone
title: "几何节点模拟区的状态、增量时间与烘焙"
description: "初始化跨帧几何状态，按时间步更新位置，烘焙后支持非顺序渲染。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["几何节点", "模拟区", "增量时间", "烘焙"]
sources:
  - title: "Blender 4.5 · 模拟区"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/simulation/simulation_zone.html"
  - title: "Blender 4.5 · 烘焙"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/baking.html"
  - title: "Blender 4.5 · 设置位置"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/geometry_nodes/geometry/write/set_position.html"
---

# 几何节点模拟区的状态、增量时间与烘焙

模拟区把上一步输出传到下一时间步，需使用修改器节点组。

- 在 **几何节点** 按 **Shift+A** 搜 **模拟区**，几何数据依次经过 **模拟输入 → 设置位置 → 模拟输出** 后接组输出。

- 状态输入只初始化一次。每步都要读取的动画参数从区外直接接入区内节点。需保留的值通过空白状态插口添加。

- 用 **矢量运算 → 缩放** 将速度乘 **增量时间**，接 **设置位置 → 偏移**。24 帧/秒下，2.4 m/s 每整帧前进 **0.1 m**。

![时间步之间传递的状态](./assets/controls.svg)

- **跳过** 原样传递输入状态。后续需要的匿名属性应显式存入状态。从起始帧播放后可拖动查看已缓存帧。

- 保存工程并选中模拟物体，执行 **物理属性 → 模拟节点 → 烘焙**，多选时点 **烘焙选中部分**。改变初始几何或时间设置前先删除烘焙。
