---
name: tableau-bins-histogram
title: "数值数据桶与直方图计数"
description: "指定区间宽度，按桶统计记录数或不同键的数量。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["数据桶", "直方图", "计数"]
sources:
  - title: "Tableau · 依据连续度量创建数据桶"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_bins.htm"
  - title: "Tableau · 生成直方图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_histogram.htm"
  - title: "Tableau · 显示或隐藏缺少的值或空行和空列"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/missing_values.htm"
---

# 数值数据桶与直方图计数

数据桶字段将连续观测值分到等宽区间，用下界标识每个区间。

1. 在**数据**窗格右键单击数值字段，选择**创建 → 数据桶**。查看**建议数据桶大小**或输入正的**数据桶大小**。

2. 宽度为 5 时，10 和 14 落在以 10 开始的桶，15 进入下一桶。将数据桶维度拖到**列**。

![桶宽 = 5 · 计数 · 直方图](./assets/controls.svg)

3. 原字段放到**行**，聚合改为**计数**。统计唯一实体时改为对键做非重复计数，同一个键可能出现在多个桶中。

4. 选择**条形**。若可用，在桶标题上选**显示缺失值**显示中间空桶。编辑桶定义可跨视图改宽度。
