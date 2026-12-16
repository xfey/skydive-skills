---
name: acrobat-optimizer-images
title: "统计空间使用情况与图像缩减采样"
description: "定位占空间最多的对象，按图像类型选择分辨率阈值及压缩方式。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["PDF 优化器", "统计空间使用情况", "缩减像素采样", "JPEG2000", "ZIP"]
sources:
  - title: "查看 PDF 中不同元素所占用的存储空间"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/audit-space.html"
  - title: "PDF 优化器设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
  - title: "使用高级选项减小 PDF 文件大小"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/advance-size-reduction.html"
---

# 统计空间使用情况与图像缩减采样

定位占空间最多的对象，按图像类型选择分辨率阈值及压缩方式。

1. 选`文件 > 另存为其他 > 优化的 PDF`（Windows 从**菜单**进入），点**统计空间使用情况**。比较图像、字体、内容流、表单和注释的字节数与占比。最大项最值得优先处理。

2. 在**图像**分别设彩色、灰度和单色。例如仅将高于 450 ppi 的图像缩减到 300 ppi。400 ppi 图像保留分辨率，但压缩仍可能改变编码数据。

![统计 → 图像占 80% · 高于 450 ppi → 600 → 300 ppi · 未过阈值 → 400 → 400 ppi](./assets/optimizer-images.svg)

3. 连续色调图像用 **JPEG**，平涂图形可用无损 **ZIP**。阅读器兼容时可设 **JPEG2000** 及相应质量。单色扫描用 CCITT Group 4 保留二值像素，细小数字应避免有损符号替换。

4. 勾**仅在大小减小时优化图像**。将设置存为预设，输出副本。再次统计，区分图像节省的空间与仍由字体、附件占用的空间。
