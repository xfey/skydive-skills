---
name: blender-multires-face-sets
title: "多级精度雕刻与面组隔离控制"
description: "分别指定视图、雕刻与渲染层级，用面组可见性限定笔刷范围。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["雕刻", "多级精度", "面组", "可见性"]
sources:
  - title: "Blender 4.5 · 多级精度修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/multiresolution.html"
  - title: "Blender 4.5 · 面组"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/sculpting/editing/face_sets.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# 多级精度雕刻与面组隔离控制

每细分一次，四边面一分为四。面组划分表面区域，顶点仍保持连接。

- 先定好拓扑，在会生成几何的修改器之前添加`修改器 → 多级精度`，点两次 **细分**。

- 进雕刻模式，用`面组 → 初始化面组 → 按材质`，不同材质槽生成不同色块。已有 UV 分区也可用 **按UV缝合边** 划分。

- 全网格可见时悬停面组按 **Shift+H** 单独显示，**H** 隐藏悬停组，**Option+H**（Windows **Alt+H**）显示全部。

![雕刻范围 · 材质边界 · 单独显示面组](./assets/setup-sets.svg)

- 把 **雕刻** 设为 **1**，用大半径抓起笔刷调轮廓。按 **Option+1 / 2**（Windows **Alt+1 / 2**）降级或升级。

- 需要更细的纹理时回物体模式再细分一级。**雕刻 3** 下让最小细节也横跨数条边，减少锯齿。

- 已细分三级时可设 **层级 视图 1、渲染 3**，减轻物体模式的显示负担，**F12** 仍使用第三级细节。

![细节分级 · 第 1 级 / 轮廓 · 第 2 级 / 边缘 · 第 3 级 / 细节](./assets/result-stack.svg)
