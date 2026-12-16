---
name: macos-preview-quartz-filters
title: "Quartz 滤镜与 PDF 压缩"
description: "导出时权衡扫描细节、灰度、文件大小和网页加载速度。"
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["缩小文件大小", "灰色调", "创建线性化 PDF"]
sources:
  - title: "给 PDF 添加效果 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1510/mac"
  - title: "缩小 PDF 大小 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/preview/prvw1509/mac"
  - title: "添加或修改 Quartz 滤镜 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/colorsync-utility/csync006/mac"
---

# Quartz 滤镜与 PDF 压缩

导出时权衡扫描细节、灰度、文件大小和网页加载速度。

1. 选取`文件 > 导出` → **格式** → **PDF**，打开**Quartz 滤镜**。选取**缩小文件大小**并换名保存，以便与原稿比较。

2. 压缩可能使扫描件中的小字模糊。在同一比例下比较，用 `⌘I` 查看文件大小。已压缩的文件可能几乎不会缩小。

3. 若有**为屏幕优化图像**，可针对屏幕显示减小图像大小。**将图像保存为 JPEG**适合照片，细线边缘可能出现压缩痕迹。

![原稿 · 彩色  /  灰色调 · 多级灰度  /  黑白 · 两级色调](./assets/diagram.svg)

4. **创建线性化 PDF**重排文件数据，让浏览器能更早显示页面，不保证文件更小。

5. **灰色调**保留中间灰度，**黑白**将色调简化为两端。**创建通用 PDFX-3 文稿**用于印刷交换，仍需按印厂要求进行印前检查。

6. 在`色彩同步实用工具 > 滤镜`中拷贝锁定的滤镜或点按 **+**。用**添加图像效果组件**设置采样和压缩。在**添加域信息**中允许在 App 中使用，以便“预览”列出该滤镜。
