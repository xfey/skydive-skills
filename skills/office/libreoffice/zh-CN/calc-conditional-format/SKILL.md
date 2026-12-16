---
name: libreoffice-calc-conditional-format
title: "条件样式与可视化色阶"
description: "调整样式规则顺序，设置数据条、色阶和图标阈值。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "条件格式", "数据条", "色阶"]
sources:
  - title: "条件格式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/05120000.html"
  - title: "Conditional Formatting - All cells"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/05120400.html"
  - title: "Conditional Formatting - Manage Conditions"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/05120500.html"
---

# 条件样式与可视化色阶

选定区域后打开`格式 > 条件格式 > 条件`。启用`数据 > 计算 > 自动计算`以实时更新。

1. 逐格比较数值与阈值，指定单元格样式。手动格式仍保留在条件样式之下。

2. 有交集的规则应把更具体的放在前面。首个成立的条件决定样式。

![样式 · 数据条 · 图标](./assets/calc-conditional-format.svg)

3. 针对所有单元格可选色阶、数据条或图标集。跨区域比较用固定界限，突出本区域差异用最小和最大值。

4. 打开`格式 > 条件格式 > 管理`修改作用区域，或进入规则组调整条件次序。
