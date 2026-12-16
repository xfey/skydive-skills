---
name: unreal-engine-nanite-views
title: "Nanite簇与过度绘制诊断"
description: "在视口中识别Nanite覆盖范围、自适应细节与重叠层。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Nanite Visualization", "Clusters", "Overdraw"]
sources:
  - title: "Epic Games · 虚幻引擎中的Nanite虚拟几何体"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.6"
---

# Nanite簇与过度绘制诊断

**关卡视口 → 有光照 → Nanite可视化 → 概览**

在视口中识别Nanite覆盖范围、自适应细节与重叠层。

- **遮罩**标出由Nanite渲染的几何体。已启用却未显示时，检查材质混合模式与渲染平台支持。

- **三角形**为实际绘制的三角面分别着色。靠近时观察细节随投影尺寸增加。

- **簇（Clusters）**标出一起选取的三角形组。颜色边界表示分组，颜色本身没有开销高低之分。

![簇 / 分组 · 三角形 / 细节 · 过度绘制 / 深度层](./assets/controls.svg)

- **实例**区分重复摆放的对象。用**过度绘制**定位深度层密集的地方，例如几乎重合的表面。

- 移动摄像机穿过密集区域，在可用时对照**计算WPO（Evaluate WPO）**。动画材质会影响边界与剔除效率。
