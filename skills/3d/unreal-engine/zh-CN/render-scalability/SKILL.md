---
name: unreal-engine-render-scalability
title: "渲染默认值与可伸缩性组"
description: "区分项目渲染功能、预览质量与运行时分辨率。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "Engine Scalability Settings", "Screen Percentage", "Rendering Defaults"]
sources:
  - title: "Epic Games · 虚幻引擎项目设置的渲染设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
  - title: "Epic Games · 可伸缩性参考"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/scalability-reference-for-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎性能分析与配置的简介"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine?application_version=5.6"
---

# 渲染默认值与可伸缩性组

**编辑 → 项目设置 → 引擎 → 渲染 → 默认设置**

区分项目渲染功能、预览质量与运行时分辨率。

- 设置抗锯齿方法、自动曝光、泛光等项目默认值。部分渲染器更改需重启并重新编译着色器。

- 打开**设置 → 引擎可伸缩性设置**或5.6视口的**性能和可伸缩性**菜单。先选总体预设，再单独调整一组。

- 低、中、高、史诗对应0–3级。控制台输入 `sg.ShadowQuality 2` 或 `sg.EffectsQuality 1` 隔离单组影响。

![默认值 / 功能 · 分组 / 质量 · 50% / 四分之一像素](./assets/controls.svg)

- **屏幕百分比**按轴缩放渲染尺寸。50%时上采样前仅处理原生四分之一的像素。编辑器视口分辨率策略可能覆盖运行值。

- 固定视角对照 `stat unit`。编辑器预览设置在本地生效。打包后的质量由设备配置与游戏用户设置影响。

- 比较Lumen质量时同时查看**全局光照**和**反射**组。低档预设可能完全禁用某些效果，改变渲染路径。
