---
name: power-bi-slicer-styles
title: "切片器样式、层次结构与相对日期"
description: "按字段类型配置分类、数值区间或滚动日期选择。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["切片器", "下拉列表", "介于", "相对日期", "层次结构"]
sources:
  - title: "Power BI中的切片器视觉对象 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-slicer-visual"
  - title: "向层次结构切片器添加多个字段 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-slicer-hierarchy-multiple-fields"
  - title: "在 Power BI 中创建相对日期切片器和筛选器 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/desktop-slicer-filter-date-range"
---

# 切片器样式、层次结构与相对日期

标准切片器的可用样式取决于字段类型和层级数。

1. 选**切片器**，添加一列，打开**格式 → 视觉对象 → 切片器设置 → 选项 → 样式**。

2. 用**垂直列表**直接展示选项，或用**下拉列表**节省空间。选择设置决定能否保留多个值。

![按输入类型选择控件](./assets/controls.svg)

3. 向同一切片器依次添加年、月等字段形成层次结构。展开分支可只选子项。

4. 数值列选**介于**，输入端点或拖动手柄。区间在聚合前筛选底层列值。

5. 直接用日期列设置**相对日期**或**日期选取器**中的相对选项。滚动一个月与上一个完整自然月不同，发布后的相对日期按 UTC 判断。
