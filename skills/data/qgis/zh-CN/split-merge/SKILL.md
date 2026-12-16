---
name: qgis-split-merge
title: "分割要素、分割部件与合并属性"
description: "控制切割后生成记录还是多部件几何，并在合并时处理属性。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["分割要素", "分割部件", "合并所选要素", "切换编辑模式", "编辑几何图形"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#split-features"
---

# 分割要素、分割部件与合并属性

一个要素对应一条属性记录，即使几何包含多个部件。

1. 用 **图层 → 切换编辑模式** 开始。在 **编辑 → 编辑几何图形** 选 **分割要素**。画穿过目标的切割线，右键结束。已有选集时只切选中项。

2. 每个新要素各占一行。字段分割策略可复制值或分摊数值。在支持多部件的图层上用 **分割部件** 可让各块共用原记录。

![几何块与记录数](./assets/controls.svg)

3. 折线可用 **分割部件** 捕捉已有的中间顶点。单击该点可将线分成同一要素的两个部件，无需画切割线。

4. 选多个要素后点 **合并所选要素**。在对话框逐字段选来源值或汇总方式。不相接的块需要多部件支持。

5. 只统一字段值并保留边界时，用 **编辑 → 编辑属性 → 合并所选要素的属性**。选中记录仍各自独立。
