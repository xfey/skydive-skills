---
name: pixelmator-pro-web-slices
title: "图层切片与一至三倍图资源"
description: "混合使用画布和图层切片，分别设置格式、文件名后缀和倍率。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["切片", "为网页导出", "缩放比例"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中将文稿划分为切片用于网页导出"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix11e423acc/mac"
  - title: "在 Mac 版 Pixelmator Pro 中为网页导出文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixdae75632d/mac"
  - title: "Mac 版 Pixelmator Pro 中的键盘快捷键和手势"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pix71a3304c4/mac"
  - title: "Export an image or video for the web"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images/export-an-image-or-video-for-the-web"
---

# 图层切片与一至三倍图资源

1. 打开“共享 > 为网页导出”（`K`）。在画布中拖出手动切片。按住 ⌃ 点按已有切片外的建议区域，选“升级为切片”。

2. 从“图层”边栏将图层或群组拖至“为网页导出”面板顶部生成图层切片。它与手绘切片可同时使用。

3. 拖动手动切片主体平移，用黑色控制柄改大小。连按面板中的项目重命名，拖动列表行改变重叠切片的前后顺序。

![1 倍 · 32 像素 / 2 倍 · 64 像素 / 3 倍 · 96 像素](./assets/diagram.svg)

4. 多选切片可共用设置。选 PNG、JPEG、GIF 或 WebP，缩放比例设为 1 倍。点按两次“添加格式”，分别设为 2 倍和 3 倍。

5. 为放大版本设“后缀” `@2x` 和 `@3x`。32 像素宽的切片输出宽度为 32、64、96 像素。位图放大无法恢复源图缺失的细节。

6. 点按“导出”输出全部。只导出部分时选中列表行，按住 ⌃ 点按其中一项并选“导出”。“删除切片”移除单个区域，“清除切片”移除全部。
