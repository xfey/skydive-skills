---
name: pixelmator-pro-web-compression
title: "为网页导出与压缩预览"
description: "比较 WebP、JPEG 和 PNG 压缩，控制 sRGB 转换，定位 AVIF 与 HEIC 输出。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["为网页导出", "WebP", "PNG", "AVIF", "HEIC"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中为网页导出文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixdae75632d/mac"
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "Export an image or video for the web"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images/export-an-image-or-video-for-the-web"
---

# 为网页导出与压缩预览

1. 选“文件 > 为网页导出”（`K` 或 ⇧⌘E），也可从“共享”按钮打开。连按缩略图下的文件名，重新命名并选择输出类型。

2. JPEG 或 WebP 可降低“质量”减小文件。按住 ⌃ 点按画布，切换隐藏或显示优化预览，对照细边和渐变。

3. PNG 可先启用“使用高级压缩”。“使用 256 色调色盘”减少颜色数量，可能产生色带。启用前检查半透明边缘。

![完整色调 / 限制色数 / 压缩色块](./assets/diagram.svg)

4. 点按“添加格式”比较多个输出。通过“设置”按钮及其菜单中的加号保存当前组合，命名预置后按 Return。

5. 网页导出默认转为 sRGB。要沿用源色彩空间，打开“更多”，取消选择“转换为 sRGB”。网页导出会移除元数据。

6. 要保留元数据，或要在“格式”中选择 AVIF、HEIC，使用标准“文件 > 导出”（⌘E）对话框。
