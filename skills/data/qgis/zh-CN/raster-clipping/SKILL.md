---
name: qgis-raster-clipping
title: "按矩形范围或面掩膜裁剪栅格"
description: "选择矩形像元窗口，或用无数据值或透明度波段保留多边形轮廓。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["输入栅格", "按范围裁剪", "掩膜图层", "按范围裁剪栅格", "按掩膜图层裁剪栅格"]
sources:
  - title: "QGIS 3.44 · GDAL 栅格提取"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/gdal/rasterextraction.html#clip-raster-by-extent"
---

# 按矩形范围或面掩膜裁剪栅格

即使有效区域沿不规则掩膜分布，栅格文件仍是矩形格网。

1. 在 **数据处理 → 工具箱** 选 GDAL **按范围裁剪栅格**。指定输入，绘制范围或取自图层。在这里选面图层只用其外接矩形。

2. 手输范围按 `xmin, xmax, ymin, ymax` 排列。画布与输入栅格坐标系不同时，注意坐标旁显示的 CRS。

![矩形范围与有效像元](./assets/controls.svg)

3. 按面边界裁剪用 **按掩膜图层裁剪栅格**，指定面掩膜。将输出范围对准掩膜范围可移除外围多余行列。

4. 分析时选数据类型能表示且不在有效值域内的无数据值。**创建输出阿尔法波段** 可单独记录透明度，保留有效零值。

5. 勾选 **保留输入栅格的分辨率** 可沿用像元大小。像元大小一致仍可能原点错位，逐像元计算还需对齐原点与 CRS。
