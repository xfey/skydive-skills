---
name: unity-volume-blending
title: "URP 全局与局部体积混合"
description: "按摄像机遮罩、距离、权重和优先级解析后期处理覆盖。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "Volume Profile", "Blend Distance", "Weight", "Priority"]
sources:
  - title: "Unity 6 · URP 的体积组件参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/volume-component-reference.html"
  - title: "Unity 6 · 在 URP 中设置体积"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/set-up-a-volume.html"
---

# URP 全局与局部体积混合

**GameObject → Volume → Global Volume**

按摄像机遮罩、距离、权重和优先级解析后期处理覆盖。

- 在 URP 摄像机开启 **Rendering → Post Processing**，将体积所在层纳入 **Environment → Volume Mask**。

- 在 **Volume → Profile** 新建或指定资源。选 **Add Override → Post-processing → Bloom**，勾选 Intensity 等具体字段。

- **Global** 全局生效。用 **GameObject → Volume → Box Volume** 创建 **Local** 局部体积，调整盒型碰撞体并保持 Is Trigger 开启。

![Global 全局基线 · Local 边界外渐变 · Priority 高优先级在后](./assets/controls.svg)

- **Blend Distance** 从碰撞体向外延伸，零值产生硬边界。摄像机的 **Volume Trigger** 可指定另一变换作为距离检测点。

- **Weight** 从 0 到 1 调节影响。高 **Priority** 后叠加已启用的覆盖，满权重时取代低优先级同一字段。

- 未勾选字段沿用之前的结果。共享配置需要独立调整时，先复制 Profile 资源。
