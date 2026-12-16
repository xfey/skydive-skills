---
name: unity-shader-surface
title: "Shader Graph 透明混合、透明裁剪与深度写入"
description: "区分片元丢弃与透明混合，控制保留像素对后续绘制的影响。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP", "Alpha Clipping", "Transparent", "Depth Write"]
sources:
  - title: "Shader Graph 17 · Graph Settings Tab"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Graph-Settings-Tab.html"
  - title: "Shader Graph 17 · Surface options"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/surface-options.html"
---

# Shader Graph 透明混合、透明裁剪与深度写入

**Shader Graph → Graph Inspector → Graph Settings → Universal**

区分片元丢弃与透明混合，控制保留像素对后续绘制的影响。

- 在 URP Lit 图中查看 **Surface Type**。**Opaque** 通常写入深度并替换覆盖范围内的颜色。

- 启用 **Alpha Clipping**。遮罩接片元 **Alpha**，浮点数接 **Alpha Clip Threshold**。低于阈值的片元被丢弃。

- 阈值为 0.5 时，透明度 0.3 的像素消失，0.7 的保留。不透明表面保留的像素仍不透明。

![Alpha 连续遮罩 · Clip ≥ 0.5 二值覆盖 · Z Write 记录深度](./assets/controls.svg)

- 半透明选 **Transparent → Alpha** 混合。**Additive** 累加亮度，**Premultiply** 改变源透明度的参与方式。

- **Depth Write → Auto** 通常关闭透明面深度写入。**Force Enabled** 可能遮挡后绘制的透明层。**Depth Test** 独立决定可见性。

- 保存图。启用 **Allow Material Override** 时还需检查材质的 Surface Options。从两个方向比较交叠表面。
