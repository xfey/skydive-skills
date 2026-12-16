---
name: qgis-raster-mosaics
title: "虚拟栅格镶嵌、波段堆叠与合并"
description: "通过 VRT 描述文件组合切片，或将像元写入独立栅格。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["VRT", "构建虚拟栅格", "合并", "镶嵌", "波段堆叠"]
sources:
  - title: "QGIS 3.44 · GDAL 栅格工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html#build-virtual-raster"
---

# 虚拟栅格镶嵌、波段堆叠与合并

镶嵌扩大空间覆盖，波段堆叠把同一位置的多个变量组合起来。

1. 在 **数据处理 → 工具箱** 搜 **构建虚拟栅格**，依次添加兼容栅格。不同 CRS 先重投影。仅允许投影不一致仍会保留原像元位置。

2. 镶嵌时关闭 **将各输入文件置于不同的单独波段中**。选分辨率策略和源无数据值，让空像元露出下方有效切片。

![镶嵌与存储](./assets/controls.svg)

3. 最高分辨率策略使用最小的源像元尺寸。最低分辨率使用最大的源像元尺寸，相同范围内输出行列数更少。

4. 对已对齐的单波段输入启用该选项便可堆叠，输入顺序决定波段编号。`.vrt` 引用原路径，读取时需能访问源文件。

5. 需实体栅格时选 GDAL **合并**。明确指定输出类型与无数据值。重叠区后面的有效输入覆盖前面的值，顺序决定优先级。
