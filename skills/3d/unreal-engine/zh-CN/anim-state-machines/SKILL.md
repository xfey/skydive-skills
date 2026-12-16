---
name: unreal-engine-anim-state-machines
title: "动画蓝图状态与转换规则"
description: "按状态切换动画姿势，控制开始混合的条件。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animation Blueprint", "AnimGraph", "State Machine"]
sources:
  - title: "Epic Games · 虚幻引擎中的动画蓝图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的状态机"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/state-machines-in-unreal-engine?application_version=5.6"
---

# 动画蓝图状态与转换规则

**动画蓝图 → 动画图表 → 右键 → 状态机**

按状态切换动画姿势，控制开始混合的条件。

- 为目标骨架创建动画蓝图。在骨骼网格体组件将动画模式设为**使用动画蓝图**并指定动画类。

- 用 **Event Blueprint Update Animation** 更新驱动变量。速度可在所属Pawn有效时取其速度矢量的水平长度。

- 把状态机接到**输出姿势**。双击进入并将入口连到初始状态。在各状态内把序列或混合空间播放器连到结果。

![入口 / 状态 · 规则 / 布尔值 · 转换 / 混合](./assets/controls.svg)

- 在状态间拖动创建转换。双击箭头，为**可以进入转换**接布尔值。反向另建规则，用不同阈值避免来回跳变。

- 选中转换设置混合时长和曲线。编译后在运行时选择调试对象，观察活动状态与权重。
