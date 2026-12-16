---
name: tableau-dual-axis
title: "双轴、独立标记卡与轴同步"
description: "叠加条形与折线，调整前后层次，并在单位相同时对齐刻度。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["双轴", "同步轴", "组合图"]
sources:
  - title: "Tableau · 在视图中使用轴和多个度量"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multiple_measures.htm"
  - title: "Tableau · 生成组合图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/qs_combo_charts.htm"
  - title: "Tableau · 编辑轴"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/formatting_editaxes.htm"
---

# 双轴、独立标记卡与轴同步

双轴让两个度量共享绘图区，各自保留独立的标记编码。

1. 日期放到**列**，两个连续度量放到**行**。从第二个度量的菜单选择**双轴**。

2. 第一张**标记**卡选**条形**，第二张选**线**。仅在**全部**上修改共用字段。若线被遮挡，在轴上选**将标记前移**。

![独立窗格 · 双轴 · 同步轴](./assets/controls.svg)

3. 当两个度量单位相同且兼容时，右键单击次轴并选**同步轴**，次轴范围将跟随主轴。

4. 对齐后可取消重复轴的**显示标题**。若单位不同，保留两轴并通过**编辑轴**分别设置标题。
