---
name: blender-rigid-body-stack
title: "刚体碰撞形状、每帧子步与解算器迭代"
description: "按碰撞遗漏与接触抖动分别调节时间精度和解算精度，烘焙刚体世界环境缓存。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["刚体", "碰撞", "解算器", "缓存", "模拟"]
sources:
  - title: "Blender 4.5 · 碰撞"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/rigid_body/properties/collisions.html"
  - title: "Blender 4.5 · 刚体世界环境"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/rigid_body/world.html"
  - title: "Blender 4.5 · 烘焙物理模拟"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/baking.html"
---

# 刚体碰撞形状、每帧子步与解算器迭代

碰撞代理决定接触形状，可将显示细节与模拟复杂度分开控制。

- 调整碰撞边距前按 **Ctrl+A → 缩放**。凸壳原点放在预期质心，起始帧避免穿插。

- 在 **物理属性 → 刚体** 中，固定碰撞体选 **被动**，模拟运动选 **活动**。矩形包围体的碰撞形状选 **方框**。

- **凸壳** 适合不规则实体，会封住凹口。被动 **网格** 可保留凹面，计算成本较高。

![碰撞形状 · 凸壳封住凹口 · 网格保留凹面](./assets/setup-hull.svg)

- 在`场景 → 刚体世界环境`把 **每帧子步数** 从 **10** 提到 **20** 处理穿透。更短的时间间隔能捕捉快速接触。

- 接触处受压抖动时把 **解算器迭代次数** 从 **10** 提到 **25**。继续加之前检查首帧碰撞边距是否重叠。

- 在`刚体世界环境 → 缓存`设 **1–180**，回起点 **烘焙**。改质量或形状后 **删除烘焙**，从第 1 帧重新解算。

![稳定性调节 · 漏碰撞 / 每帧子步数 · 堆叠抖动 / 迭代次数 · 世界缓存 / 1–180](./assets/result-stack.svg)
