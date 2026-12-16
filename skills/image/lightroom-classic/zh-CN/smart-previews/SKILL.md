---
name: lightroom-classic-smart-previews
title: "智能预览与离线修改照片"
description: "智能预览是缩小的 DNG 代理，原片离线时仍可在同一目录中修改照片。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["智能预览", "离线", "DNG", "预览"]
sources:
  - title: "如何在 Photoshop Lightroom Classic 中使用智能预览查看和编辑照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/viewing-photos/lightroom-smart-previews.html"
  - title: "如何在 Lightroom Classic 中指定导入选项"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/import-photos/photo-video-import-options.html"
  - title: "Lightroom 性能优化"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/technical-support/performance-guidelines/optimize-performance-lightroom.html"
---

# 智能预览与离线修改照片

选中在线原片，执行**图库 > 预览 > 构建智能预览**。导入时可在**文件处理**中勾选**构建智能预览**。

1. 查看直方图下方状态。**原始照片 + 智能预览**表示两者都有。标准和 1:1 预览用于图库浏览，不能代替修改照片所需的源文件。
2. 将 **Smart Previews.lrdata** 与目录放在一起。断开原片盘后按 **D** 修改照片。智能预览长边最多 2560 像素。

![原片与代理 · 离线编辑 · 原尺寸导出](./assets/controls.svg)

3. 按原路径接回磁盘，目录调整会自动作用于原片。用原片在 100% 下判断锐化和噪点，再按原尺寸输出。
4. **图库 > 预览 > 放弃智能预览**可释放代理空间，编辑仍在目录中。仍需离线处理的照片应保留代理。
