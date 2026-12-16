---
name: tableau-show-me-scatter
title: "智能显示、散点图与标记粒度"
description: "按选字段要求生成散点图，在汇总、成员与原始行粒度之间切换。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["智能显示", "散点图", "聚合度量"]
sources:
  - title: "Tableau · 使用“智能显示”启动视图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildauto_showme.htm"
  - title: "Tableau · 生成散点图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_scatter.htm"
  - title: "Tableau · 键盘快捷方式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/shortcut.htm"
  - title: "Tableau · Tableau 中的数据聚合"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_aggregation.htm"
---

# 智能显示、散点图与标记粒度

散点图用两个连续度量定位标记。只有一个点时，往往显示的是两个总体聚合值。

1. 按 `⌘` 单击（Windows 按 `Ctrl` 单击）选两个度量。按 `⌘1`（Windows 为 `Ctrl+1`）打开**智能显示**，悬停查看图表所需的字段类型。

2. 选散点图。**列**决定 X 轴，**行**决定 Y 轴。用 `⌃⌘W`（Windows 为 `Ctrl+W`）交换两轴。

![聚合 · 详细信息 · 取消聚合](./assets/controls.svg)

3. 把标识符放到**详细信息**，每个成员生成一个点。若成员跨多个类别，将类别放到**颜色**会进一步拆分。

4. 取消**分析 → 聚合度量**可显示逐行记录。在**颜色**中降低不透明度以识别重叠点。分组比较时重新启用聚合。
