---
name: rhino-construction-planes
title: "工作平面定位与自动对齐"
description: "设定局部 XY 坐标系，控制自动工作平面何时跟随选取。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["CPlane", "AutoAlignCPlane", "NamedCPlane", "三点", "曲面"]
sources:
  - title: "McNeel · Rhino 8 · CPlane"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/cplane.htm"
  - title: "McNeel · Rhino 8 · NamedCPlane"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/namedcplane.htm"
---

# 工作平面定位与自动对齐

从工作视窗标题菜单打开**设置工作平面**。它决定该视窗的格线原点、坐标轴和绘图高度。

- 工作平面 `_CPlane` 的**物件**选项可对齐平面物件。用**三点**依次指定原点、X 正向及 Y 正侧的一点，第三点决定平面朝向。

- **曲面**在点选位置建立切平面，**反转**可改变法线方向。**世界 → Top** 恢复世界 XY 平面。

![工作平面定位与自动对齐 · 三点 / 曲面](./assets/controls.svg)

- 打开**自动工作平面** `_AutoAlignCPlane`，选取平面曲线或面。用 ⌘+R（Windows 用 Ctrl+R）循环切换**物件、世界、视图**模式。

- **附着**会保留上一个平面参考。用 ⌘+1（Windows 用 Ctrl+1）**锁定**活动平面。通过**已命名工作平面** `_NamedCPlane` 保存与还原。
