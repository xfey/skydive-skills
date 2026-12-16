---
name: unity-physics-materials
title: "物理材质摩擦、弹性与合并规则"
description: "根据两个接触碰撞体的物理材质推算摩擦与反弹系数。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "Physics Material", "Friction", "Bounciness", "Combine"]
sources:
  - title: "Unity 6 · 创建并应用自定义物理材质"
    url: "https://docs.unity3d.com/cn/current/Manual/create-apply-physics-material.html"
  - title: "Unity 6 · 物理材质资源参考"
    url: "https://docs.unity3d.com/cn/current/Manual/class-PhysicsMaterial.html"
---

# 物理材质摩擦、弹性与合并规则

**Assets → Create → Physics Material**

根据两个接触碰撞体的物理材质推算摩擦与反弹系数。

- 选择三维物理材质资源，拖到实际表面的 **Collider → Material**。Mesh Renderer 材质另管外观。

- **Static Friction** 抵抗开始滑动，**Dynamic Friction** 抵抗持续滑动。可在相同斜度上比较。

- **Bounciness** 从 0 的无反弹到 1 的近弹性响应。求解器限制会影响实际回弹高度。

![Average 均值 0.5 · Multiply 乘积 0.16 · Maximum 最大值 0.8](./assets/controls.svg)

- 分别设置 **Friction Combine** 与 **Bounce Combine**。Average 求均值，Multiply 取乘积，Minimum 或 Maximum 取极值。

- 数值 0.2 和 0.8 的均值为 0.5，乘积为 0.16。模式冲突时优先级从高到低为 Maximum、Multiply、Minimum、Average。

- 检查接触双方。共享资源修改会影响所有引用者。低速反弹还取决于 **Project Settings → Physics → Bounce Threshold**。
