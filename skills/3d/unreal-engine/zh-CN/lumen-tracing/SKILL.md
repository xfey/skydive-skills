---
name: unreal-engine-lumen-tracing
title: "Lumen全局光照、反射与追踪后端"
description: "在支持的平台上权衡距离场开销与三角形追踪精度。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Lumen", "Software Ray Tracing", "Hardware Ray Tracing"]
sources:
  - title: "Epic Games · 虚幻引擎中的Lumen全局光照和反射"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的Lumen技术细节"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.6"
---

# Lumen全局光照、反射与追踪后端

**项目设置 → 引擎 → 渲染 → 全局光照与反射**

在支持的平台上权衡距离场开销与三角形追踪精度。

- 将动态全局光照方法和反射方法设为 **Lumen**。按提示重启。Lumen全局光照停用预计算光照贴图显示。

- 软件追踪需要**生成网格体距离场**。细节追踪在射线起点附近使用单个网格体距离场，全局追踪使用合并场。

- 兼容的Windows显卡可开启**支持硬件光线追踪**和**在可用时使用硬件光线追踪**。受支持的Apple芯片在5.4–5.6间通用的路径为软件Lumen。

![软件 / 距离场 · 硬件 / 三角形 · 命中点 / 着色](./assets/controls.svg)

- 硬件反射的**光线照明模式**可选表面缓存以复用光照，或选命中点光照以更高成本在命中处着色。

- 在后期处理体积中分别覆盖全局光照和反射方法。屏幕追踪优先执行，可能掩盖屏幕外几何体缺失。
