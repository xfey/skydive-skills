---
name: affinity-photo-quick-vector-masks
title: "快速蒙版、像素不透明度与矢量路径"
description: "绘制临时选区，将半透明过渡存入蒙版，或用可编辑矢量轮廓控制显示范围。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["Alpha", "选取项", "快速蒙版", "像素蒙版", "矢量蒙版"]
sources:
  - title: "Affinity Photo 2 · 使用快速蒙版将选取项作为图层编辑"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Selections/editSelectionAsLayer.html"
  - title: "Affinity Photo 2 · 图层蒙版"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/LayerMasks.html"
  - title: "Affinity Photo 2 · 来自图层/光度的像素选取项"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Selections/selections_fromlayers.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 快速蒙版、像素不透明度与矢量路径

绘制临时选区，将半透明过渡存入蒙版，或用可编辑矢量轮廓控制显示范围。

1. **⌘ 单击**（**Ctrl+单击**）图层缩略图按不透明度选取。加按 **⌥**（**Alt**）则按光度选取。按 **Q** 进入 **快速蒙版**，也可从空选区开始。选区虚线仅勾勒选中程度超过 50% 的区域。

2. 默认红色覆盖表示排除区域。按 **B** 用白色添加、黑色扣减、灰色部分选取。**显示为** 只改变预览。

![快速蒙版、像素不透明度与矢量路径 · 快速蒙版 · 像素蒙版 · 矢量蒙版](./assets/controls.svg)

3. 再按 **Q**，选中目标图层并执行 **图层 > 新建蒙版图层**。要修改过渡，选中蒙版缩略图后绘制或拖出渐变。

4. 要制作矢量蒙版，用 **钢笔工具** 绘制闭合形状，将其图层拖到目标缩略图上。编辑路径可移动边界，**释放蒙版** 可再次分离。独立的蒙版影响下方所有图层。
