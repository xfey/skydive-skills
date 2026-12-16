---
name: inkscape-bitmap-import
title: "嵌入与链接位图"
description: "控制位图存储方式、初始物理尺寸与像素插值。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["导入", "嵌入", "链接", "图片 DPI"]
sources:
  - title: "Inkscape · 入门指南 · Importing Pictures into a Document"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/import-pictures.html"
  - title: "Inkscape · 1.4.2 源码 · gdkpixbuf-input.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/gdkpixbuf-input.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 嵌入与链接位图

控制位图存储方式、初始物理尺寸与像素插值。

1. 按 **⌘I**（**Ctrl+I**）执行**文件 → 导入**放置位图。选**嵌入**将数据写入 SVG，文档体积随之增大。

2. 选**链接**保留外部引用。移动 SVG 后仍需能访问原路径。失效链接无法为白描提供像素。

![嵌入与链接位图 · 原始像素 · 嵌入 · 链接](./assets/controls.svg)

3. 在**图片 DPI**中选择从文件读取或使用默认导入分辨率。初始英寸宽度等于像素宽度除以 DPI。后续缩放会改变有效分辨率。

4. 选平滑渲染获得插值边缘，选块状渲染保留像素阶梯。两者均保留原位图的像素尺寸。
