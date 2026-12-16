---
name: unity-occlusion-bake
title: "遮挡剔除烘焙单元与可视化"
description: "区分遮挡物与被遮挡物，保留小开口并从摄像机单元检查可见性。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Occlusion Culling", "Occluder Static", "Occludee Static", "Visualization"]
sources:
  - title: "Unity 6 · 设置场景进行遮挡剔除"
    url: "https://docs.unity3d.com/cn/current/Manual/occlusion-culling-getting-started.html"
  - title: "Unity 6 · 遮挡剔除窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/occlusion-culling-window.html"
---

# 遮挡剔除烘焙单元与可视化

**Window → Rendering → Occlusion Culling → Object**

区分遮挡物与被遮挡物，保留小开口并从摄像机单元检查可见性。

- 将大型固定不透明面设为 **Occluder Static**。可被挡住的静态渲染器设为 **Occludee Static**。

- 同一对象可同时启用两项。开启 **Dynamic Occlusion** 的动态渲染器可被剔除，但不会成为烘焙遮挡物。

- 在 **Bake** 降低 **Smallest Occluder** 可纳入更小遮挡物，代价是单元更细、烘焙更久、数据更多。

![Occluder 静态遮挡物 · Bake 可见性单元 · Camera 可见子集](./assets/controls.svg)

- **Smallest Hole** 表示要保留视线的最小孔隙，应小于需要看穿的开口，避免远端对象错误消失。

- 单击 **Bake**，摄像机开启 **Occlusion Culling**。选中摄像机，打开 **Visualization** 查看单元与可见渲染器。

- 移动摄像机穿过开口。静态几何变化后重新烘焙，对比 CPU 剔除开销与减少的渲染工作量。
