---
name: tableau-marks-encoding
title: "标记卡编码与详细级别"
description: "利用各标记类型提供的属性控制标记数量、外观与绘制顺序。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["标记", "详细信息", "路径", "角度", "形状"]
sources:
  - title: "Tableau · 更改标记的类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_marktypes.htm"
  - title: "Tableau · 控制标记的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties.htm"
  - title: "Tableau · 键盘快捷方式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/shortcut.htm"
---

# 标记卡编码与详细级别

**自动**随功能区字段变化。在**标记**卡指定类型可显示该图形专用的属性。

1. 用 `⌥⇧L`（Windows 为 `Alt+Shift+L`）将维度放到**详细信息**，细分聚合而不增加标题。度量放到**大小**可体现数值差异。

2. **颜色**可使用离散色块或连续色阶。选择**形状**后，把类别放到形状图标上，用符号区分成员。

![详细信息与大小 · 路径 · 角度与颜色](./assets/controls.svg)

3. **线**或**多边形**用**路径**指定顶点顺序，用**详细信息**分开各路径。**饼图**用**角度**上的度量确定扇区大小，用**颜色**上的维度分片。

4. 常驻值放到**标签**（文本标记为**文本**）。补充度量放到**工具提示**，用**插入**将动态值嵌入说明。
