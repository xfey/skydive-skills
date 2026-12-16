---
name: unity-render-objects
title: "Render Objects 通道筛选与深度覆盖"
description: "安排额外绘制，按需保留原材质属性并利用现有深度筛选像素。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP", "Render Objects", "Renderer Feature", "Depth Test"]
sources:
  - title: "Unity 6 · URP 的渲染对象渲染器功能 (Render Objects Renderer Feature) 参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/renderer-features/renderer-feature-render-objects.html"
  - title: "Unity 6 · 通过 URP 中的渲染对象渲染器功能 (Render Objects Renderer Feature) 创建自定义渲染效果的示例"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/renderer-features/how-to-custom-effect-render-objects.html"
---

# Render Objects 通道筛选与深度覆盖

**Universal Renderer Data → Add Renderer Feature → Render Objects**

安排额外绘制，按需保留原材质属性并利用现有深度筛选像素。

- 选摄像机使用的渲染器，为通道命名以便在帧调试器中查找。

- **Event** 指定插入时机。依赖不透明物体深度时选 **AfterRenderingOpaques**。

- **Filters → Queue** 选择不透明或透明材质。**Layer Mask** 按游戏对象层缩小摄像机可见集合。

![Queue + Layer 可见子集 · Event 不透明物体之后 · Greater 被遮挡片元](./assets/controls.svg)

- **Pass Names** 匹配着色器 LightMode 标签。标签不符时，即使层匹配也可能没有绘制。

- **Override Mode → Material** 替换整套材质值。**Shader** 保留兼容属性，此次绘制无法使用 SRP Batcher。

- 启用 **Depth**，选 **Depth Test → Greater** 取已有深度后方的片元，关闭 **Write Depth** 保留原深度。常规绘制需另行过滤。
