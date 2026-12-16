---
name: power-bi-small-multiples
title: "多重小图与同步坐标轴"
description: "按类别拆分图表，用统一坐标轴比较各面板并调整网格密度。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["多重小图", "网格", "坐标轴"]
sources:
  - title: "在 Power BI 中创建小型序列图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-small-multiples"
  - title: "Power BI 中的折线图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-line-chart"
---

# 多重小图与同步坐标轴

多重小图按分区字段的各个类别重复同一图表定义。

1. 建立条形图、柱形图、折线图或面积图，先绑定共用轴和度量值。

2. 把分组列拖到**可视化效果 → 多重小图**。放在图例中的字段会在每个面板内部区分系列。

![一个度量值，四个分区](./assets/controls.svg)

3. 初始网格为 2 × 2。在**格式**中调整行列数，最大 6 × 6。滚动时加载超出网格的面板。

4. 类别排序决定从左到右、从上到下的面板顺序。用各小图标题标识分区。

5. 同步坐标轴时在每行左侧读 Y 轴，在每列底部读 X 轴。比较绝对大小时保持相同范围。
