---
name: blender-rigid-body-stack
title: "刚体堆叠稳定性与缓存烘焙"
description: "选择碰撞形状，分别调整时间子步与解算迭代，烘焙堆叠落体。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 刚体堆叠稳定性与缓存烘焙

用有厚度的地板和 20 厘米积木做测试。即使外观有小倒角，碰撞仍可用方框近似。

1. 按 **Ctrl+A → 缩放** 应用缩放。各积木原点设在几何中心，第 **1** 帧彼此留小缝。
2. 给地板启用`物理 → 刚体`，类型选 **被动**，碰撞形状选 **方框**。积木设为 **活动** 刚体，形状同样用方框，每块 **1 kg**。
3. 不规则实心件用 **凸壳**。凸壳会封住凹口，静止的空心滑槽应使用被动 **网格** 碰撞，保留通道。

![碰撞形状 · 凸壳封住凹口 · 网格沿滑槽内壁](./assets/setup-hull.svg)

4. 在`场景 → 刚体世界环境`把 **每帧子步数** 从 **10** 提到 **20** 处理穿透。更短的时间间隔能捕捉快速接触。
5. 堆叠受压抖动时把 **解算器迭代次数** 从 **10** 提到 **25**。继续加之前检查首帧碰撞边距是否重叠。
6. 在`刚体世界环境 → 缓存`设 **1–180**，回起点 **烘焙**。改质量或形状后 **删除烘焙**，从第 1 帧重新解算。

![稳定性调节 · 漏碰撞 / 每帧子步数 · 堆叠抖动 / 迭代次数 · 世界缓存 / 1–180](./assets/result-stack.svg)
