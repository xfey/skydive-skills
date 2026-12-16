---
name: qgis-data-source-manager
title: "数据源管理器中的矢量、栅格与地理包"
description: "选择提供程序，加载文件子图层并在浏览器中复用数据库连接。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["矢量", "栅格", "地理包", "数据源管理器", "文件"]
sources:
  - title: "QGIS 3.44 · 打开数据"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/opening_data.html#provider-based-loading-tools"
  - title: "QGIS 3.44 · 浏览器面板"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/browser.html"
---

# 数据源管理器中的矢量、栅格与地理包

一个文件可以包含多个独立图层。添加的每个图层分别引用自己的数据源。

1. 按 **⌘L**（**Ctrl+L**）打开 **图层 → 数据源管理器**。在 **矢量** 页选 **文件**，浏览数据集并点 **添加**，按提示选择所需表。

2. 格网用 **栅格** 页或 **⌘⇧R**（**Ctrl+Shift+R**）。多波段影像通常加载为单个图层，容器文件可能要求选择子数据集。

![图层与数据源](./assets/controls.svg)

3. 在 **地理包** 页点 **新建**，选已有的 `.gpkg`，再点 **连接**。选表添加，可根据是否有几何列区分空间表与纯属性表。

4. 在 **视图 → 面板 → 浏览器** 中展开连接或文件本身。将子项拖到 **图层** 面板即可引用原数据，无需复制。
