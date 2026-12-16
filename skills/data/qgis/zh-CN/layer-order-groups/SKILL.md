---
name: qgis-layer-order-groups
title: "图层顺序、可见性与互斥组"
description: "分开管理图例结构与绘制顺序，并限制组内同时可见的子项数。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层", "互斥组", "图层顺序", "添加组", "控制渲染顺序"]
sources:
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#layers-panel"
---

# 图层顺序、可见性与互斥组

默认从图层树底部向上绘制。上方不透明的栅格会遮住下方矢量。

1. 打开 **视图 → 面板 → 图层**。将行拖到另一行上方可让它后绘制。单击行激活工具操作对象，复选框控制可见性。

2. 点 **添加组**，把行拖到缩进的分支下。取消组的勾选可隐藏所有子项，同时保留各自的勾选状态。

![图层树与画布顺序](./assets/controls.svg)

3. 已有图层可多选后右键 **将所选成组**。将子项拖回父级缩进位置即可移出该组。

4. 右键组启用 **互斥组**。勾选一个子项会取消其他同级子项的勾选。将多个图层放在子组中可整体切换。

5. 在 **视图 → 面板 → 图层顺序** 勾选 **控制渲染顺序**。在这里拖动可改绘制顺序并保留分组。取消勾选即可恢复按树排列。
