---
name: qgis-elevation-profile
title: "高程剖面、捕捉容差与导出"
description: "沿路径提取高度，选择按地图坐标或剖面坐标导出。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["捕捉曲线", "剖面", "导出", "高程", "高程剖面"]
sources:
  - title: "QGIS 3.44 · 高程剖面"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/elevation_profile.html"
---

# 高程剖面、捕捉容差与导出

剖面横轴是沿捕捉曲线的距离，纵轴是高程。

1. 在 **图层属性 → 高程** 配置 DEM 或矢量高度来源。打开 **视图 → 高程剖面**，在剖面树中勾选相关图层。

2. 用 **捕捉曲线** 画路径并右键结束。**从要素捕捉曲线** 沿现有线取样。起始端决定距离零点。

![路径转为剖面坐标](./assets/controls.svg)

3. 增大 **容差** 可纳入走廊内近邻点。**锁定距离/高程比例** 让水平和垂直比例一致，屏幕坡度随实际单位关系显示。

4. 剖面横轴方向随采集方向而定。路径总长为 L 时，反向采集会使距离 d 处的样点移到 L − d，高程不变。

5. **导出3D要素** 保留地图 XYZ，**导出2D剖面** 用距离和高程作几何坐标，**导出距离/高程表** 则生成数值记录。
