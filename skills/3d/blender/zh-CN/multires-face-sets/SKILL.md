---
name: blender-multires-face-sets
title: "多级精度雕刻与面组隔离"
description: "按材质划分护甲面组，隔离单块面板，分级处理轮廓与接缝细节。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["雕刻", "多级精度", "面组", "护甲"]
sources:
  - title: "Blender 4.5 · 多级精度修改器"
    url: "https://docs.blender.org/manual/zh-hans/4.5/modeling/modifiers/generate/multiresolution.html"
  - title: "Blender 4.5 · 面组"
    url: "https://docs.blender.org/manual/zh-hans/4.5/sculpt_paint/sculpting/editing/face_sets.html"
  - title: "Grant Abbitt · Blender Character Creator for Video Games"
    url: "https://www.gamedev.tv/courses/blender4-character-creator"
---

# 多级精度雕刻与面组隔离

用相邻甲片已分配不同材质的四边面底模，每细分一级面数约变为四倍。

1. 先定好拓扑，在会生成几何的修改器之前添加`修改器 → 多级精度`，点两次 **细分**。
2. 进雕刻模式，用`面组 → 初始化面组 → 按材质`，不同材质槽生成不同色块。已有 UV 分区也可按 UV 缝合边划分。
3. 悬停目标甲片按 **Shift+H** 隔离面组。调整完甲片后按 **Option+H**（Windows **Alt+H**）显示全部。

![雕刻范围 · 材质边界 · 单独显示甲片](./assets/setup-sets.svg)

4. 把 **雕刻** 设为 **1**，用大半径抓起笔刷调轮廓。按 **Option+1 / 2**（Windows **Alt+1 / 2**）降级或升级。
5. 物体模式再细分一次，回到 **雕刻 3** 刻窄槽。让槽宽跨过数条网格边，避免锯齿。
6. 设 **层级 视图 1、渲染 3**，排场景时更轻，**F12** 保留细节。只有成图缺沟槽时检查渲染级别。

![细节分级 · 第 1 级 / 轮廓 · 第 2 级 / 甲片边缘 · 第 3 级 / 沟槽](./assets/result-stack.svg)
