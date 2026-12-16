---
name: tableau-highlight-heatmap
title: "突出显示表、热图与树状图"
description: "用固定单元格、可变方块或紧密排列的矩形分别表达颜色与大小。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["方形", "热图", "树状图"]
sources:
  - title: "Tableau · 生成突出显示表"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_highlight.htm"
  - title: "Tableau · 调色板和效果"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties_color.htm"
  - title: "Tableau · 生成树状图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_treemap.htm"
---

# 突出显示表、热图与树状图

矩阵靠标题固定位置，树状图则把可用面积分配给各标记。

1. 将离散维度放在**行**与**列**，选择**方形**，把度量拖至**颜色**，调大**大小**直至填满单元格，形成突出显示表。

2. 复制该度量到**标签**显示精确值。带正负号的数据可在**颜色 → 编辑颜色**中选以零为中心的发散色板。

![突出显示表 · 热图 · 树状图](./assets/controls.svg)

3. 要制作热图，把另一个非负度量放到**大小**，每个单元格内的留白随数值变化。

4. 制作树状图时选中维度和度量，使用**智能显示**。分组字段放到**详细信息**，总量放到**大小**，比率另放到**颜色**。
