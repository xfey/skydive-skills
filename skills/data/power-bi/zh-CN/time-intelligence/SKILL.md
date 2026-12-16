---
name: power-bi-time-intelligence
title: "年初至今、同期与滚动窗口"
description: "使用经典日期列写法构建累计、平移与滚动期间度量值。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["时间智能", "TOTALYTD", "SAMEPERIODLASTYEAR", "DATEADD", "DATESINPERIOD"]
sources:
  - title: "在 Power BI Desktop 中设置和使用日期表 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-date-tables"
  - title: "时间智能函数 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/time-intelligence-functions-dax"
  - title: "DATESINPERIOD | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/datesinperiod-function-dax"
  - title: "创建和使用参数以可视化 Power BI Desktop 中的变量 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-what-if"
---

# 年初至今、同期与滚动窗口

将已标记的日期表关联到事实日期，用日期表字段作轴，并准备基础度量值 `[Total]`。

1. 在**建模 → 新建度量值**输入 `YTD = TOTALYTD([Total], 'Date'[Date])`，默认从 1 月 1 日累计到最后可见日期。

2. `PY = CALCULATE([Total], SAMEPERIODLASTYEAR('Date'[Date]))` 取上年同期。同比增幅用 `DIVIDE([Total]-[PY], [PY])`。

![当前为六月，按自然年计算](./assets/controls.svg)

3. 上月用 `CALCULATE([Total], DATEADD('Date'[Date], -1, MONTH))`。日期列写法要求当前日期区间连续。

4. `Rolling = CALCULATE([Total], DATESINPERIOD('Date'[Date], MAX('Date'[Date]), -3, MONTH))` 以当前末日为窗口终点。

5. 若要当前月之前三个完整月，将锚点换成 `EOMONTH(MAX('Date'[Date]), -1)`。日历范围以外的日期无法参与计算。
