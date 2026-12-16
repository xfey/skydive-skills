---
name: qgis-reshape-rings-offset
title: "重塑要素、内环与平行偏移"
description: "替换部分边界，挖出内孔，或生成平行线副本。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["重塑要素", "添加环", "偏移曲线", "填充环", "删除环"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#reshape-features"
---

# 重塑要素、内环与平行偏移

这些数字化工具作用于已有几何，草图决定修改的区段。

1. 启用编辑后打开 **编辑 → 编辑几何图形 → 重塑要素**。两次穿过边线后右键结束，两个交点间的草图段替换部分边界。

2. 用 **添加环** 在一个多边形内部画封闭孔洞。**填充环** 挖孔并在其中创建独立要素，按提示填写其属性。

![边界修改](./assets/controls.svg)

3. 用 **删除环** 单击内边界的顶点可消除孔洞。环内另建的多边形仍有自己的记录。

4. 用 **偏移曲线** 单击线，移向目标侧并输入距离。再次单击替换原线，第二次单击时按住 **⌘**（**Ctrl**）可生成副本。

5. 以背景边为源时启用捕捉，两次拾取均按住 **⌘**（**Ctrl**）。偏移副本会添加到活动可编辑层。
