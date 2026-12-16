---
name: qgis-snapping-tracing
title: "捕捉容差、追踪与重叠控制"
description: "沿现有边线追踪草图，并用相邻要素限制新多边形范围。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["捕捉", "顶点", "线段", "多边形", "追踪", "避免重叠"]
sources:
  - title: "QGIS 3.44 · 编辑矢量要素"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_vector/editing_geometry_attributes.html#snapping-properties"
---

# 捕捉容差、追踪与重叠控制

捕捉寻找指针附近的目标，追踪沿连通边连接两个捕捉位置。

1. 打开 **工程 → 捕捉选项** 或显示 **捕捉** 工具栏。按 **S** 切换捕捉。可选 **活动图层**、**全部图层**，或用 **高级配置** 逐层设置。

2. **顶点** 对准节点，**线段** 对准边上最近点，**多边形** 允许捕捉内部。像素容差固定屏幕距离，地图单位容差固定坐标距离。

![捕捉目标与采用路径](./assets/controls.svg)

3. 勾选 **交叉处启用捕捉** 可对准符合条件的线段交点，即使两条线都没有在该处设顶点。

4. 数字化时按 **T** 切换 **启用追踪**。捕捉起点，悬停到连通的终点并单击采用路径。正偏移沿绘制方向向左移。

5. 相邻面可选 **在活动图层避免重叠**。越过已有边界绘制后结束，QGIS 会从新面扣除重叠区。新面完全被覆盖时可能全部扣除。
