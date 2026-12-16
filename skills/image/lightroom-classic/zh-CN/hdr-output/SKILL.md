---
name: lightroom-classic-hdr-output
title: "HDR 编辑、SDR 预览与增益图 JPEG 导出"
description: "HDR 输出保留标准白以上的亮度，并为 SDR 显示设备提供单独的呈现方式。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["HDR 输出", "SDR 预览", "JPEG", "AVIF"]
sources:
  - title: "在 HDR 中编辑和导出 - Lightroom Classic"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/hdr-output.html"
  - title: "如何将 Lightroom Classic 文件导出到磁盘或 CD"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/export-photos/export-files-disk-or-cd.html"
---

# HDR 编辑、SDR 预览与增益图 JPEG 导出

在**修改照片 > 基本 > HDR**为单张 Raw 或合并文件开启扩展编辑。需要已启用 HDR 的兼容屏幕才能看到实际亮部层次。

1. 扩展直方图中的竖分界线是 SDR 白点。向右每挡相对亮度翻倍，**+2** 表示参考白的四倍。

2. 调 **HDR 限制**设高光余量上限。启用**可视化 HDR**区分超过标准白的区域和超出屏幕能力的区域。

![SDR · 参考白 · HDR · +2 EV](./assets/controls.svg)

3. 启用 **SDR 显示预览**，用 SDR 设置压缩亮部并维持中间调亮度，再切回 HDR 比较。

4. 按 **Cmd+Shift+E**（Windows **Ctrl+Shift+E**）打开**文件 > 导出**。在**文件设置**为增益图 JPEG、AVIF 或 JPEG XL 启用 **HDR 输出**。仅导出 SDR 时使用 SDR 版本。
