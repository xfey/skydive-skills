---
name: qgis-navigation-bookmarks
title: "地图导航、选中范围与空间书签"
description: "恢复先前的地图范围，将常用范围存进工程或用户配置。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["画布", "选中要素", "空间书签", "空格", "缩放到选中要素的范围"]
sources:
  - title: "QGIS 3.44 · 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/map_view.html#bookmarking-extents-on-the-map"
  - title: "QGIS 3.44 · 通用工具"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/introduction/general_tools.html"
---

# 地图导航、选中范围与空间书签

地图范围是地图坐标中的矩形，显示比例尺还取决于画布尺寸。

1. 使用其他工具时按住 **空格** 拖动平移，指向目标位置滚动滚轮缩放。在状态栏比例尺框输入分母可精确设定比例尺。

2. 按 **⌘J**（**Ctrl+J**）执行 **视图 → 缩放到选中要素的范围**。**上一视图** 沿范围历史回退，保留要素编辑。

![范围历史与保存位置](./assets/controls.svg)

3. 按 **⌘B**（**Ctrl+B**）打开 **视图 → 新建空间书签**。命名范围，选工程存储可随工程传递，选用户存储可跨工程调用。

4. 在 **浏览器** 中展开 **空间书签**，双击条目恢复范围。图层可见性仍取决于当前地图主题。
