---
name: lightroom-classic-capture-time-gpx
title: "拍摄时间校正与 GPX 自动标记"
description: "编辑拍摄时间为整批照片加上同一偏移量，让地图按时间匹配轨迹坐标。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["编辑拍摄时间", "地图", "GPX", "跟踪日志"]
sources:
  - title: "Lightroom Classic 中的元数据基本知识和操作"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/organize-photos-in-lightroom-classic/metadata-basics-actions.html"
  - title: "在 Lightroom Classic 中使用地图模块"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/maps/maps-module.html"
---

# 拍摄时间校正与 GPX 自动标记

在图库网格（**G**）按相机筛选，多选同一机身的照片，让时间已知的一张成为当前照片，再选**元数据 > 编辑拍摄时间**。

1. 选择**调整为指定日期和时间**，输入校正后的基准时间。**全部更改**保留照片间隔。放大镜视图只更改当前照片。

2. 整小时误差可选按小时偏移。要撤销校时，用**元数据 > 恢复为原始拍摄时间**。

![09:00 · + 01:30 · 10:30 · 定位](./assets/controls.svg)

3. 打开**地图 > 跟踪日志 > 载入跟踪日志**，选 GPX 文件。用**设置跟踪记录时间偏移**对齐轨迹与相机时间，避免重复校正照片。

4. 在胶片显示窗格中选片，执行**地图 > 跟踪日志 > 自动标记选定的照片**。未定位的先核对轨迹时段，也可直接拖缩览图到地图。
