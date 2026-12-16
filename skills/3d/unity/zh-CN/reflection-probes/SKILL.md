---
name: unity-reflection-probes
title: "反射探针捕捉、影响范围与盒投影"
description: "分开控制立方体贴图视点与影响盒，并分摊实时更新成本。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Reflection Probe", "Cubemap", "Box Projection", "Time Slicing"]
sources:
  - title: "Unity 6 · 反射探针检视面板窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/class-ReflectionProbe.html"
  - title: "Unity 6 · 放置反射探针"
    url: "https://docs.unity3d.com/cn/current/Manual/UsingReflectionProbes.html"
---

# 反射探针捕捉、影响范围与盒投影

**GameObject → Light → Reflection Probe**

分开控制立方体贴图视点与影响盒，并分摊实时更新成本。

- 放置捕捉原点时避开墙体。**Culling Mask** 筛选立方体贴图捕捉内容。

- 用 **Edit Bounding Volume** 调整影响盒尺寸和偏移。移动捕捉原点会改变反射透视。

- **Baked** 用 Bake 捕捉符合条件的静态几何体，**Custom** 指定立方体贴图，**Realtime** 用 Refresh Mode 安排更新。

![Capture 捕捉视点 · Bounds 影响盒 · Box Projection 视差修正](./assets/controls.svg)

- 选 **Every Frame** 时用 Time Slicing 跨帧分摊更新。**Resolution** 加倍后六个面各自像素量变为四倍。

- 在支持的管线及探针上开启 **Box Projection**，近似表现盒状空间视差。让边界贴合围护表面。

- 支持混合时用 **Blend Distance** 调整重叠边界，以 **Importance** 指定优先级。跨越边界观察光滑接收面。
