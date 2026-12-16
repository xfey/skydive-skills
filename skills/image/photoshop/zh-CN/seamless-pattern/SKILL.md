---
name: photoshop-seamless-pattern
title: "图案预览、无缝拼接与图案填充"
description: "跨画布边界编辑重复单元，在填充图层上控制图案的缩放比例。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [图案预览, 无缝拼接, 定义图案, 四方连续]
sources:
  - title: "在 Photoshop 中使用“图案预览”功能创建重复的图案 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/apply-painting-techniques/create-fill-with-patterns/create-a-new-pattern.html"
  - title: "Photoshop 中的图案预览最佳实践 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/apply-painting-techniques/create-fill-with-patterns/pattern-preview-best-practices.html"
  - title: "在 Photoshop 中定义图像图案 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/repair-retouch/clean-restore-images/define-an-image-as-a-preset-pattern.html"
---

# 图案预览、无缝拼接与图案填充

画布的宽和高分别决定横向与纵向的重复周期。画板文档不能使用 **图案预览**。

1. 选 `视图 > 图案预览`，或按 **Cmd+F**（Windows **Ctrl+F**）搜索 `图案预览`。将元素拖过画布边界，可在对边看到连续的部分。
2. 变换前把元素转为智能对象。按 **Cmd+J**（Windows **Ctrl+J**）复制实例，按 **Cmd+T**（Windows **Ctrl+T**）旋转或缩放。预览中的重复图像随源元素联动。

![单元边界，跨边摆放，连续平铺，错开间距](./assets/diagram.svg)

3. 缩小视图检查多个周期的间距。按 **Cmd+D**（Windows **Ctrl+D**）取消选区，使用整张画布，选 `编辑 > 定义图案`。
4. 在更大文档选 `图层 > 新建填充图层 > 图案`，**100%** 看接缝，**25%** 看重复条带。修改源单元后重新定义预设。

![重复控制，单元边界，原始大小，四分之一大小](./assets/settings.svg)
