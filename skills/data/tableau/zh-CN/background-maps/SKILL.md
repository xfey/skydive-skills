---
name: tableau-background-maps
title: "背景地图样式、Mapbox 与 WMS"
description: "切换底图，管理分析标记背后的地图服务图层。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["地图层", "Mapbox", "WMS"]
sources:
  - title: "Tableau · 自定义地图的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_options.htm"
  - title: "Tableau · 使用 Mapbox 地图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_mapsources_mapbox.htm"
  - title: "Tableau · 使用 WMS 服务器"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_mapsources_wms.htm"
---

# 背景地图样式、Mapbox 与 WMS

背景服务提供地理参照，前景数据标记仍由工作表字段控制。

1. 用**地图 → 背景地图**选择底图。使用 Tableau 底图时打开**地图 → 地图层**，调整样式、淡化程度和地名显示。

2. 托管样式可用**地图 → 背景地图 → 添加 Mapbox 地图**。输入样式名称和 Mapbox 提供的集成 URL，再选用新底图。

![Tableau · Mapbox · WMS](./assets/controls.svg)

3. 栅格服务可用**地图 → 背景地图 → WMS 服务器**。添加服务 URL，将服务器选作背景，在**地图层**中启用服务提供的图层。

4. WMS 返回已渲染的图像。若要选择或聚合单个要素，需单独连接要素几何并放到**标记**卡。
