---
name: blender-uv-seams-texel-density
title: "UV 展开：缝合边、孤岛比例平均化与拼排间距"
description: "选择展开算法，统一纹素密度，把像素边距换算为 UV 比例。"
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

# UV 展开：缝合边、孤岛比例平均化与拼排间距

缝合边指定切口，展开算法决定变形程度，比例平均化调整相对密度，拼排确定孤岛位置。

- 物体模式按 **Ctrl+A → 缩放**。编辑模式选边，按 **Ctrl+E → 标记缝合边** 或 **F3** 搜索。切开封闭区域，管状表面另加纵缝。

- 选面按 **U**。规则网格试 **展开 (共形)**，曲率变化大的区域试 **展开 (基于角度)**，**展开 (最小拉伸)** 通过迭代降低变形。

- 用 **图像纹理 → 基础色** 预览新建的 **UV 栅格图**。格子拉长表示有拉伸，方格大小不一表示密度不均。

![缝合边分布 · 背缝与端盖环边 · 侧壁与两个端盖](./assets/setup-uvcut.svg)

- 在 UV 编辑器按 **A** 全选孤岛，执行`UV → 孤岛比例平均化`，让相同的表面长度占据相近的 UV 长度。

- 执行`UV → 拼排孤岛`，也可在 UV 编辑器按 **F3** 搜 **拼排孤岛**，按 **F9** 设置 **定距方法 → 分数**。2048 像素图的 8 像素边距从 **0.00390625**（8 ÷ 2048）起试。

- 拼排会改变整体比例。若目标为 **512 像素/米**，这张图上 1 米长的边应占 **0.25 UV**。整体调好大小后，空间足够时关闭 **缩放** 再拼排。

![棋盘格对比 · 比例不一致 · 单位长度纹素数一致](./assets/result-density.svg)
