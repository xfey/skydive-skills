---
name: blender-uv-udim-tiles
title: "UDIM 分块编号、UV 偏移与文件名标记"
description: "整格移动孤岛，用同一图像数据块管理多张编号纹理。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["UDIM", "UV 编辑器", "拼贴", "图像纹理"]
sources:
  - title: "Blender 4.5 · UDIM"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/meshes/uv/workflows/udims.html"
  - title: "Blender 4.5 · 图像设置"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/image/image_settings.html"
---

# UDIM 分块编号、UV 偏移与文件名标记

UDIM 每行十列。从零开始计列 u 和行 v，编号为 `1001 + u + 10v`。

- 在图像编辑器选 **图像 → 新建 → 拼贴**，指定分块尺寸，新图从 **1001** 开始。

- 打开 **N → 图像 → UDIM分块 → +**，指定起始编号和数量。勾选 **填充** 或保存前用 **填充分块**，空块没有可写像素。

- 编辑模式选面，在 UV 编辑器选完整孤岛。**G X 1** 右移一列，**G Y 1** 上移一行，从 1001 分别到 1002 和 1011。

![从 1001 分块移动](./assets/controls.svg)

- 在 **着色器编辑器 → 图像纹理** 选拼贴图像，配合对应的 **UV 贴图**。若输入矢量先取小数部分，坐标会全部回到 1001。

- 用 **图像 → 另存为** 保存为 `color.<UDIM>.png`。另一标记 `<UVTILE>` 从 1 起算，1011 对应 `u1_v2`。
