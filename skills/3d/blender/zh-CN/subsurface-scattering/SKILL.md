---
name: blender-subsurface-scattering
title: "次表面散射的权重、RGB 半径与缩放"
description: "分开控制漫反射混合量与各通道散射距离，选择 Cycles 散射算法。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["次表面散射", "原理化 BSDF", "随机游走", "半径"]
sources:
  - title: "Blender 4.5 · 原理化 BSDF"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · 次表面散射 (SSS)"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/sss.html"
---

# 次表面散射的权重、RGB 半径与缩放

权重控制漫反射成分中进入表面下方的比例，半径和缩放控制传播距离。

- 在 **着色器编辑器 → 原理化 BSDF → 次表面** 把 **权重** 从 **0** 提向 **1**。单独观察时金属度与透射权重设为 0。

- **半径** 三项依次对应红、绿、蓝。相同数值指定相等的名义距离，增大红通道可让红光更深入阴影。

- 名义距离等于 **半径 × 缩放**。以米为单位时，`(1, 0.5, 0.25) × 0.002` 对应 **2、1、0.5 mm**。按实际厚度设置并统一物体缩放。

![各通道散射距离](./assets/controls.svg)

- Cycles 中 **克里斯坦森-伯利** 近似计算散射。**随机游走** 追踪内部路径，适合弯曲薄区，需封闭网格并清除内部重面。

- 独立着色时按 **Shift+A** 搜 **次表面散射 (SSS)**，接 **材质输出 → 表面**。需单独遮罩时用 **混合着色器**，避免漫反射贡献重复叠加。
