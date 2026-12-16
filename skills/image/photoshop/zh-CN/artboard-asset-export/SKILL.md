---
name: photoshop-artboard-asset-export
title: "画板、链接的智能对象与多倍率导出"
description: "在画板间共用外部源稿，设置导出倍率、文件后缀和颜色配置文件。"
app: photoshop
app_name: "Adobe Photoshop"
app_version: "2025+"
category: image
lang: zh-CN
os: [macos, windows]
tags: [画板, 导出为, 链接的智能对象, PNG, 切图]
sources:
  - title: "开始使用画板 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/layout-design-tools/get-started-artboards.html"
  - title: "在 Photoshop 中微调导出设置 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/fine-tune-your-export-settings-using-the-export-as-option.html"
  - title: "在 Photoshop 中以多种尺寸导出文件 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/save-and-export/export-files-to-different-formats/export-files-in-different-sizes.html"
  - title: "在 Photoshop 中创建链接的智能对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/create-linked-smart-objects.html"
  - title: "在 Photoshop 中打包和重新关联智能对象 | Photoshop"
    url: "https://helpx.adobe.com/cn/photoshop/desktop/create-manage-layers/smart-objects/package-linked-smart-objects.html"
---

# 画板、链接的智能对象与多倍率导出

导出像素尺寸等于画板尺寸乘以倍率。**2x** 让宽高各翻倍，总像素数变为四倍。位图素材的细节应能满足最大输出尺寸。

1. 新建带 **画板** 的文档。在 **移动工具（V）** 下选 **画板工具**，点 **+** 添第二块。用 **属性** 设宽高，分别命名。
2. 在 **图层** 选画板，执行 `文件 > 置入链接对象`。按 **Cmd+J**（Windows **Ctrl+J**）复制实例，拖入其他画板组。两者共用源文件，变换参数各自独立。
3. 选中画板行，右键选 **导出为**。多选预览可一起设置。要保留透明区域，选 **PNG** 并勾选 **透明度**。

![多尺寸画稿，链接源文件，移动端，宽屏](./assets/diagram.svg)

4. 在 **全部缩放** 中保留 **1x**，后缀留空。增加 **2x**，后缀填 `@2x`。勾选 **转换为 sRGB** 并导出，文件按画板命名。
5. 交接时先保存 PSD，再用 `文件 > 打包` 收集链接源文件。

![导出为，移动端 1x，移动端 2x，宽屏 2x](./assets/settings.svg)
