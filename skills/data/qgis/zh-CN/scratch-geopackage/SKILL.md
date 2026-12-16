---
name: qgis-scratch-geopackage
title: "地理包表与临时图层"
description: "定义几何与字段结构，选择磁盘存储或内存临时图层。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["临时图层", "字段", "地理包", "新建地理包图层", "几何图形类型"]
sources:
  - title: "QGIS 3.44 · 创建图层"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/create_layers.html#creating-new-vector-layers"
---

# 地理包表与临时图层

地理包可含多张命名表，临时图层的记录保存在当前会话的内存中。

1. 按 **⌘⇧N**（**Ctrl+Shift+N**）打开 **图层 → 创建图层 → 新建地理包图层**。选取新建或已有的 `.gpkg`，为表指定独立名称。

2. 指定 **几何图形类型** 和 CRS。需要高程时启用 Z，存储度量值时启用 M。逐个指定字段类型，点 **添加到字段列表** 后再确认。

![图层的保存方式](./assets/controls.svg)

3. 地理包默认创建名为 `fid` 的整数主键。导出可能重新生成要素 ID，需要跨文件保留的外部键应另设字段。

4. 临时处理可按 **⌘⌥V**（**Ctrl+Alt+V**）选 **新建临时图层**。粘贴要素或数字化前设置几何类型与 CRS。

5. 右键临时图层选 **永久化**，为它指定文件。只保存工程，临时记录仍在内存中。
