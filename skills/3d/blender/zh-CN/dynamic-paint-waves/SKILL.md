---
name: blender-dynamic-paint-waves
title: "动态绘画制作移动尾波"
description: "用移动笔刷激发顶点波浪，开放边界，缓存可重复播放的水面。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["动态绘画", "波浪", "画布", "笔刷", "尾波"]
sources:
  - title: "Blender 4.5 · 笔刷"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/dynamic_paint/brush.html"
  - title: "Blender 4.5 · 画布"
    url: "https://docs.blender.org/manual/zh-hans/4.5/physics/dynamic_paint/canvas.html"
  - title: "CG Cookie · Dynamic Paint tutorial"
    url: "https://www.youtube.com/watch?v=r7EUokATIl0"
---

# 动态绘画制作移动尾波

波纹精度取决于顶点间距。先试 4 米见方、201 × 201 个顶点的栅格，笔刷直径 30 厘米。

1. 应用缩放，让栅格法向朝上。给栅格选择`物理 → 动态绘画 → 画布 → 添加画布`。
2. 格式选 **顶点**，帧范围 **1–100**，**表面类型 → 波浪**，开启 **开放边界** 让波纹传出网格。
3. 球体选 **动态绘画 → 笔刷 → 添加笔刷**，源用 **网格体积**。下移球体，让底端穿过水面约 **4 厘米**。

![笔刷深度 · 未接触 · 浸入 4 厘米](./assets/setup-waves.svg)

4. 在 **笔刷 → 波浪** 选 **改变深度**。第 1 帧球体 **X −1 m**，第 65 帧 **X +1 m**，分别悬停位置属性按 **I** 插帧。
5. 从首帧播放。想让尾波隆起可试 **系数 −0.5**。出现尖峰时减少浸入深度或限制笔刷波幅，增加画布阻尼可缩短尾迹。
6. 在栅格的`动态绘画 → 缓存`点 **烘焙**。末尾留出 35 帧，球体停下后波纹继续衰减。

![边界响应 · 封闭 · 波纹反射 · 开放 · 波纹传出](./assets/result-wake.svg)
