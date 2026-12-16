---
name: unity-cinemachine-tracking
title: "Cinemachine 3 跟踪、构图与噪波"
description: "将旧版虚拟摄像机控制对应到第三版的位置、旋转与噪波组件。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["镜头序列", "Cinemachine Camera", "Body", "Aim", "Noise", "Tracking Target"]
sources:
  - title: "Cinemachine 3.1 · Cinemachine Camera"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineCamera.html"
  - title: "Cinemachine 3.1 · Add procedural behavior to a Cinemachine Camera"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-procedural-behavior.html"
  - title: "Cinemachine 3.1 · Apply noise to simulate camera shake"
    url: "https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/setup-apply-noise.html"
---

# Cinemachine 3 跟踪、构图与噪波

**GameObject → Cinemachine → Cinemachine Camera**

将旧版虚拟摄像机控制对应到第三版的位置、旋转与噪波组件。

- 在 Cinemachine 3.1 选中新摄像机。实际输出的 Unity 摄像机通过 Cinemachine Brain 应用镜头。

- 旧 **Virtual Camera** 对应 **Cinemachine Camera**。指定 **Tracking Target**，另启 **Look At Target** 可朝向其他目标。

- 原 **Body** 对应 **Position Control → Follow**。**Binding Mode** 决定偏移坐标轴，**Follow Offset** 设置目标位移。

![Follow 位置跟随 · Composer 屏幕构图 · Perlin 噪波增益](./assets/controls.svg)

- 原 **Aim** 可用 **Rotation Control → Rotation Composer**。在 Game 视图调屏幕位置，死区内移动不会重新构图。

- 增大阻尼会减慢校正。先分开调位置和旋转，再添加晃动，便于区分跟随滞后与噪波。

- 选择 **Noise → Basic Multi Channel Perlin** 并指定 **Noise Profile**。Amplitude Gain 缩放幅度，Frequency Gain 调节变化速率。
