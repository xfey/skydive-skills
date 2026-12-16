---
name: unity-vfx-contexts
title: "视觉效果图上下文、容量与边界"
description: "沿 GPU 上下文追踪粒子数据，排查边界过小导致的剔除。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "VFX Graph", "Spawn", "Initialize", "Update", "Output"]
sources:
  - title: "Visual Effect Graph 17 · Getting Started"
    url: "https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/GettingStarted.html"
  - title: "Visual Effect Graph 17 · Contexts"
    url: "https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/Contexts.html"
---

# 视觉效果图上下文、容量与边界

**Assets → Create → Visual Effects → Visual Effect Graph**

沿 GPU 上下文追踪粒子数据，排查边界过小导致的剔除。

- 安装 Visual Effect Graph 后从粒子模板创建资源，拖入 Scene 生成 Visual Effect 组件。

- 双击图并附加场景实例以实时控制。纵向流程线连接上下文，横向端口传递带类型的值。

- 在 **Spawn** 内按空格添加 **Constant Spawn Rate**。**Initialize Particle** 为每个粒子一次性设置位置、速度与寿命。

![Spawn 发射率 · Initialize 容量 · Update → Output 运动与绘制](./assets/controls.svg)

- **Capacity** 需覆盖峰值存活量，包括爆发粒子。手动 **Bounds** 应包围运动全过程，避免过早剔除。

- **Update Particle** 每个模拟步执行 Gravity 等块。**Output Particle Quad** 决定渲染、纹理与混合。

- 在 **Blackboard** 公开 Float，接入 Rate，保存后从组件覆盖数值。重新初始化附加的效果可重播起始阶段。
