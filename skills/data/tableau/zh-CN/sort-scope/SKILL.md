---
name: tableau-sort-scope
title: "嵌套排序、字段排序与手动排序"
description: "按窗格分别排名、全局统一次序或手动排列标题。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["嵌套排序", "字段排序", "手动排序"]
sources:
  - title: "Tableau · 对数据进行排序"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sorting_computed_howto.htm"
  - title: "Tableau · 编辑字段的默认设置和属性"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_fieldproperties.htm"
---

# 嵌套排序、字段排序与手动排序

嵌套两个维度时，同一成员在各上级下的次序可能不同。

1. 将上下级维度依次放到**行**，度量放到**列**。单击轴排序图标执行嵌套排序，再次单击反转，再单击清除。

2. 在内层胶囊的**排序**对话框选择**排序依据 → 嵌套**，指定比较字段和聚合方式，在各上级内独立排序。

![嵌套 · 字段 · 手动](./assets/controls.svg)

3. 选择**字段**可按跨窗格聚合结果统一排序。**字母顺序**按成员标签排列，与度量无关。

4. 选**手动**重排列表，或在视图中拖动标题。**清除排序**移除局部次序。后续使用的排序可在**默认属性 → 排序**中指定。
