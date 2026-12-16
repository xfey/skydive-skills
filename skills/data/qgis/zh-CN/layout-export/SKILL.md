---
name: qgis-layout-export
title: "布局导出为 GeoPDF、SVG 与高分辨率 PNG"
description: "保留配准信息，生成可编辑矢量群组，或按页面大小计算像素尺寸。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["地理空间PDF", "SVG", "PNG", "分辨率", "坐标信息文件"]
sources:
  - title: "QGIS 3.44 · 布局与地图集输出"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/create_output.html"
---

# 布局导出为 GeoPDF、SVG 与高分辨率 PNG

布局导出采用页面尺寸和地图项比例。DPI 决定栅格尺寸和栅格化效果分辨率。

1. 用 **布局 → 导出为PDF文件**。**追加配准信息** 记录地图定位。可用时勾选 **创建地理空间PDF**，设置图层结构及包含的属性。

2. GeoPDF 需要 GDAL 支持且地图项未旋转。地图集合并导出为单个 PDF 时此选项不可用，需按单图导出地理空间结果。

![输出结构与分辨率](./assets/controls.svg)

3. 选 **导出为SVG文件**，勾选 **导出地图图层为SVG群组** 保留矢量分组。文字转路径可保留字形，保留文本对象便于编辑但需要相应字体。

4. 用 **导出为图像** 选 PNG，设置 **分辨率**。像素数约为页面毫米数 × DPI ÷ 25.4 后取整。210 毫米宽在 300 DPI 时约 2480 像素，600 DPI 时约 4961 像素。

5. 勾选 **生成坐标信息文件** 可为图像输出参考地图的定位文件。多页布局中只有包含参考地图的页面会生成该文件。
