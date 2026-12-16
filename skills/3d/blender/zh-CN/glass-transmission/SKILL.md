---
name: blender-glass-transmission
title: "玻璃 BSDF、透射权重与折射限制"
description: "控制界面反射、糙度与光学厚度，分别设置 Cycles 和 EEVEE 的追踪参数。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["玻璃 BSDF", "透射", "折射率", "光线追踪"]
sources:
  - title: "Blender 4.5 · 玻璃 BSDF"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/glass.html"
  - title: "Blender 4.5 · 原理化 BSDF"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · 材质"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/eevee/material_settings.html"
  - title: "Blender 4.5 · 光程"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/render_settings/light_paths.html"
---

# 玻璃 BSDF、透射权重与折射限制

玻璃同时产生反射和折射。Alpha 控制覆盖率，无法设定折射方向。

- 着色器编辑器按 **Shift+A** 添加 **玻璃 BSDF**，接 **材质输出 → 表面**。分层材质用 **原理化 BSDF → 透射 → 权重 1**，**金属度 0**。

- 无色透射用白色。**折射率(IOR) 1.5** 时从空气垂直入射约反射 **4%**。**糙度** 从 0 提至 0.2 可模糊透射细节。

- 封闭实体在编辑模式全选按 **Shift+N** 统一朝外。将 **体积吸收** 接入 **体积**，使着色随光程加深。

![封闭壳体的两个界面](./assets/controls.svg)

- 在 **Cycles → 光程 → 最多反弹次数** 中，每层简单封闭壳体预留两次透射，**透射** 和 **总数** 都要容纳完整光路。

- EEVEE 在 **渲染属性 → 光线追踪** 开启追踪。**材质 → 设置 → 表面** 选 **抖动** 并启用 **光线追踪透射**。屏幕追踪超出可见深度后回退到探头。
