---
name: unity-light-probe-groups
title: "光照探针组布置与插值"
description: "用三维探针包围移动接收物，并稳定采样位置。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照烘焙", "Light Probe Group", "Blend Probes", "Anchor Override"]
sources:
  - title: "Unity 6 · 使用编辑器放置光照探针"
    url: "https://docs.unity3d.com/cn/current/Manual/class-LightProbeGroup.html"
  - title: "Unity 6 · 设置游戏对象为使用光照探头的光线"
    url: "https://docs.unity3d.com/cn/current/Manual/LightProbes-MeshRenderer.html"
---

# 光照探针组布置与插值

**GameObject → Light → Light Probe Group**

用三维探针包围移动接收物，并稳定采样位置。

- 管线支持切换时选择光照探针组系统。在组件中开启 **Edit Light Probes**。

- 在 Scene 选探针点，按 **W** 移动。**Duplicate Selected** 可复制一排或一层。

- 在接收物路径上方和下方布点。四个不共面的点构成插值四面体，单一平面无法包围空间。

![Layers 分层布点 · Blend Probes 四面体插值 · Anchor 共享采样点](./assets/controls.svg)

- 明暗交界处加密，避免把采样点放在墙内。光照均匀处可减少探针。

- 动态对象在 **Mesh Renderer → Probes → Light Probes** 选 **Blend Probes**。默认采样点跟随包围盒中心。

- 为相关渲染器指定同一 **Anchor Override** 变换，避免采样不一致。通过 **Window → Rendering → Lighting → Generate Lighting** 重烘焙。
