---
name: power-bi-performance-analyzer
title: "性能分析器计时与 DAX 查询重放"
description: "区分模型耗时、渲染与等待，重放视觉对象生成的查询。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["性能分析器", "复制查询", "DAX 查询视图"]
sources:
  - title: "使用性能分析器检查报表性能 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/performance-analyzer"
  - title: "使用 DAX 查询视图 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/dax-query-view"
---

# 性能分析器计时与 DAX 查询重放

性能分析器以毫秒记录刷新或交互触发的视觉对象活动。

1. 在**报表视图**选**优化 → 性能分析器 → 开始录制**。用**刷新视觉对象**或更改一次切片器，再点**停止**。

2. 展开视觉对象。**DAX 查询**记录模型往返时间，**直接查询**可定位等待外部数据源的耗时。

![视觉对象录制示例 · 500 ms](./assets/controls.svg)

3. **视觉显示**包含绘制和图片获取，**其他**含准备、排队和后台任务。等待时间可能重叠，各对象耗时之和不能代表整页耗时。

4. 用**复制查询**或**在 DAX 查询视图中运行**。测试替代的 `DEFINE MEASURE` 时保持原筛选和分组。

5. 在相近缓存条件下比较结果和耗时。若显示耗时占主导，减少绘制的数据点再录制。重放查询不含绘制时间。
