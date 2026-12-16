---
name: qgis-layout-map
title: "打印布局地图范围、锁定图层与样式"
description: "设定地图项范围，控制它跟随工程图层状态的方式。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["地图范围", "锁定图层", "锁定图层样式", "新建打印布局", "添加地图"]
sources:
  - title: "QGIS 3.44 · 打印布局"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/overview_layout.html"
  - title: "QGIS 3.44 · 布局地图项"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_map.html"
---

# 打印布局地图范围、锁定图层与样式

布局地图的纸面外框、可见范围和图层列表可分别设置。

1. 按 **⌘P**（**Ctrl+P**）执行 **工程 → 新建打印布局**。命名后用 **添加项 → 添加地图** 画矩形，选中它打开 **项属性**。

2. 拖动地图项本身调整外框，用 **移动项内容** 在框内平移。输入 **比例** 或点 **将范围设置为地图画布范围** 获取主视图范围。

![地图项与工程的联动](./assets/controls.svg)

3. 选 **锁定图层** 记录当前图层集合。同时启用 **锁定图层样式** 可保留当前外观。只锁图层时，后续样式变动仍会显示。

4. 要跟随命名配置时选 **采用地图主题**。只取一次主题图层时用图层列表菜单。各插图可单独设置图层策略。
