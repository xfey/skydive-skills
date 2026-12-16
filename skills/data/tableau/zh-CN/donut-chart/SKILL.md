---
name: tableau-donut-chart
title: "用双轴叠出环形图中心"
description: "在分片饼图上叠加较小的实心标记，使中心标签保持总计粒度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["饼图", "双轴", "圆"]
sources:
  - title: "Tableau · 生成饼图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_pie.htm"
  - title: "Tableau · 在视图中使用轴和多个度量"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multiple_measures.htm"
  - title: "Tableau · 控制标记的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties.htm"
  - title: "Tableau · 编辑轴"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/formatting_editaxes.htm"
  - title: "Tableau · 临时计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_adhoc.htm"
---

# 用双轴叠出环形图中心

两个相同的常量轴保证圆心重合，只有外层按类别分片。

1. 双击**行**功能区，输入 `MIN(1)` 并回车。按 `⌘` 拖动（Windows 按 `Ctrl` 拖动）将胶囊复制到旁边。

2. 在第一张卡选**饼图**。维度放到**颜色**，非负度量放到**角度**。分片维度不要放在**全部**卡上。

![饼图 · 圆 · 双轴](./assets/controls.svg)

3. 第二张卡选**圆**，颜色设为窗格背景色并调小**大小**。把求和度量放到**标签**显示总数。

4. 第二个胶囊选**双轴**，次轴选**同步轴**。取消两个轴的**显示标题**，若圆被挡住则将其移到前面。
