---
name: qgis-vector-overlay
title: "裁剪、相交、差集与联合"
description: "根据保留区域、边界切分和输出字段选择矢量叠加算法。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["裁剪", "相交", "差集", "联合", "融合"]
sources:
  - title: "QGIS 3.44 · 矢量叠加"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectoroverlay.html"
  - title: "QGIS 3.44 · 矢量几何"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeometry.html#dissolve"
---

# 裁剪、相交、差集与联合

在 **数据处理 → 工具箱** 以 A 作输入、B 作叠加层。用两个重叠面比较几何保留方式和字段来源。

1. **裁剪** 仅保留 A 在 B 面内的部分及 A 的字段。**相交** 按匹配要素切分并带入双方选定字段。可用前缀区分重名列。

2. **差集** 保留 A 在 B 之外的部分及 A 的字段。交换输入可取 B 在 A 之外的部分。**交集取反** 同时保留双方独有部分。

![面叠加结果与字段来源](./assets/controls.svg)

3. **联合** 保留双方覆盖范围并沿交界切开。仅属于 A 或 B 的块，另一方字段为空值。

4. 若要消除内部接缝，对结果运行 **融合**。叠加后需重算实体面积字段，继承的原属性仍描述原要素。
