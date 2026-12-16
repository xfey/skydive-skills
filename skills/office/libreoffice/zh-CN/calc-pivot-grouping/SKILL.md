---
name: libreoffice-calc-pivot-grouping
title: "透视表分组、百分比与更新"
description: "对日期和数值分组，调整显示基准并更新记录。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数据透视表", "分组", "明细数据"]
sources:
  - title: "组合"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12090400.html"
  - title: "数据字段"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12090105.html"
  - title: "更新数据透视表"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/datapilot_updatetable.html"
---

# 透视表分组、百分比与更新

在透视表内选中日期或数值标签，选择`数据 > 分组及分级显示 > 组合`（`F12`）。

1. 真实日期可按年、月等日历单位分组。数值分组需指定起点、终点与间隔。

2. 打开透视表**属性**并双击数据字段。展开**更多**，在**显示的值**中选择**占行的百分比**等方式来改变计算基准。

![分组 · 显示方式 · 更新](./assets/calc-pivot-grouping.svg)

3. 允许查看明细时双击结果格，可在新工作表中查看源记录。该明细副本独立保存。

4. 源数据改变后用`数据 > 数据透视表 > 更新`。新记录超出原范围时先扩展数据源。
