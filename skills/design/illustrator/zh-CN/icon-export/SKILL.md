---
name: illustrator-icon-export
title: "资源导出与多屏幕导出：边界、倍率和 SVG 精度"
description: "资源导出跟踪所选对象，多屏幕导出可按画板边界生成多倍率 PNG 和 SVG。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [资源导出, SVG, PNG, 多屏幕导出, 像素预览]
sources:
  - title: "从“资源导出”面板收集和导出资源"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/collect-and-export-assets-from-asset-export-panel.html"
  - title: "针对屏幕导出画板和资源"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/save-and-export/export-files-to-different-formats/export-artboards-and-assets-for-screens.html"
  - title: "绘制像素级优化的图稿"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/measure-and-align/grids-and-guides/draw-pixel-perfect-art.html"
---

# 资源导出与多屏幕导出：边界、倍率和 SVG 精度

按资源边界导出可紧贴图稿，按画板导出可保留透明边距和固定尺寸。

1. **收集**　按 **Cmd+G**（Windows **Ctrl+G**）将各单元分别编组。右击选**收集以导出 > 作为多个资源**。在 `窗口 > 资源导出` 中重命名缩略图。
2. **选择边界**　按 **Option+Cmd+E**（Windows **Alt+Ctrl+E**）打开 `文件 > 导出 > 导出为多种屏幕所用格式`。选择**资源**或**画板**。20 px 对象在 24 px 画板上居中时，按画板导出可保留两侧各 2 px 的边距。

![选择输出边界 · 按资源紧贴图形 20 px · 按画板保留留白 24 px](./assets/setup.svg)

3. **设置倍率**　点**添加缩放**，分别设置 **1x PNG**、**2x PNG** 和 **SVG**。为较大位图添加后缀 `@2x`。24 px 宽度对应 24 和 48 像素。
4. **调整格式**　在**格式设置**中将 PNG 背景设为透明。SVG 的**小数**控制坐标精度。可从 3 位开始，微小曲线失真时再增加。
5. **更新文件**　按 **Option+Cmd+Y**（Windows **Alt+Ctrl+Y**）打开 `视图 > 像素预览` 查看像素对齐。原稿修改会自动更新资源缩略图，磁盘文件需要重新导出。

![导出倍率和格式 · 缩放比例和文件后缀 · 两个尺寸的 PNG 和一个 SVG](./assets/result.svg)
