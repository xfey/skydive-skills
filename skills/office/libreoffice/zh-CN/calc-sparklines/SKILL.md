---
name: libreoffice-calc-sparklines
title: "迷你图组与坐标轴范围"
description: "在单元格中绘制趋势，按统一刻度比较多行。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "迷你图", "标记", "坐标轴刻度"]
sources:
  - title: "Sparklines"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/sparklines.html"
---

# 迷你图组与坐标轴范围

选择`插入 > 迷你图`，填写矩形源区域与输出区域。

1. 每行一图时，输出区域用行数相同的一列。单个输出格对应一个系列。

2. 用折线表示变化，用柱形表示大小，用盈亏标记表示正负。可按需要将空值显示为间隔或零。

![输入 · 输出 · 刻度](./assets/calc-sparklines.svg)

3. 为极值、首尾值或负值设置标记颜色。设置作用于整个迷你图组。

4. 直接比较时共用组内最小值和最大值。独立刻度更突出每行内部的变化。

5. 要修改单个系列，可右击迷你图并编辑数据区域。组内共用的格式设置不变。
