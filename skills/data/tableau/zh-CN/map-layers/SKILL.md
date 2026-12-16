---
name: tableau-map-layers
title: "地图标记层与双轴叠加"
description: "叠加面与符号，分层控制选择，并掌握双轴地图的配置。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["标记层", "图层控件", "双轴地图"]
sources:
  - title: "Tableau · 为地图创建地理层"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_marks_layers.htm"
  - title: "Tableau · 双轴（分层）地图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_dualaxis.htm"
  - title: "Tableau · 分配地理角色"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_geographicroles.htm"
  - title: "Tableau · 更改标记的类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_marktypes.htm"
---

# 地图标记层与双轴叠加

多个标记层共享地理视口，各层可独立设置标记类型、详细信息与颜色。

1. 先绘制面几何。把第二个地理字段拖到地图左上角的**添加标记层**。点位置可选**圆**。

2. 拖动各层卡片，使点位于面上方。把各自标识符放到相应层的**详细信息**。工作表筛选器会影响各层。

![面 · 点图层 · 叠加](./assets/controls.svg)

3. 开启**地图 → 地图选项 → 图层控件**。可切换可见性或关闭背景层交互，使套索仅选前景标记。

4. 双轴地图可按 `⌘` 拖动（Windows 按 `Ctrl` 拖动）复制**列**上的生成经度。副本选**双轴**，分别设置两张**标记**卡。
