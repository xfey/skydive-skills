---
name: tableau-pages-history
title: "页面功能区播放与标记历史记录"
description: "按离散状态逐页播放，保留先前标记或连接轨迹。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["页面", "显示历史记录", "轨迹"]
sources:
  - title: "Tableau · 关于“标记”卡"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildmanual_shelves.htm"
  - title: "Tableau · 键盘快捷方式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/shortcut.htm"
  - title: "Tableau · 更改标记的类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_marktypes.htm"
---

# 页面功能区播放与标记历史记录

页面功能区将视图分为连续画面，各页共用绘图布局。

1. 创建散点图。选有序字段，按 `⌥⇧P`（Windows 为 `Alt+Shift+P`）放到**页面**。每个不同的页面值对应一帧。

2. 用页面控件跳至指定值或向前、向后播放。调整播放速度不会改变功能区上的日期级别。

![页面 · 历史记录 · 轨迹](./assets/controls.svg)

3. 启用**显示历史记录**。用**长度**指定保留页数，**显示**选择标记、轨迹或两者。仅显示所选标记的历史可单独观察路径。

4. 显示轨迹时明确选择**圆**或**形状**。每页每种颜色只保留一个标记，同色多标记会使路径无法唯一确定。
