---
name: macos-preview-export-formats
title: "扩展导出格式与 TIFF 压缩"
description: "显示较早格式，并按需选择质量、透明度或无损压缩。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["格式", "OpenEXR", "TIFF", "压缩"]
sources:
  - title: "转换图像文件类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1012/mac"
  - title: "导出 PDF 或图像 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw0e8da223/mac"
---

# 扩展导出格式与 TIFF 压缩

显示较早格式，并按需选择质量、透明度或无损压缩。

1. `文件 > 导出`中的**格式**通常提供 HEIC、JPEG、JPEG-2000、PDF、PNG 和 TIFF。OpenEXR 也可能直接出现在常规列表中。

2. 先按住 `⌥` **再点按**“格式”菜单，可显示其他编码器。若当前版本支持，可在此查找 ICNS、Photoshop（PSD）、SGI 或 TGA。

3. 选项取决于 macOS 版本和源图像。能读取某种格式不代表可以导出该格式，也不保证保留 Photoshop 图层。

![格式 · ⌥ 点按  /  JPEG · 质量  /  TIFF · LZW](./assets/diagram.svg)

4. JPEG 与 JPEG-2000 提供**质量**控制。降低质量通常能缩小文件。透明抠图选 PNG，若显示 **Alpha** 则保持勾选。

5. 选 TIFF 后，若有**压缩**菜单，选**无**会保存未压缩的图像数据。若提供 LZW 或 ZIP，可无损压缩，纯色区域较多时通常更有效。

6. 换名保存。反复打开并有损导出 JPEG，即使质量设置一致也可能累积失真。
