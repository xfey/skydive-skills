---
name: unity-quality-levels
title: "平台质量级别默认值与图形设置"
description: "选择随包发布的质量级别，设置平台启动默认值并追踪继承的渲染设置。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Project Settings", "Quality Levels", "Graphics", "VSync"]
sources:
  - title: "Unity 6 · 质量"
    url: "https://docs.unity3d.com/cn/current/Manual/class-QualitySettings.html"
  - title: "Unity 6 · 图形"
    url: "https://docs.unity3d.com/cn/current/Manual/class-GraphicsSettings.html"
---

# 平台质量级别默认值与图形设置

**Edit → Project Settings → Quality**

选择随包发布的质量级别，设置平台启动默认值并追踪继承的渲染设置。

- 选择一行编辑对应参数。各平台列的勾选状态决定目标包含哪些质量级别。

- 使用平台列下方的 **Default** 下拉框指定启动质量。只编辑行内容不会改变平台默认级别。

- 用 **Render Pipeline Asset** 指定该级别的管线，清空该槽则继承 **Graphics → Default Render Pipeline**。

![Platform 包含级别 · Default 启动级别 · Graphics 资源回退](./assets/controls.svg)

- 多级可共用同一 URP 资源。需要独立调整阴影距离、渲染比例或 MSAA 时先复制资源。

- **Global Mipmap Limit** 限制适用纹理的最高可用级别。半分辨率将顶层像素量降为四分之一。注意纹理组例外。

- 桌面端 **VSync Count → Every V Blank** 每次刷新同步，**Every Second V Blank** 每两次同步。60 Hz 下理论上限分别为 60 与 30 帧每秒。
