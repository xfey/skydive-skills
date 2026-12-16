---
name: blender-procedural-edge-wear
title: "Cycles 尖锐度、颜色渐变阈值与噪波遮罩"
description: "分别控制凸度与噪波的阈值，将两路遮罩相乘驱动着色器混合。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["Cycles", "尖锐度", "边缘磨损", "颜色渐变", "噪波纹理"]
sources:
  - title: "Blender 4.5 · 几何节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/input/geometry.html"
  - title: "Blender 4.5 · 噪波纹理"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/textures/noise.html"
  - title: "Blender 4.5 · 原理化 BSDF"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# Cycles 尖锐度、颜色渐变阈值与噪波遮罩

尖锐度逐顶点估算曲率。倒角保留几段细分，遮罩才有过渡空间。

- 选择 **Cycles** 和渲染预览。在着色器编辑器按 **Shift+A** 添加 **几何数据** 和 **颜色渐变**，连接 **尖锐度 → 系数**。

- 将渐变经 **自发光** 着色器接到 **材质输出 · 表面** 预览。黑标先放 **0.50**，白标放 **0.56** 附近，再移动到只有凸边亮起。

- 把 **纹理坐标 → 物体** 接入 **噪波纹理**。单位缩放下可试 **缩放 45、细节 3**。系数接第二条渐变，黑白标放在 **0.43 / 0.58**。

![两张遮罩 · 相乘 · A · 相乘 · B · 表面](./assets/setup-net.svg)

- 两路渐变接入 **运算 → 相乘**，结果接 **混合着色器** 的系数。

- 接入两个 BSDF，混合结果接表面。系数 **0** 选第一路，**1** 选第二路。反转曲率渐变即可改选凹陷区域。

- 噪波渐变的黑标右移会减小覆盖面积。改变细分级别后重新校准曲率阈值。

![组合遮罩 · 仅曲率 · 曲率 × 噪波](./assets/result-wear.svg)
