---
name: unity-adaptive-probe-volumes
title: "自适应探针体积、间距与烘焙集"
description: "布置自适应辐照度采样，调整疏密区域并联合烘焙多场景。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "URP", "APV", "Probe Spacing", "Baking Set"]
sources:
  - title: "Unity 6 · 使用自适应探针体积"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/probevolumes-use.html"
  - title: "Unity 6 · 自适应探针体积面板参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/probevolumes-lighting-panel-reference.html"
---

# 自适应探针体积、间距与烘焙集

**URP Asset → Lighting → Light Probe Lighting → Light Probe System**

布置自适应辐照度采样，调整疏密区域并联合烘焙多场景。

- 在当前质量级别使用的资源中选择 **Adaptive Probe Volumes**，管线从传统光照探针组切换到自适应探针体积。

- 选择 **GameObject → Light → Adaptive Probe Volume**。**Global** 覆盖场景，**Local** 可编辑包围盒限定范围。

- 光源设为 Mixed 或 Baked，几何体开启 **Contribute Global Illumination**。接收面可编辑时将 **Receive Global Illumination** 设为 **Light Probes**。

![Volume 覆盖范围 · Spacing 自适应密度 · Baking Set 联合场景](./assets/controls.svg)

- 在 **Window → Rendering → Lighting** 开启烘焙全局光照。到 **Adaptive Probe Volumes → Baking** 选单场景或为相邻场景指定共享烘焙集。

- 减小 **Min Probe Spacing** 提高几何体附近密度。**Max Probe Spacing** 限制稀疏区间距。三轴间距减半，局部探针量可达八倍。

- 选 **Generate Lighting** 或下拉的 **Bake Probe Volumes**。通过 **Window → Analysis → Rendering Debugger → Probe Volumes** 检查分布。
