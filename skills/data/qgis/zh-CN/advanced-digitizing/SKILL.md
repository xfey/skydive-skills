---
name: qgis-advanced-digitizing
title: "高级数字化的距离与角度锁定"
description: "按距离、方向、平行或垂直条件约束新线段。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["高级数字化", "距离", "角度", "垂直", "平行"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#the-advanced-digitizing-panel"
---

# 高级数字化的距离与角度锁定

距离锁定以先前点为圆心画圆，角度锁定把下一点限制在射线上。

1. 使用投影地图 CRS。按 **⌘4**（**Ctrl+4**）打开 **视图 → 面板 → 高级数字化**，在可编辑图层激活支持的采集工具并启用面板里的 CAD 工具。

2. 放置起点，按 **D** 输入地图单位距离，按 **Enter** 锁定。按 **A** 输入度数并确认。单击约束点完成放置。

![下一顶点的约束](./assets/controls.svg)

3. 按 **X** 或 **Y** 约束单个坐标，**⇧X** 或 **⇧Y** 切换为相对上一顶点的位移。**⇧A** 切换角度基准。

4. 绝对角从 X 正轴逆时针量起。切到相对角可按上一线段的方向转弯。点锁图标释放约束。

5. 按一次 **P** 选 **垂直**，按两次选 **平行**，再单击参考边。按 **C** 切换 **构建模式**，此时单击仅建参考点。
