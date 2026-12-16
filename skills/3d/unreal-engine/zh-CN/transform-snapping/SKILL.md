---
name: unreal-engine-transform-snapping
title: "网格步长、表面对齐与落地"
description: "分别设置平移、旋转、缩放步长，并控制沿表面的摆放方式。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Grid Snapping", "Surface Snapping", "End"]
sources:
  - title: "Epic Games · 虚幻引擎中的Actor对齐"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/actor-snapping-in-unreal-engine?application_version=5.6"
---

# 网格步长、表面对齐与落地

**关卡视口工具栏 → 对齐 → 网格与表面控件**

分别设置平移、旋转、缩放步长，并控制沿表面的摆放方式。

- 按 **W / E / R** 切换移动、旋转、缩放。点击各网格图标开关对齐，点击旁边数值选择步长。

- 默认单位下平移步长100对应1米。旋转步长15°时，六步转过直角。

- 在**编辑器偏好设置 → 关卡编辑器 → 视口 → 对齐**中编辑步长数组、二次幂网格和旧版百分比缩放。默认缩放步长采用加法。

![100厘米 / 移动 · 15° × 6 / 旋转 · 沿法线 / 表面偏移](./assets/controls.svg)

- 拖动时启用**表面对齐**。用**旋转到表面法线**跟随坡度，用**表面偏移**留出间距。

- 按 **End** 向下对齐一次。若Actor悬空或陷入表面，检查承托网格体的碰撞形状。
