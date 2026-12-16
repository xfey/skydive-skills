---
name: blender-camera-track-focus
title: "摄像机标准追踪轴、对焦距离与光圈"
description: "分别用约束目标和焦点物体控制镜头朝向与焦平面，可独立插帧。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["摄像机", "标准追踪", "景深", "移焦", "空物体"]
sources:
  - title: "Blender 4.5 · 摄像机"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cameras.html"
  - title: "Blender 4.5 · 标准追踪约束"
    url: "https://docs.blender.org/manual/zh-hans/4.5/animation/constraints/tracking/track_to.html"
---

# 摄像机标准追踪轴、对焦距离与光圈

标准追踪控制摄像机旋转，景深独立控制清晰范围。

- 物体模式按 **Shift+A → 空物体 → 纯轴** 创建两个独立空物体，分别控制朝向和焦点。

- 选摄像机，打开`物体约束 → 添加物体约束 → 标准追踪`。目标选朝向空物体，**追踪轴 −Z、向上 Y**。视线与世界 Z 轴平行时容易翻转。

- 在`摄像机数据 → 景深`将 **焦点物体** 设为第二个空物体。清空此项可直接输入 **距离**。

![双目标控制 · −Z 指向 Aim · 焦平面](./assets/setup-camera.svg)

- 选焦点空物体，每次调整深度后悬停 **N → 条目 → 位置** 按 **I** 插帧。拉开关键帧间距可放慢移焦。

- 对焦取轴向深度。平行于传感器移动时焦平面不变，沿摄像机 Z 轴移动才会移焦。

- 在 **光圈** 下把光圈值从 **2.8** 提至 **5.6**。焦距和对焦距离相同时，清晰范围会扩大。

![焦点转移 · 第 1 帧 · 前景 · 第 32 帧 · 后景](./assets/result-focus.svg)
