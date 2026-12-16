---
name: unreal-engine-control-rig
title: "Control Rig打帧、烘焙与分层轨道"
description: "在Sequencer直接编辑控制点，或在已有动画上叠加修正。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Control Rig", "Sequencer", "Backwards Solve"]
sources:
  - title: "Epic Games · 在虚幻引擎中使用控制绑定实现动画效果"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animating-with-control-rig-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中创建动画关键帧"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.6"
---

# Control Rig打帧、烘焙与分层轨道

**Sequencer → 骨骼网格体绑定 → +轨道 → 控制绑定（Control Rig）**

在Sequencer直接编辑控制点，或在已有动画上叠加修正。

- 选择兼容的绑定类。展开轨道查看控制点。在视口选择控制形状可高亮对应通道。

- 移动播放头，在动画模式变换所选控制点，按 **S** 打帧。姿势变化用控制点通道，整体摆放用Actor变换。

- 要转换已有动作，右键骨骼网格体绑定 → **烘焙到控制绑定**。绑定需有可用的后向解算，从骨骼姿势还原控制点。

![控制点 / 姿势 · S / 打帧 · 分层 / 修正](./assets/controls.svg)

- 在可用选项中设置烘焙范围和关键帧精简容差。容差越大删除的帧越多，可能改变接触精度。

- 非破坏编辑可在兼容轨道启用**控制绑定 → 分层**。后向解算读取输入姿势，再调整图层权重和轨道顺序。
