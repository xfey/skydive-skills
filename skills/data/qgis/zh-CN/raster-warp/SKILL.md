---
name: qgis-raster-warp
title: "栅格变形重投影与重采样核"
description: "设置目标格网，根据波段含义选最近邻、双线性或三次方重采样。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["最近邻采样", "双线性", "三次方", "栅格投影", "变形 (重投影)"]
sources:
  - title: "QGIS 3.44 · GDAL 栅格投影"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/gdal/rasterprojections.html#warp-reproject"
---

# 栅格变形重投影与重采样核

变形把输出像元中心反算回源坐标，再用邻近像元估算数值。

1. 在 **数据处理 → 工具箱 → GDAL → 栅格投影** 打开 **变形 (重投影)**。指定 **目标CRS** 及目标单位的输出分辨率。仅在源 CRS 缺失或有误时覆盖它。

2. 同时设置目标范围和范围的 CRS。以米为单位的目标中，像元大小 10 表示 10 米，地理坐标系中则按度解释。

![输出中心附近的取样范围](./assets/controls.svg)

3. **最近邻采样** 复制一个源像元，可保留离散类别代码。新格网旋转后边界可能呈阶梯状。

4. **双线性 (2x2核)** 按位置给 2 × 2 邻域加权。**三次方 (4x4核)** 用 4 × 4 邻域平滑连续表面，结果可能超出局部值域。

5. 小数结果选浮点输出类型，为未覆盖像元设置输出无数据值。减小像元尺寸会增加像元数量，原始细节仍受输入限制。
