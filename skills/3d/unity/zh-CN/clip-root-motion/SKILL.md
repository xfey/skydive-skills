---
name: unity-clip-root-motion
title: "导入剪辑区间、循环与根运动"
description: "切分导入动作，决定哪些位移保持在姿势中、哪些驱动场景变换。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["动画", "FBX", "Loop Pose", "Root Transform", "Apply Root Motion"]
sources:
  - title: "Unity 6 · Animation 选项卡"
    url: "https://docs.unity3d.com/cn/current/Manual/class-AnimationClip.html"
  - title: "Unity 6 · 根运动的工作原理"
    url: "https://docs.unity3d.com/cn/current/Manual/RootMotion.html"
---

# 导入剪辑区间、循环与根运动

**Project → FBX → Inspector → Animation**

切分导入动作，决定哪些位移保持在姿势中、哪些驱动场景变换。

- 启用 **Import Animation**。在 Clips 点 **+**，选择源动作，为各段命名并设置起止帧。

- 预览裁切区间，启用 **Loop Time** 重复播放。对照循环指示灯匹配首尾姿势。

- **Loop Pose** 将提取根运动后剩余的姿势差异分摊到循环中。差异过大仍会滑动。

![Start · End 剪辑区间 · Loop Pose 弥合循环 · XZ 根节点移动](./assets/controls.svg)

- 在 **Root Transform Rotation**、**Position (Y)** 和 **Position (XZ)** 下勾选 **Bake Into Pose**，将相应通道留在姿势中，消除该根运动增量。

- 人形贴地运动可用 Y 的 **Based Upon → Feet**。保留水平位移时不烘焙 XZ，需要原地播放则烘焙。

- 单击 **Apply**，在场景 **Animator** 勾选 **Apply Root Motion**，播放时将提取的增量应用到游戏对象。
