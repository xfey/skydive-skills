---
name: sketchup-photoreal-materials
title: "PBR 贴图与写实材质"
description: "在 SketchUp 2025 及以后版本中设置环境光下的金属度、粗糙度和表面细节。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["写实材质", "PBR", "粗糙度", "金属度", "法线"]
sources:
  - title: "SketchUp · Editing Materials"
    url: "https://help.sketchup.com/zh-cn/sketchup/editing-materials"
  - title: "SketchUp · Face Styles"
    url: "https://help.sketchup.com/zh-cn/face-style"
  - title: "SketchUp · Adding an Environment to a Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/adding-environment-to-models"
---

# PBR 贴图与写实材质

**视图 → 面样式 → 逼真材质**（Photoreal Materials，2025 起）显示物理渲染贴图。选明暗分区清晰的**环境**观察反射。

- 按 `B` 取样，打开**材质 → 编辑 → 写实纹理**。把各贴图放入对应通道，保持尺寸、方向和接缝与基础纹理一致。

- **金属度**增强金属质感，让反射带上基色。**粗糙度**决定反射扩散程度。低值高光锐利，高值反光宽而柔和。

![低粗糙度  ·  集中反射 · 高粗糙度  ·  扩散反射](./assets/controls.svg)

- 若原图表达光泽度，亮部代表更光滑的区域，可用**反转粗糙度**。固定相机并旋转环境观察效果。

- **法线**强度控制视觉凹凸，轮廓不随之变化。材质**环境光遮蔽**贴图使指定凹处变暗，与面设置中整个场景的接触阴影分开控制。
