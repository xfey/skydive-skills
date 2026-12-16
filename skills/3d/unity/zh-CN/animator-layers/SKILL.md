---
name: unity-animator-layers
title: "动画器层权重、Avatar 遮罩与 IK 通道"
description: "将动作限制到指定骨骼，区分替换姿势和叠加增量。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "Animator Layers", "Override", "Additive", "Avatar Mask", "IK Pass"]
sources:
  - title: "Unity 6 · 动画层"
    url: "https://docs.unity3d.com/cn/current/Manual/AnimationLayers.html"
  - title: "Unity 6 · Avatar Mask 窗口"
    url: "https://docs.unity3d.com/cn/current/Manual/class-AvatarMask.html"
---

# 动画器层权重、Avatar 遮罩与 IK 通道

**Animator → Layers → + → gear**

将动作限制到指定骨骼，区分替换姿势和叠加增量。

- 在基础动画之上新增层并设 **Weight**。零权重没有影响，先设为一可查看完整效果。

- **Override** 从先前结果插值到本层姿势。权重一时替换遮罩内通道。

- **Additive** 叠加相对参考姿势的加权差值。匹配动画属性，将导入剪辑的叠加参考姿势指定为中性帧。

![Override 替换姿势 · Additive 叠加差值 · Mask 上身区域](./assets/controls.svg)

- 在 Project 选 **Create → Animation → Avatar Mask**（未分类菜单为 **Create → Avatar Mask**）。Humanoid 中切换身体区域，Transform 遮罩则导入骨架并选择路径。

- 将资源指定到层 **Mask**。上半身层不应影响移动时排除根运动，拖权重滑块预览。

- **IK Pass** 开启该层的人形 IK 回调阶段，程序化定位仍需提供目标。状态上的 Foot IK 是独立控制项。
