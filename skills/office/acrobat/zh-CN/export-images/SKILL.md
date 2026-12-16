---
name: acrobat-export-images
title: "导出所有位图与整页渲染"
description: "分别提取内嵌图像或渲染整页，并筛掉过小的图像碎片。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["导出所有图像", "提取", "图像格式"]
sources:
  - title: "导出 PDF 中的图像或选定项"
    url: "https://helpx.adobe.com/cn/acrobat/using/exporting-pdfs-file-formats.html"
  - title: "将 PDF 转换为图像格式"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/save-export-documents/convert-to-other-formats/pdfs-to-image-formats.html"
---

# 导出所有位图与整页渲染

分别提取内嵌图像或渲染整页，并筛掉过小的图像碎片。

1. 打开`转换 > 图像格式`，选 JPEG、JPEG 2000、PNG 或 TIFF。不勾选**导出所有图像**时，按指定分辨率将文字、矢量图等整页内容栅格化。

2. 勾选**导出所有图像**分别写出位图对象。分块扫描图每页可能产生多个文件。矢量路径和活动文本不会单独生成图片。

![单页 PDF → 文字和两张照片 · 整页输出 → 1 张图像 · 导出所有图像 → 2 张照片](./assets/export-images.svg)

3. 打开设置齿轮，在**提取 > 不包括图像小于**中设门槛排除小碎片。要保留小图标则选**无限制**。转换前可设色彩管理和压缩。

4. 只需局部时先在页面上选取内容，右键选**将选定项导出为**，指定文件类型并保存。长文档也仅处理选区。
