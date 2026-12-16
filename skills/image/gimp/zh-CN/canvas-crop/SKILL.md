---
name: gimp-canvas-crop
title: "剪裁边界与可恢复画布"
description: "缩小可见范围，在画布之外保留原始像素。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["剪裁", "删除剪裁的像素", "显示全部", "画布大小", "几何变换"]
sources:
  - title: "GIMP 3.0 — 剪裁"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-crop.html"
  - title: "GIMP 3.0 — Show All"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-view-show-all.html"
  - title: "GIMP 3.0 — Fit Canvas to Layers"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-resize-to-layers.html"
---

# 剪裁边界与可恢复画布

画布尺寸决定导出画面，图层边界可延伸到画布外。

`工具 > 变换工具 > 剪裁`，快捷键 **Shift+C**

1. 剪裁画布时关闭仅针对选中图层的选项。拖出框，固定宽高比或输入精确尺寸。
2. 保持**删除剪裁的像素**未勾选，按 **Enter**。XCF 会保留画布外的图层数据，2.10.20 起已有此功能。
3. 用`视图 > 显示全部`检查溢出内容。`图像 > 画布适配图层`把画布扩到所有图层的边界。

![剪裁框 · 画布外内容 · 适配图层](./assets/diagram.svg)

4. 确实要移除外部像素时才勾选删除。之后扩大画布无法重建已删像素。
5. 留边用`图像 > 画布大小`定位原内容。单独修改画布尺寸会保持像素比例。
