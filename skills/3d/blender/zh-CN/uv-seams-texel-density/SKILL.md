---
name: blender-uv-seams-texel-density
title: "罐体 UV 展开与纹素密度统一"
description: "把圆柱切成侧壁和端盖，统一孤岛比例，按贴图分辨率设置间隔。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["UV 展开", "缝合边", "纹素密度", "拼排孤岛"]
sources:
  - title: "Blender 4.5 · 缝合边"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/uv/unwrapping/seams.html"
  - title: "Blender 4.5 · UV 操作"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/editing/uv.html"
  - title: "Blender 4.5 · 编辑 UV"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/uv/editing.html"
  - title: "Blender 5.0 · UV 操作"
    url: "https://docs.blender.org/manual/zh-hans/5.0/modeling/meshes/editing/uv.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# 罐体 UV 展开与纹素密度统一

标签正面应连续。纵缝放到罐身背后，两个端盖分别沿边缘切开。

1. 按 **Ctrl+A → 缩放** 应用缩放。编辑模式选中两端环边和背面连接两环的一条纵向边链，按 **Ctrl+E → 标记缝合边**。
2. 全选面，按 **U → 展开 (共形)** 处理规则圆柱，或用 **F3** 搜索该命令。在 UV 编辑器中应能分辨一条侧壁与两个圆盘。
3. 新建 **2048 × 2048 UV 栅格图**，经 **图像纹理** 接入 **基础色**，在材质预览比较侧面和两端的格子大小。

![缝合边分布 · 背缝与端盖环边 · 侧壁与两个端盖](./assets/setup-uvcut.svg)

4. 在 UV 编辑器全选孤岛，执行`UV → 孤岛比例平均化`，让相同的表面长度占据相近的 UV 长度。
5. 执行`UV → 拼排孤岛`，按 **F9** 设置 **定距方法 → 分数**。2048 像素图的 8 像素边距从 **0.00390625**（8 ÷ 2048）起试。
6. 拼排会改变整体比例。若目标为 **512 像素/米**，这张图上 1 米长的边应占 **0.25 UV**。整体调好大小后，空间足够时关闭 **缩放** 再拼排。

![棋盘格对比 · 比例不一致 · 单位长度纹素数一致](./assets/result-density.svg)
