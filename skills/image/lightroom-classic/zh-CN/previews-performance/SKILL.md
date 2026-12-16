---
name: lightroom-classic-previews-performance
title: "图库预览、Camera Raw 高速缓存与磁盘占用"
description: "图库预览大小决定浏览开销，Camera Raw 高速缓存容量影响修改照片时的重复渲染。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["预览", "高速缓存", "性能", "1:1"]
sources:
  - title: "如何在 Lightroom Classic 中指定导入选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "Lightroom 性能优化"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"
  - title: "如何在 Photoshop Lightroom Classic 中使用智能预览查看和编辑照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
---

# 图库预览、Camera Raw 高速缓存与磁盘占用

在**导入 > 文件处理 > 构建预览**选**嵌入与附属文件**快速查看相机预览，或选**标准**由 Lightroom 渲染。嵌入预览被替换时颜色可能变化。

1. 在 **Lightroom Classic > 目录设置**（Windows **编辑 > 目录设置**）打开预览设置。标准预览大小选自动，或接近屏幕长边像素数。
2. 需逐张查焦时在网格多选，执行**图库 > 预览 > 构建 1:1 预览**，以预处理时间和磁盘换取更快的原大浏览。

![嵌入式 · 标准 · 1 : 1](./assets/controls.svg)

3. 可指定 1:1 预览自动丢弃周期，或选片后执行**图库 > 预览 > 放弃 1:1 预览**。离线修图用的智能预览单独管理。
4. 在**首选项 > 性能 > Camera Raw 高速缓存设置**选择高速本地磁盘，反复修改大量 Raw 时可调高上限。此缓存供修改照片模块使用，独立于图库预览。
