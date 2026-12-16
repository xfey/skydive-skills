---
name: gimp-tiff-pages
title: "TIFF 页面、压缩与 CMYK 输出"
description: "选择合成位图或多页 TIFF，指定印刷特性文件。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["TIFF", "图层堆叠", "TIFF 页面", "CMYK 配置", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export Image as TIFF"
    url: "https://docs.gimp.org/3.0/zh_CN/file-tiff-export.html"
  - title: "GIMP 3.0 — Soft-Proof Profile"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-image-soft-proof-profile-assign.html"
---

# TIFF 页面、压缩与 CMYK 输出

保存图层会从底层开始分别写成 TIFF 页面。只读第一页的软件可能只显示背景。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 输入 **.tif** 前设精度和打印分辨率。单张合成关闭**保存图层**。
2. 多页时启用保存图层。核对页面顺序与图层边界，有些软件会忽略偏移。
3. 无损压缩可用 LZW 或 Deflate。还需编辑的中间文件避免 JPEG 压缩。

![图层堆叠 · TIFF 页面 · CMYK 配置](./assets/diagram.svg)

4. 输出 CMYK 前用`图像 > 色彩管理 > 软打样特性文件`指定印刷 ICC 配置。启用**导出为 CMYK**并确认嵌入特性文件。
5. 在接收软件核对页数、色彩空间和尺寸。用 XCF 保留蒙版、效果与可编辑文字。
