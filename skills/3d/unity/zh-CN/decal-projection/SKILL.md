---
name: unity-decal-projection
title: "贴花渲染器功能与投影器边界"
description: "确定贴花投射范围，区分投影器尺寸与纹理裁剪。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP", "Decal Projector", "DBuffer", "UV"]
sources:
  - title: "Unity 6 · 通过 URP 中的贴花渲染器功能创建贴花"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/renderer-feature-decal-create.html"
  - title: "Unity 6 · URP 的贴花投影器 (Decal Projector) 组件参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/renderer-feature-decal-projector-reference.html"
---

# 贴花渲染器功能与投影器边界

**Universal Renderer Data → Add Renderer Feature → Decal**

确定贴花投射范围，区分投影器尺寸与纹理裁剪。

- 用 **Automatic** 自动选择技术。DBuffer 需要深度法线预通道，Screen Space 从深度重建法线。

- 创建材质，选择 **Shader Graphs/Decal**。用带透明度的 **Base Map** 限定形状，用法线贴图表现细节。

- 选中投影器对象，执行 **Inspector → Add Component → Decal Projector** 并指定材质。

![Depth 接收范围 · Scale 缩放图像 · Crop 裁剪 UV](./assets/controls.svg)

- 将箭头转向不透明接收面。**Width** 和 **Height** 框定图像，减小 **Projection Depth** 排除后方表面。

- 用 **Scale** 控制柄使图像随框缩放。**Crop** 改变边界并调整 UV，保持纹理比例。

- **Draw Distance** 限制距离，**Start Fade** 指定开始淡出的距离比例。渲染器全局距离还会限制范围。
