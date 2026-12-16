---
name: unity-collision-layers
title: "物理层碰撞矩阵与碰撞体覆盖"
description: "全局筛选三维接触组合，再检查碰撞体特例与触发器行为。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "Physics", "Layer Collision Matrix", "Collider", "Layer Overrides"]
sources:
  - title: "Unity 6 · 基于层的碰撞检测"
    url: "https://docs.unity3d.com/cn/current/Manual/LayerBasedCollision.html"
  - title: "Unity 6 · Physics"
    url: "https://docs.unity3d.com/cn/current/Manual/class-PhysicsManager.html"
---

# 物理层碰撞矩阵与碰撞体覆盖

**Edit → Project Settings → Tags and Layers → Layers**

全局筛选三维接触组合，再检查碰撞体特例与触发器行为。

- 命名用户层，在游戏对象检视面板顶部指定 **Layer**。复合碰撞体还需核对子级所在层。

- 三维使用 **Project Settings → Physics → Layer Collision Matrix**。二维物理有独立矩阵。

- 每格代表对称层对。取消交叉处勾选会双向禁止交互，对角格控制同层接触。

![Layer 对象分层 · Matrix 允许的层对 · Overrides 局部例外](./assets/controls.svg)

- 展开 **Collider → Layer Overrides**。**Include Layers** 添加例外，**Exclude Layers** 为该碰撞体排除层对。

- 双方决定冲突时比较 **Layer Override Priority**。高优先级生效，优先级相同且冲突时不产生接触。

- **Is Trigger** 将允许的重叠改为触发器交互，不产生实体响应。通过 **Window → Analysis → Physics Debugger** 查看实际形状。
