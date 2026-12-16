---
name: unreal-engine-pcg-graph
title: "PCG表面采样、点变换与生成"
description: "追踪PCG图表如何把限定范围的地形数据转为网格体实例。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "PCG Graph", "Surface Sampler", "Static Mesh Spawner"]
sources:
  - title: "Epic Games · 程序化内容生成概述"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/procedural-content-generation-overview?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的程序化内容生成框架节点参考"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine?application_version=5.6"
---

# PCG表面采样、点变换与生成

**编辑 → 插件 → 程序化内容生成框架 → 重启 → 内容浏览器 → 添加 → PCG → PCG图表**

追踪PCG图表如何把限定范围的地形数据转为网格体实例。

- 将图表拖入关卡生成PCG体积，调整范围使其与源表面相交，然后打开图表。

- 连接 **Get Landscape Data → Surface Sampler**。设置每平方米点数与点范围。点边界越大，允许的间距越受限。

- 选中采样器按 **D** 调试输出。选择体积组件作为调试对象，在细节中点**生成**刷新。

![地形 / 表面 · 采样器 / 点 · 生成器 / 实例](./assets/controls.svg)

- 插入 **Density Filter** 保留密度区间，用 **Transform Points** 指定旋转或缩放范围。更改种子切换可复现的随机分布。

- 接入 **Static Mesh Spawner**，添加带权重的网格体条目并指定网格体。关闭节点调试查看实例。**清理**移除生成结果。
