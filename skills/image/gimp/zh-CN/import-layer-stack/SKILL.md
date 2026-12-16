---
name: gimp-import-layer-stack
title: "作为图层打开与多文件堆叠"
description: "把多个文件导入同一图像，处理大小不同的图层边界。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["作为图层打开", "来源文件", "图层顺序", "画布边界", "图层合成"]
sources:
  - title: "GIMP 3.0 — Open as Layers…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-open-as-layer.html"
  - title: "GIMP 3.0 — Fit Canvas to Layers"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-resize-to-layers.html"
  - title: "GIMP 3.0 — 移动"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-move.html"
---

# 作为图层打开与多文件堆叠

作为图层打开会使用当前图像作为目标，原画布尺寸仍是初始输出边界。

`文件 > 作为图层打开`，快捷键 **Cmd+Option+O**（Windows/Linux 为 **Ctrl+Alt+O**）

1. 先激活目标标签。按 **Shift** 连选文件，或按 **Cmd**（Windows/Linux 为 **Ctrl**）逐项切换。
2. 导入后在图层中核对顺序。拖动各行排序，制作动画或合成前先重命名。
3. 启用`视图 > 显示全部`查看画布外的部分。用`图像 > 画布适配图层`纳入全部尺寸。

![来源文件 · 图层顺序 · 画布边界](./assets/diagram.svg)

4. 精确对齐时按 **M** 移动选中图层。暂时降低上层不透明度以比较对应边缘。
5. 将分层结果保存为 XCF。导入的像素是嵌入副本，来源文件以后有修改需重新导入。
