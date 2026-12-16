---
name: affinity-photo-image-rasterize-trim
title: "图像图层、像素图层与画布外修剪"
description: "决定何时把放置的图像转换为可编辑像素，以及是否舍弃画布外内容。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["像素图层", "图像图层", "图像", "栅格化", "栅格化和修剪"]
sources:
  - title: "Affinity Photo 2 · 图像图层"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerImage.html"
  - title: "Affinity Photo 2 · 栅格化"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/LayerOperations/rasterizing.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 图像图层、像素图层与画布外修剪

决定何时把放置的图像转换为可编辑像素，以及是否舍弃画布外内容。

1. **文件 > 放置** 会把位图作为 **图像** 图层插入，缩放旋转时仍保留源像素。直接打开位图通常得到 **像素** 图层。

2. 先确定工作尺寸。用 **⌘J**（**Ctrl+J**）复制以另存原始图层。部分画笔在绘制前会自动栅格化图像。

![图像图层、像素图层与画布外修剪 · 图像 · 栅格化 · 栅格化和修剪](./assets/controls.svg)

3. 选择 **图层 > 栅格化** 进行像素编辑。多个选中对象会分别转换为像素图层。出现 **保留图层特效** 时，勾选可继续调整特效。

4. 普通栅格化保留越界内容。**图层 > 栅格化和修剪** 按画布边界截断，可限制裁切后图像修复工具的取样范围。
