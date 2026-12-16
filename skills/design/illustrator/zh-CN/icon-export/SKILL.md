---
name: illustrator-icon-export
title: "用资源导出批量生成 SVG 和多倍图标"
description: "按图标收集独立资源，保留指定留白，批量导出带后缀的单倍、双倍和矢量文件。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [资源导出, SVG, PNG, 多倍图, 像素预览]
sources:
  - title: "从“资源导出”面板收集和导出资源"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/collect-and-export-assets-from-asset-export-panel.html"
  - title: "针对屏幕导出画板和资源"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/export-artboards-and-assets-for-screens.html"
  - title: "绘制像素级优化的图稿"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/grids-and-guides/draw-pixel-perfect-art.html"
---

# 用资源导出批量生成 SVG 和多倍图标

资源边界跟随图稿。若 20 px 图形必须保留在 24 px 画布中，选 `文件 > 导出 > 导出为多种屏幕所用格式`，切到**画板**以保留留白。

1. 按 **Option+Cmd+Y**（Windows **Alt+Ctrl+Y**）打开 `视图 > 像素预览` 检查小图标。逐个按 **Cmd+G**（Windows **Ctrl+G**）把各图标的零件分别编组。
2. 选中各组，右击选**收集以导出 > 作为多个资源**。打开 `窗口 > 资源导出`，分别把缩略图命名为 **pin** 和 **sun**。

![选择输出边界，按资源紧贴图形 20 px，按画板保留留白 24 px](./assets/setup.svg)

3. 选中缩略图，点**添加缩放**，设三行输出。**1x PNG** 不加后缀，**2x PNG** 加 **@2x**，另设一行无后缀的 **SVG**。
4. 从面板菜单进**格式设置**，把 PNG 背景设为透明。SVG 小数精度从三位开始，若细小曲线偏移再提高精度。
5. 点**导出**选目录。**24 px** 的资源会生成 **24 px** 与 **48 px** 两张 PNG。改原稿后缩略图自动更新，再次导出才会更新文件。

![一个图标输出三份文件，缩放比例和文件后缀，两个尺寸的 PNG 和一个 SVG](./assets/result.svg)
