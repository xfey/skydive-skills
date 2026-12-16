---
name: unity-rendering-layers
title: "URP 渲染层与自定义投影层"
description: "独立于摄像机可见性分配光照与贴花，分别指定受光物和投影物。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Rendering Layers", "Light Layers", "Custom Shadow Layers"]
sources:
  - title: "Unity 6 · 在 URP 中为光源启用渲染层"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/features/rendering-layers-lights.html"
  - title: "Unity 6 · 在 URP 中为贴花启用渲染层"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/features/rendering-layers-decals.html"
---

# URP 渲染层与自定义投影层

**URP Asset → Lighting → ⋮ → Advanced Properties**

独立于摄像机可见性分配光照与贴花，分别指定受光物和投影物。

- 启用 **Use Rendering Layers**。旧版 Light Layers 工作流在 Unity 6 中对应渲染层。

- 在 **Edit → Project Settings → Tags and Layers → Rendering Layers** 命名各位。普通游戏对象层仍供摄像机与物理筛选。

- 在接收面的 **Mesh Renderer → Additional Settings → Rendering Layer Mask** 指定渲染层，可多选。

![Light 光源 0011 · Renderer 对象 0110 · Shared 交集 0010 · 受光](./assets/controls.svg)

- 在光源高级属性编辑 **Rendering → Rendering Layers**。只要双方有一个共同启用的位，该实时光源就能影响渲染器。

- 光源启用 **Custom Shadow Layers** 可独立选投影物。物体能挡光而自身不接收该光源直接照明。

- 贴花需在 **Decal** 渲染器功能中开启渲染层，再单独匹配投影器与接收面的遮罩。
