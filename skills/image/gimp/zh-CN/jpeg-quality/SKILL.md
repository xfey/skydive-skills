---
name: gimp-jpeg-quality
title: "JPEG 质量、色度抽样与预览"
description: "在有损导出中权衡文件大小、边缘细节与颜色分辨率。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["JPEG", "不透明底", "色度抽样", "细节预览", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export Image as JPEG"
    url: "https://docs.gimp.org/3.0/zh_CN/file-jpeg-export.html"
  - title: "GIMP 3.0 — 进一步缩小文件大小"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-web-reducing-file-size.html"
---

# JPEG 质量、色度抽样与预览

JPEG 不支持透明度。明确放置不透明底层可控制半透明边缘下方的颜色。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 设最终像素尺寸，添加目标底色，输入 **.jpg**。常规网页可用 sRGB 副本。
2. 启用图像窗口预览，在 100% 比较 **80–95** 附近的质量和预计文件大小。
3. 打开高级选项。**4:4:4** 保留完整色度样本，适合清晰彩边。**4:2:0** 降低色度分辨率以减小文件。

![不透明底 · 色度抽样 · 细节预览](./assets/diagram.svg)

4. 渐进编码可分次显示越来越清晰的图像。优化会改变编码效率，与质量滑块分开控制。
5. 嵌入所需配置，检查 EXIF、XMP 和 IPTC 选项。修改时回到 XCF 以避免反复压缩 JPEG。
