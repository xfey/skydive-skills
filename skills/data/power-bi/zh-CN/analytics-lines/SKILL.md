---
name: power-bi-analytics-lines
title: "参考线、趋势线与误差线"
description: "用固定目标、动态统计量或逐点上下界比较序列。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["分析", "常量线", "趋势线", "误差线"]
sources:
  - title: "使用 Power BI 中的“分析”窗格 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-analytics-pane"
  - title: "Power BI 中的折线图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-line-chart"
---

# 参考线、趋势线与误差线

分析窗格根据图表类型和坐标轴配置显示可用选项。

1. 选支持的图表 → **可视化效果 → 分析**。展开线条类型，选 **+ 添加**。逐条命名并开启数据标签。

2. 水平阈值用 **Y 轴常量线**。筛选改变时，**平均线**会按所选度量值重新计算。

![以 80 为中心的区间](./assets/controls.svg)

3. 在支持的时间轴上用**趋势线**显示整体方向。为它设置区别于观测序列的线条样式。

4. 选**误差线 → 按字段**并指定下限和上限。**绝对**使用端点，**相对**使用与绘制值的距离。

5. **按百分比**从度量值推算距离。值为 80 时，双侧各 10% 的范围为 72 到 88。
