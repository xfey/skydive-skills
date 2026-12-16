---
name: tableau-field-roles
title: "维度、度量与蓝绿字段胶囊"
description: "分别决定字段如何分组或聚合，以及在视图中生成标题还是轴。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["离散", "连续", "放置字段", "聚合"]
sources:
  - title: "Tableau · 字段类型：维度和度量（蓝色和绿色）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_typesandroles.htm"
  - title: "Tableau · 在离散和连续之间转换字段"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_typesandroles_convertdisctocont.htm"
  - title: "Tableau · 将度量转换为维度"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_typesandroles_convertdimtomeas.htm"
  - title: "Tableau · 键盘快捷方式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/shortcut.htm"
---

# 维度、度量与蓝绿字段胶囊

维度与度量决定字段如何参与查询，胶囊颜色表示值的显示方式。

1. 在**数据**窗格右键单击数值标识符，选**转换为维度**按键分组。度量通常以 `SUM` 等聚合形式进入视图。

2. 在**行**或**列**的字段菜单中选**离散**，蓝色胶囊生成成员标题。选**连续**，绿色胶囊生成带刻度的轴。

![离散 · 连续](./assets/controls.svg)

3. 从窗格按 `⌥` 拖动（Windows 用右键拖动）到功能区，打开**放置字段**菜单，可在放置前选聚合方式或日期级别。

4. 按 `⌘` 拖动（Windows 按 `Ctrl` 拖动）复制胶囊，两份可分别设定角色。按 `⌃⌘W`（Windows 为 `Ctrl+W`）交换行列。
