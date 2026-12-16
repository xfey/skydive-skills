---
name: tableau-color-labels
title: "色阶边界与选择性标记标签"
description: "固定发散调色板的中心，仅标注端点、极值或所选标记。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["编辑颜色", "调色板", "标记标签"]
sources:
  - title: "Tableau · 调色板和效果"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties_color.htm"
  - title: "Tableau · 显示和隐藏标记标签"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/annotations_marklabels_showhideworksheet.htm"
  - title: "Tableau · 控制标记的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties.htm"
---

# 色阶边界与选择性标记标签

固定中心使阈值两侧的颜色含义稳定，标签则可有选择地显示精确值。

1. 在**标记 → 颜色 → 编辑颜色**中选离散成员与色块，也可用**分配调色板**重新映射全部成员。

2. 连续度量可选发散调色板。对有正负的变化量，在**高级**中将**中心**设为 0，起止值设为绝对值相等的负数和正数。

![中心 = 0 · 渐变颜色 · 线的末端](./assets/controls.svg)

3. 启用**渐变颜色**并指定级数可划分色阶区间。边界不对称时，**使用完整颜色范围**会分别拉伸中心两侧的色阶。

4. 打开**标签 → 显示标记标签**，选**线的末端**或**最小/最大**。右键单击单个标记，用**标记标签 → 始终显示**固定例外标签。
