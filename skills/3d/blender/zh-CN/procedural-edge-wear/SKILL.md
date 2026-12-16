---
name: blender-procedural-edge-wear
title: "用 Cycles 尖锐度制作程序化掉漆"
description: "用凸边遮罩乘噪波，在倒角部件的漆面下露出不规则金属。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 用 Cycles 尖锐度制作程序化掉漆

尖锐度逐顶点估算曲率。倒角保留几段细分，遮罩才有过渡空间。

1. 选择 **Cycles** 和渲染预览。在着色器编辑器按 **Shift+A** 添加 **几何数据** 和 **颜色渐变**，连接 **尖锐度 → 系数**。
2. 将渐变经 **自发光** 着色器接到 **材质输出 · 表面** 预览。黑标先放 **0.50**，白标放 **0.56** 附近，再移动到只有凸边亮起。
3. 把 **纹理坐标 · 物体** 接入 **噪波纹理**。已应用缩放的 1 米道具可试 **缩放 45、细节 3**。系数接另一条渐变，黑白标设 **0.43 / 0.58**。

![两张遮罩 · 相乘 · A · 相乘 · B · 表面](./assets/setup-net.svg)

4. 两路渐变接入 **运算 → 相乘**，结果接 **混合着色器** 的系数。
5. 第一路接漆面 **原理化 BSDF**（金属度 **0**、糙度 **0.42**），第二路接裸金属（**1、0.25**），用混合结果替换预览着色器。
6. 要减少掉漆就右移噪波渐变的黑标。曲率预览若整面发亮，定好网格密度后再收紧第一条渐变。

![磨损遮罩 · 仅曲率 · 曲率 × 噪波](./assets/result-wear.svg)
