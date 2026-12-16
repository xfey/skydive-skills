---
name: pixelmator-pro-layered-export
title: "PSD、SVG 与 PDF 的图层和色彩保留"
description: "按图层可编辑性、矢量几何与拼合外观选择格式，处理输出描述文件。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["PSD", "SVG", "PDF", "颜色描述文件"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中导出照片、视频和文稿"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixa7f02d291/mac"
  - title: "在 Mac 版 Pixelmator Pro 中更改图像的颜色描述文件"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixb20fc44a5/mac"
  - title: "Export and share images"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/export-and-share-images"
---

# PSD、SVG 与 PDF 的图层和色彩保留

1. 先保存分层 `.pxd` 主文稿。选“文件 > 导出”（⌘E），设定目标位置并打开“格式”。导出会生成独立交付文件。

2. 选“Photoshop 文稿”（`.psd`）交换图层。针对 Apple 专业应用优化的选项可将形状、效果或调整栅格化。优先保留结构时关闭该选项。

3. 若格式没有描述文件菜单，而交付要求指定 RGB 空间，先在副本中用“图像 > 颜色描述文件”（⇧⌘K）匹配目标。仅指定标签可能改变外观。

![PSD 图层 / SVG 路径 / 拼合 PDF](./assets/diagram.svg)

4. 可缩放路径用 SVG。对方缺少字体时，在文字副本上选“格式 > 转换为形状”。嵌入的像素内容仍有固定分辨率。

5. PDF 可指定尺寸和颜色描述文件。开启拼合图层可输出单张位图，关闭则可保留矢量内容。用接收方的查看器检查复杂效果。

6. 印刷前按 `⌘Y` 对照目标描述文件软打样。软打样预览转换结果，交付颜色的解释由导出文件的描述文件决定。
