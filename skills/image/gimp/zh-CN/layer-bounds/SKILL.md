---
name: gimp-layer-bounds
title: "图层边界与绘画时自动扩展"
description: "给现有像素留出空间，或让绘画工具在触边时扩展图层。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层边界大小", "扩展图层", "图层到图像大小", "偏移量", "图层合成"]
sources:
  - title: "GIMP 3.0 — Layer Boundary Size"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-resize.html"
  - title: "GIMP 3.0 — Layers to Image Size"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-resize-to-image.html"
  - title: "GIMP - GIMP 3.0 Release Notes"
    url: "https://www.gimp.org/release-notes/gimp-3.0.html"
---

# 图层边界与绘画时自动扩展

图层可小于画布。改变图层边界会增减可用区域，已有像素保持原比例。

`图层 > 图层边界大小`

1. 开启`视图 > 显示图层边界`。笔触在某条边停止时，比较图层矩形和活动选区。
2. 输入新宽高。用位置预览或居中控件把新增空间分配到现有像素周围。
3. 带透明通道时新增空间可填透明。边界缩进已有内容时可能丢弃对应侧的像素。

![图层范围 · 扩展 · 画布大小](./assets/diagram.svg)

4. 用`图层 > 图层到图像大小`使选中图层与画布同大。此命令可能裁掉画布外的像素。
5. 3.0 在支持的绘画工具选项勾选**扩展图层**，边画边扩大图层。2.10 需先扩大边界。
