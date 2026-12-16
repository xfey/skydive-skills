---
name: unity-cinemachine-blends
title: "Cinemachine Brain 优先级、混合与时间轴镜头"
description: "通过通道与优先级选择活动摄像机，或在 Timeline 中明确指定镜头时长。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜头序列", "Cinemachine Brain", "Priority", "Custom Blends", "Timeline"]
sources:
  - title: "Cinemachine 3.1 · Cinemachine Brain"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBrain.html"
  - title: "Cinemachine 3.1 · Cinemachine Blender Settings"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBlending.html"
  - title: "Cinemachine 3.1 · Set up Timeline with Cinemachine Cameras"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-timeline.html"
---

# Cinemachine Brain 优先级、混合与时间轴镜头

**Main Camera → Inspector → Cinemachine Brain**

通过通道与优先级选择活动摄像机，或在 Timeline 中明确指定镜头时长。

- 在实际输出的 Unity 摄像机检查 Brain 的 **Channel Mask**。只有匹配通道的 Cinemachine Camera 才参与。

- 为启用的 Cinemachine Camera 设置 **Priority**。符合条件者优先级最高的生效，同级时最近激活者优先。

- 在 Brain 设置 **Default Blend**。**Cut** 立即切换，**Ease In Out** 按时长缓入缓出插值机位和镜头参数。

![Cut 瞬切 · Ease In Out 混合时长 · Timeline 镜头重叠](./assets/controls.svg)

- 创建 **Custom Blends** 资源设置 From/To 对。条目按摄像机名称匹配，反向切换时长不同时另建反向条目。

- 在 **Window → Sequencing → Timeline** 添加 **Cinemachine Track**，绑定 Brain，将各 Cinemachine Camera 拖上轨道生成镜头。

- 有效镜头接管优先级选择。首尾相接为硬切，重叠长度直接决定混合时长。镜头结束后恢复优先级控制。
