---
name: qgis-delimited-text
title: "从分隔文本的 XY 列或 WKT 创建几何"
description: "解析 CSV 字段，指定坐标顺序，区分文本源和可编辑副本。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["点坐标", "熟知文本", "属性表", "添加分隔文本图层", "检测字段类型"]
sources:
  - title: "QGIS 3.44 · 打开数据"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/opening_data.html#importing-a-delimited-text-file"
---

# 从分隔文本的 XY 列或 WKT 创建几何

分隔符先把记录拆成字段，再由几何读取器处理。

1. 按 **⌘⇧T**（**Ctrl+Shift+T**）打开 **图层 → 添加图层 → 添加分隔文本图层**。按预览调整编码、分隔符和表头。关闭 **检测字段类型** 可用文本保留前导零。

2. 文本标识中含逗号时，引号设置要与文件一致。引号外多出的逗号会让后续 X、Y 列错位。

![几何定义](./assets/controls.svg)

3. 选 **点坐标**，**X字段** 用经度或东坐标，**Y字段** 用纬度或北坐标。**几何图形CRS** 应与原数值的坐标系一致。

4. 选 **熟知文本 (WKT)** 并指定几何列。逗号分隔文件要用双引号包住 `LINESTRING(0 0,1 1)`，使其保持为一个字段。

5. 连接表可选 **无几何图形 (仅属性表)**。要编辑导入的要素，右键图层用 **导出 → 要素另存为** 生成地理包副本。
