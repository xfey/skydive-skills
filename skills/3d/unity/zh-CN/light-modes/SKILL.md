---
name: unity-light-modes
title: "光照浏览器与混合光照模式"
description: "比较各烘焙模式下的直接光、间接反弹与静态阴影。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Light Explorer", "Mixed", "Baked Indirect", "Shadowmask", "Subtractive"]
sources:
  - title: "Unity 6 · 设置光源模式"
    url: "https://docs.unity3d.com/cn/current/Manual/LightModes.html"
  - title: "Unity 6 · 光照模式"
    url: "https://docs.unity3d.com/cn/current/Manual/lighting-mode.html"
  - title: "Unity 6 · 光照浏览器窗口"
    url: "https://docs.unity3d.com/cn/current/Manual/LightingExplorer.html"
---

# 光照浏览器与混合光照模式

**Window → Rendering → Light Explorer → Lights**

比较各烘焙模式下的直接光、间接反弹与静态阴影。

- 多选光源并开启 **Isolate Selection** 筛选表格，逐行比较模式、强度和阴影。

- **Realtime** 运行时计算直接光。**Baked** 将光照存入光照贴图和探针。移动烘焙光源后需重新烘焙。

- 混合光源在 **Window → Rendering → Lighting → Scene → Mixed Lighting** 开启 Baked Global Illumination，并设置 **Lighting Mode**。

![Baked Indirect 烘焙反弹光 · Shadowmask 静态遮挡 · Subtractive 同时烘焙直接光](./assets/controls.svg)

- **Baked Indirect** 烘焙间接光，直接光实时计算，阴影距离内使用实时阴影。

- **Shadowmask** 存储静态遮挡，每个纹素最多容纳四盏重叠混合光。质量设置的 **Distance Shadowmask** 近处使用实时阴影，远处使用烘焙静态遮挡。

- **Subtractive** 为静态接收面烘焙直接与间接光，动态阴影合成依赖主方向光。切换模式后重新生成光照。
