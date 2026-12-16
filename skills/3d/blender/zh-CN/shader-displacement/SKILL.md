---
name: blender-shader-displacement
title: "Cycles 置换的中间值、缩放与凹凸细节"
description: "把高度图换算成带符号偏移，决定哪些细节改变轮廓。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["置换", "凹凸", "Cycles", "中间值"]
sources:
  - title: "Blender 4.5 · 置换着色器节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/vector/displacement.html"
  - title: "Blender 4.5 · 置换"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/materials/components/displacement.html"
  - title: "Blender 4.5 · 材质设置"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/material_settings.html"
---

# Cycles 置换的中间值、缩放与凹凸细节

凹凸改变着色法向。真实置换移动采样点并改变轮廓。

- 选择 **Cycles**，着色器编辑器按 **Shift+A** 添加 **图像纹理** 和 **置换**。高度图设 **非色彩**，颜色接高度。

- 将 **置换** 输出接 **材质输出 → 置换**，表面保留 BSDF。高度图用 16 位或浮点数据减少阶梯。

- 偏移量为 `(高度 − 中间值) × 缩放`。**中间值 0.5、缩放 0.02** 时，0…1 对应 −0.01…+0.01 单位。只向外置换时中间值设 0。

![以 0.5 为中间值的偏移](./assets/controls.svg)

- 在 **材质属性 → 设置 → 表面 → 置换** 选择 **仅凹凸、仅置换** 或 **置换与凹凸**。组合模式以凹凸补足粗网格无法表现的细节。

- 渲染前用 **表面细分** 提供足够采样，需要保留平面边界时选简单细分。网格过疏时单独提高贴图分辨率无法细化轮廓。
