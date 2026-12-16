---
name: unity-joint-constraints
title: "铰链锚点、角度限制与可配置关节"
description: "对齐两个刚体坐标系，限制旋转弧段并区分约束与驱动。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "Hinge Joint", "Connected Body", "Limits", "Configurable Joint"]
sources:
  - title: "Unity 6 · 铰链关节组件参考"
    url: "https://docs.unity3d.com/cn/current/Manual/class-HingeJoint.html"
  - title: "Unity 6 · 可配置关节组件参考"
    url: "https://docs.unity3d.com/cn/current/Manual/class-ConfigurableJoint.html"
---

# 铰链锚点、角度限制与可配置关节

**Inspector → Add Component → Physics → Hinge Joint**

对齐两个刚体坐标系，限制旋转弧段并区分约束与驱动。

- 将 **Connected Body** 指向另一刚体。留空时关节锚定到世界。

- **Anchor** 与 **Axis** 使用所属刚体局部空间。将场景控制柄对准轴心并指定轴向。

- **Auto Configure Connected Anchor** 自动推算对端锚点。关闭后使用连接刚体坐标，未连接则用世界坐标。

![Anchor 锚点配对 · Limits 角度区间 · Joint frame 局部轴](./assets/controls.svg)

- 勾选 **Use Limits**，按度设置上下限。初始角度应位于允许弧段内，避免模拟开始时强制纠偏。

- 回到目标角度选 **Use Spring** 并设阻尼，维持目标角速度选 **Use Motor** 并限制力。一次使用一种驱动。

- 多自由度用 **Configurable Joint**。Axis 与 Secondary Axis 定义关节坐标系，逐轴将平移与转动设为 Locked、Limited 或 Free。
