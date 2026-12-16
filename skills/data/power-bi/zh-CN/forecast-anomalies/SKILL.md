---
name: power-bi-forecast-anomalies
title: "折线图预测与异常检测"
description: "区分未来预测的置信区间与历史观测中的异常点。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["预测", "异常检测", "折线图"]
sources:
  - title: "使用 Power BI 中的“分析”窗格 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-analytics-pane"
  - title: "Power BI 异常情况检测教程 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/visuals/power-bi-visualization-anomaly-detection"
---

# 折线图预测与异常检测

两种分析都基于有序时间序列。先在连续日期轴上绘制一条线。

1. 选折线图 → **可视化效果 → 分析**。若选项缺失，移除图例及多余度量值，直接用日期列作轴。

2. 展开**预测**并添加预测。按序列粒度选择**预测长度**和对应单位。

![历史序列与预测区间](./assets/controls.svg)

3. 同一序列调高**置信区间**水平会扩大区间带。分别读取中心线与上下界。

4. 分析历史偏差时，另用一张折线图开启**异常**。调高**敏感度**通常会标出更多点。

5. 点选标记查看预期范围。在解释字段区域添加候选维度，比较可能影响偏差的因素。
