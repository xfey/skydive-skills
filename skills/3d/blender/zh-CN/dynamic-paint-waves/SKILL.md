---
name: blender-dynamic-paint-waves
title: "动态绘画的波浪源、阻尼与开放边界"
description: "用笔刷相交深度驱动画布顶点位移，控制波浪衰减与边界反射。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["动态绘画", "波浪", "画布", "笔刷", "阻尼"]
sources:
  - title: "Blender 4.5 · 笔刷"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/dynamic_paint/brush.html"
  - title: "Blender 4.5 · 画布"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/dynamic_paint/canvas.html"
  - title: "CG Cookie · Dynamic Paint tutorial"
    url: "https://www.youtube.com/watch?v=r7EUokATIl0"
---

# 动态绘画的波浪源、阻尼与开放边界

波浪移动的是画布顶点。笔刷覆盖范围内要有多个顶点，才能呈现局部起伏。

- 应用缩放，让栅格法向朝上。给栅格选择`物理 → 动态绘画 → 画布 → 添加画布`。

- 格式选 **顶点**，指定帧范围，**表面类型 → 波浪**，开启 **开放边界** 让波纹传出网格。

- 源网格选 **动态绘画 → 笔刷 → 添加笔刷**。源为 **网格体积** 时，只有进入封闭体积内的画布顶点受影响。

![笔刷深度 · 未接触 · 浸入 4 厘米](./assets/setup-waves.svg)

- 在 **笔刷 → 波浪** 选 **改变深度**，使波浪响应相交深度的变化。在不同帧调整笔刷位置，悬停位置按 **I** 插帧。

- 从首帧播放。**系数** 取负值可反转位移方向。出现尖峰时减少浸入深度或调低 **钳制波形** 的正值上限，增加画布阻尼可缩短尾迹。

- 将结束帧放在笔刷停止运动之后，留出衰减时间。在画布的 **动态绘画 → 缓存** 点 **烘焙**。

![边界响应 · 封闭 · 波纹反射 · 开放 · 波纹传出](./assets/result-wake.svg)
