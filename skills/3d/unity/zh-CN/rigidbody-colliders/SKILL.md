---
name: unity-rigidbody-colliders
title: "刚体插值、碰撞检测模式与复合形状"
description: "确定运动控制方式，用多个简单形状组成刚体并减少穿透。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "Rigidbody", "Compound Collider", "Interpolation", "CCD"]
sources:
  - title: "Unity 6 · 刚体 (Rigidbody) 组件参考"
    url: "https://docs.unity3d.com/cn/current/Manual/class-Rigidbody.html"
  - title: "Unity 6 · 创建复合碰撞体"
    url: "https://docs.unity3d.com/cn/current/Manual/create-compound-collider.html"
  - title: "Unity 6 · 选择碰撞检测模式"
    url: "https://docs.unity3d.com/cn/current/Manual/choose-collision-detection-mode.html"
---

# 刚体插值、碰撞检测模式与复合形状

**Inspector → Add Component → Physics → Rigidbody**

确定运动控制方式，用多个简单形状组成刚体并减少穿透。

- 关闭 **Is Kinematic** 时由质量、重力和接触控制运动。动画驱动且仍影响动态刚体时启用。

- 在同一根刚体下给子级添加盒型、球形或胶囊碰撞体。子级另加刚体会分离出独立物体。

- 用 **Edit Collider** 贴合形状。动态网格碰撞体需 **Convex**，可组合基础形状保留单一凸包会填平的凹处。

![Compound 单一刚体 · Discrete 离散采样 · Continuous 扫掠路径](./assets/controls.svg)

- **Interpolate** 用过去姿势平滑显示，延后一物理步。**Extrapolate** 预测位置，碰撞时可能越界。

- 先用 **Discrete**。高速物体可试 **Continuous Speculative**，运动学刚体也可用，但预测接触可能提前出现。

- 扫掠检测中，**Continuous** 用于静态几何体，**Continuous Dynamic** 可检测兼容的连续刚体。纯旋转不在扫掠范围内。
