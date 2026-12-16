---
name: tableau-export-views
title: "图像、PDF 与 PowerPoint 导出控制"
description: "为静态视图导出指定图像元素、页面缩放和幻灯片尺寸。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["导出图像", "页面设置", "打印为 PDF", "PowerPoint"]
sources:
  - title: "Tableau · 导出视图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/save_export_image.htm"
  - title: "Tableau · 打印 Tableau 视图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/printing.htm"
  - title: "Tableau · 针对不同设备创建仪表板布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_dsd_create.htm"
---

# 图像、PDF 与 PowerPoint 导出控制

图像导出捕获单个视图。打印设置控制分页，演示文稿则按所选工作表生成幻灯片。

1. 选**工作表 → 导出 → 图像**，指定要包含的元素和图例布局。PNG 为像素图，SVG 为矢量图，字体可能被替换。

2. 用**文件 → 页面设置**调整方向、边距、图例位置及打印缩放。宽交叉表可设置横向与纵向页数。

![图像 · PDF · PowerPoint](./assets/controls.svg)

3. macOS 选**文件 → 打印 → PDF → 另存为 PDF**。Windows 用**文件 → 打印为 PDF**，指定工作表范围和纸张尺寸。

4. 幻灯片可在仪表板选**大小 → 固定大小 → PowerPoint (1600 × 900)**。用**文件 → 导出为 PowerPoint**，每个所选工作表或故事点形成一页反映当前筛选状态的静态 PNG 图像。
