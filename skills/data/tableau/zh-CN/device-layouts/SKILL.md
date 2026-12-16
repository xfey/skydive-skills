---
name: tableau-device-layouts
title: "设备设计器与布局继承"
description: "制作各设备专用布局，判断浏览器框架将显示哪种布局。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["设备预览", "默认", "台式机", "平板电脑", "手机"]
sources:
  - title: "Tableau · 针对不同设备创建仪表板布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_dsd_create.htm"
  - title: "Tableau · 设置仪表板大小和布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_organize_floatingandtiled.htm"
---

# 设备设计器与布局继承

默认仪表板提供各设备布局可使用的全部对象。

1. 先在**默认**中加入工作表、控件、图例与动作。在**仪表板**窗格打开**设备预览**，选择设备类型、型号和方向。

2. 为台式机或平板电脑选**添加布局**。在当前布局内重排或移除对象，默认布局保留原件以供复用。

![台式机 · 平板电脑 · 手机](./assets/controls.svg)

3. 手机选择**自动生成布局**可跟随默认布局更新。**编辑布局**改为独立排列。纵向滚动时可用**适合宽度**。

4. 按嵌入框较短边的 CSS 像素选择布局。500 及以下为手机，501–800 为平板电脑，超过 800 为台式机。窄幅桌面嵌入也可能使用手机布局。
