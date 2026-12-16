---
name: wps-office-sheets-charts
title: "图表系列、标签与次坐标轴"
description: "修正分类与系列引用，用组合图表达不同单位。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "组合图", "分类", "柱形", "折线"]
sources:
  - title: "WPS表格图表功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2118183493605830657"
  - title: "WPS Sheets Chart Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2118169207848349698-wps-sheets-chart-feature-guide-for-mac"
  - title: "WPS Sheets Collaboration Mode Combo Chart Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2121135807557607426-wps-sheets-collaboration-mode-combo-chart-feature-guide-for-mac"
---

# 图表系列、标签与次坐标轴

表格中框选分类标签、系列名与数值行，点 `插入 > 图表`。默认图表可用 `Fn+F11`（Windows `F11`）生成在新表，或用 `Option+Fn+F1`（Windows `Alt+F1`）插入当前表。

1. 选图表后打开 `图表工具 > 选择数据`。核对各系列名称、数值范围与分类标签，按期展示时排除总计行。

2. 用 **更改类型** 保留数据并换图形。协作模式 `插入 > 图表 > 组合图` 可选柱形与折线组合。

![分类 · 柱形 · 折线](./assets/sheets-charts.svg)

3. 数量和比例同图时选双轴类型，把比例放到次坐标轴并设百分比格式，区分两边刻度。

4. 用 `图表工具 > 添加元素 > 数据标签` 显示数值。先选目标系列再设置，避免同时改所有标签。
