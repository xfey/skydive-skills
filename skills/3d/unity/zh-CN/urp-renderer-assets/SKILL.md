---
name: unity-urp-renderer-assets
title: "URP 资源、渲染器列表与摄像机覆盖"
description: "从项目默认渲染管线追踪到单台摄像机使用的渲染器。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP Asset", "Universal Renderer", "Graphics", "Quality"]
sources:
  - title: "Unity 6 · Create a Universal Render Pipeline asset"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/urp-asset-create.html"
  - title: "Unity 6 · URP 通用渲染管线资源参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/universalrp-asset.html"
---

# URP 资源、渲染器列表与摄像机覆盖

**Assets → Create → Rendering → URP Asset (with Universal Renderer)**

从项目默认渲染管线追踪到单台摄像机使用的渲染器。

- 该命令生成管线资源和独立的通用渲染器数据资源。

- 将管线资源指定给 **Edit → Project Settings → Graphics → Default Render Pipeline**。默认项为空且无质量覆盖时使用内置管线。

- 检查当前质量级别的 **Quality → Render Pipeline Asset**。非空时优先于 Graphics。

![Graphics 项目默认 · Quality 质量覆盖 · Camera 渲染器条目](./assets/controls.svg)

- 在生效的 URP 资源中用 **Render Scale** 调整内部颜色分辨率。0.8 表示宽高各 80%，像素量约 64%。

- 展开 **Renderer List** 添加兼容的渲染器数据并指定默认项。选中数据资源本身配置 **Rendering Path** 与功能。

- 在 **Camera → Rendering → Renderer** 选默认值或列表项。其他渲染器上的功能不会作用于此摄像机。
