---
name: blender-fluid-domain-flow
title: "流体域、流动行为与自适应时间步长"
description: "按源厚度设域分辨率，用时间步长处理高速流动和障碍碰撞。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["流体", "域", "流", "效果器", "CFL"]
sources:
  - title: "Blender 4.5 · 设置"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/domain/settings.html"
  - title: "Blender 4.5 · 流"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/flow.html"
  - title: "Blender 4.5 · 效果器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/fluid/type/effector.html"
---

# 流体域、流动行为与自适应时间步长

域定义模拟栅格，流在栅格内添加或移除介质，效果器约束运动。

- 按 **Ctrl+A → 缩放** 应用缩放。在外包网格选 **物理属性 → 流体 → 类型 → 域**，指定 **气体** 或 **液体**，让源位于边界内。

- 单元尺寸约为域最长边除以 **细分精度**。4 m、128 等分时约为 3.1 cm。发射体厚度应覆盖多个单元。

- 源物体选 **流体 → 流**，**流体类型** 与域匹配。**几何数据** 提供初始体积，**流入** 持续发射，**流出** 移除流体。

![同一源覆盖的网格单元](./assets/controls.svg)

- 障碍物选 **流体 → 效果器 → 碰撞**。薄挡面可增加 **表面厚度**，窄缝需预留新增的碰撞距离。

- 在域 **设置** 启用 **自适应时间步长**。高速运动一步跨过障碍时，降低 **CFL 编号** 并提高 **时间步长最大值**。改栅格或时间后重新计算缓存。
