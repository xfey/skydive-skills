---
name: lightroom-classic-export-sizing
title: "导出尺寸、色彩空间与输出锐化"
description: "导出将格式、像素限制、重采样与介质锐化应用到输出文件。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["导出", "调整图像大小", "sRGB", "输出锐化"]
sources:
  - title: "如何将 Lightroom Classic 文件导出到磁盘或 CD"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
  - title: "如何在 Lightroom Classic 中管理颜色"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/workspace/color-management.html"
  - title: "What PPI setting should I enter in the Export dialog? | The Lightroom Queen"
    url: "https://www.lightroomqueen.com/ppi-setting-enter-export-dialog/"
---

# 导出尺寸、色彩空间与输出锐化

按 **Cmd+Shift+E**（Windows **Ctrl+Shift+E**）打开**文件 > 导出**。选**硬盘**与输出文件夹。**原始文件**复制源数据，需要呈现编辑效果时选渲染格式。

1. 在**文件设置**中，普通屏幕可试 JPEG 品质 80–90 与 sRGB。继续编辑时选 16 位 TIFF 和接收软件支持的色彩空间。
2. 在**调整图像大小**中启用调整大小。**长边**适合横竖混排，**宽度和高度**按比例放入边界框。勾选**不放大**可避免放大小图。

![6000 × 4000 · 长边 2400 · 2400 × 1600](./assets/controls.svg)

3. 按像素指定时，改 ppi 不会改变像素总数。按英寸则**像素 = 英寸 × ppi**。6 × 4 英寸、300 ppi 对应 1800 × 1200 像素。
4. 按最终尺寸在**输出锐化**中选择屏幕、粗面纸或光面纸。在**元数据**中指定保留字段，可按需移除位置和人物信息。
