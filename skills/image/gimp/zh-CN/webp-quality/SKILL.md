---
name: gimp-webp-quality
title: "WebP 无损模式与透明质量"
description: "在静态 WebP 中独立控制颜色与透明度压缩。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["WebP", "图像细节", "透明边缘", "质量控件", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export Image as WebP"
    url: "https://docs.gimp.org/3.0/zh_CN/file-webp-export.html"
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-export-as.html"
---

# WebP 无损模式与透明质量

无损模式保留编码像素值。有损模式分别提供图像和透明通道质量。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 输入 **.webp**，导出静态合成时关闭动画。按照片或绘制内容选择来源类型。
2. 清晰重复图形可启用无损。无损编码决定保真度时质量控件不可用。
3. 有损输出先调图像质量。以最终尺寸比较细节区和平滑渐变。

![图像细节 · 透明边缘 · 质量控件](./assets/diagram.svg)

4. 半透明边缘出现台阶时单独提高透明质量。在反差明显的底色上检查边缘伪影。
5. 嵌入所需特性文件，比较实际导出大小。另存 XCF 保留图层与可编辑效果。
