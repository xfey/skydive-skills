---
name: acrobat-page-boxes
title: "裁切页面与设置印刷页面框"
description: "区分可见范围、纸张尺寸、成品线、出血和作品边界。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["设置页面框", "裁切框", "修剪框", "出血框", "作品框"]
sources:
  - title: "在 PDF 中裁切页面"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/crop-pages.html"
  - title: "预览输出 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/previewing-output-acrobat-pro.html"
---

# 裁切页面与设置印刷页面框

区分可见范围、纸张尺寸、成品线、出血和作品边界。

1. 选`编辑 > 裁切页面`，拖出要保留的范围，调整手柄后双击框内，打开**设置页面框**。勾选**显示所有框**对照边界。

2. 在**边距控制**中选**裁切框**（CropBox）限定可见或打印窗口。介质框（MediaBox）定义整张纸的范围。用**更改页面大小**扩展纸面时，作品不会等比放大。

![介质框 MediaBox → 216 × 303 mm · 出血框 BleedBox → 四边各 3 mm · 修剪框 TrimBox → 210 × 297 mm](./assets/page-boxes.svg)

3. **修剪框**（TrimBox）是成品尺寸。**出血框**（BleedBox）在修剪线以外、纸张以内容纳出血。**作品框**（ArtBox）界定有效作品。调整框线不会补出缺少的出血图像。

4. 确认前指定**页面范围**。**移除白色边距**贴合内容，**设置为零**清除所选框的边距。裁切隐藏的内容在重置后仍可能重现。
