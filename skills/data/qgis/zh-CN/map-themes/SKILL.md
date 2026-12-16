---
name: qgis-map-themes
title: "地图主题与同步地图视图"
description: "复用命名样式，在中心或比例尺联动的地图视图中比较主题。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["地图主题", "主地图", "新建地图视图", "图层", "样式"]
sources:
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html#configuring-map-themes"
  - title: "QGIS 3.44 · 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/map_view.html"
---

# 地图主题与同步地图视图

主题记录可见性并引用样式名。编辑共用的命名样式会影响所有引用它的主题。

1. 在 **图层** 面板设置可见性和图例分类勾选状态。右键图层用 **样式** 为不同外观建立独立命名样式。

2. 选 **管理地图主题 → 添加主题**。调整图层树后，用同一菜单中的替换命令更新已有组合。

![同一组图层的两种视图](./assets/controls.svg)

3. 按 **⌘M**（**Ctrl+M**）执行 **视图 → 新建地图视图**，在新画布工具栏中选主题。未指定主题时视图跟随图层树。

4. 在视图设置启用 **视图中心与主地图同步** 可联动平移。另开 **同步比例** 可联动缩放，比例因子为 1 时两边比例尺相同。
